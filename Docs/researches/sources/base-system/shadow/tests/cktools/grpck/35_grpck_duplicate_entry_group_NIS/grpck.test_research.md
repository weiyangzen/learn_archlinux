# Research: sources/base-system/shadow/tests/cktools/grpck/35_grpck_duplicate_entry_group_NIS/grpck.test

Source group: `group-004939-e1f2adf9e829`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/35_grpck_duplicate_entry_group_NIS/config.txt`

**Purpose**
- Declares test fixture identities for this case: a `user foo` and a malformed/duplicate-related `group foo` scenario (“with typo in group” note).

**Important symbols / configuration**
- `user foo`
- `group foo with typo in group` (human-readable directive consumed by shared test config tooling, not shell code).

**Dependencies**
- Interpreted by the surrounding `cktools` test harness (`save_config`, `change_config`, fixture generation scripts in `common/`).

**Integration role**
- Provides scenario-specific input that drives how `/etc/group`-related test data is prepared before running `grpck`.

**Risks**
- Ambiguous phrase “with typo in group” can hide exact expected fixture shape unless cross-checked with generated `data/group`.
- If parser behavior changes in common tooling, this test may silently target a different condition.

**Study notes**
- Verify how this text maps to concrete `/etc/group` lines in `data/` for deterministic understanding.
- Treat this file as declarative metadata, not executable logic.

---

### `sources/base-system/shadow/tests/cktools/grpck/35_grpck_duplicate_entry_group_NIS/grpck.exp`

**Purpose**
- Automates an interactive `grpck` session via Expect to validate detection and repair of a duplicate group entry.

**Important symbols / configuration**
- `set timeout 2`: tight interaction window.
- `expect_after default { ... FAIL ... }`: global fail-fast on unexpected output/timeouts.
- Prompt setup in spawned shell ensures root-style prompt (`# `) is expected.
- Interaction flow:
  - run `grpck`
  - expect `"duplicate group entry"`
  - confirm deletion prompt: `"delete line 'foo:x:1000:daemon'? "`
  - send `yes`
  - expect `"grpck: the files have been updated"`
  - assert exit status `2`.

**Dependencies**
- `/usr/bin/expect`
- `/bin/sh`
- system `grpck` binary and real `/etc/group` state prepared by wrapper test.
- Stable English output strings from `grpck`.

**Integration role**
- Core behavioral assertion engine for this test case; `grpck.test` delegates interactive validation to this script.

**Risks**
- Locale/output-string fragility: exact `expect` text must match.
- Prompt and root-assumption fragility (`expect "# "`).
- Very short timeout may cause flaky failures on slow CI.

**Study notes**
- Exit code `2` is treated as “files updated” success path, not hard failure.
- This script checks both diagnostic text and remediation path, not just return code.

---

### `sources/base-system/shadow/tests/cktools/grpck/35_grpck_duplicate_entry_group_NIS/grpck.test`

**Purpose**
- End-to-end shell harness: setup fixture, run Expect scenario, then verify system files match expected post-fix state.

**Important symbols / configuration**
- `set -e`: stop on command failures.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config`
  - trap failure cleanup: `trap 'log_status ...; restore_config' 0`
  - `change_config`
  - run `./grpck.exp`
  - compare files using `../../../common/compare_file.pl`
  - on success: `log_status ... "SUCCESS"`, `restore_config`, disable trap.

**Dependencies**
- Shared test framework scripts in `tests/common/`.
- Perl comparator `compare_file.pl`.
- Expected fixtures in `config/etc/*` and `data/group`.
- Requires privileges/environment where `/etc/*` can be temporarily replaced/restored by harness.

**Integration role**
- Orchestrator tying declarative config + interactive `grpck` action + postconditions across passwd/group/shadow/gshadow integrity.

**Risks**
- Touches real `/etc/*` (or chroot-mapped equivalents); cleanup reliability is critical.
- `set -e` + trap logic can mask which step failed unless logs are detailed.
- Hardcoded path assumptions may break if directory layout changes.

**Study notes**
- Not limited to `/etc/group`: validates no unintended side effects on passwd/shadow/gshadow.
- Good reference pattern for other `cktools` tests: setup/execute/verify/restore with trap-guarded rollback.

