# Research: sources/base-system/shadow/tests/cktools/grpck/14_grpck_unknown_user_adm_gshadow/config.txt

Source group: `group-004876-ff9ba66acad8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/14_grpck_unknown_user_adm_gshadow/config.txt`

**Purpose**
- Declares test fixture intent: one user (`foo`) and one group (`foo`) with a deliberate typo/invalid membership setup.
- Acts as human-readable scenario metadata for this `grpck` case.

**Important symbols/configuration**
- `user foo`
- `group foo with typo in group` (scenario label, not executable logic)

**Dependencies**
- Consumed indirectly by the test fixture setup tooling in `common/config.sh`/`change_config` flow.

**Integration role**
- Documents the mutation scenario that `grpck.exp` validates (unknown users in `/etc/gshadow` admin/member lists).

**Risks**
- Ambiguous wording (“typo in group”) can hide exact expected malformed entries unless cross-checked with `config/etc/*` and `data/gshadow`.

**Study notes**
- Treat this as scenario annotation; authoritative expected state is in fixture files compared later by `compare_file.pl`.

---

### `sources/base-system/shadow/tests/cktools/grpck/14_grpck_unknown_user_adm_gshadow/grpck.exp`

**Purpose**
- Drives an interactive `grpck` session via Expect to verify diagnostics, prompted fixes, and exit status when `/etc/gshadow` references unknown users/admins.

**Important symbols/configuration**
- `set timeout 2`: strict timing.
- `expect_after default { ... FAIL ... }`: fail-fast on any unexpected output.
- Prompt bootstrap:
  - Starts `/bin/sh`, sets `PS1` based on UID, expects `# ` (root required by fixture harness).
- Expected `grpck` messages include:
  - members in `/etc/gshadow` but not `/etc/group`
  - missing administrative users (`foo3`, `foo4`)
  - missing normal users (`foo3`, `foo2`)
- Sends `yes` to deletion prompts for invalid admin/member entries.
- Verifies post-run:
  - `"grpck: the files have been updated"`
  - shell `$?` equals `2`.

**Dependencies**
- `expect` runtime.
- System `grpck` binary and writable `/etc/{group,gshadow,...}` within test environment.
- Fixture content prepared by wrapper script.

**Integration role**
- Core behavioral assertion for this test case: `grpck` must detect and repair unknown gshadow references interactively, with expected return code semantics.

**Risks**
- Brittle against message text changes, localization, prompt format, or timing variance.
- Hardcoded expect of root prompt `# `; non-root execution will fail.
- Exact exit code assumption (`2`) may vary across versions/patches.

**Study notes**
- This is a golden-output interaction test, not just functional outcome check; both dialogue and final state matter.

---

### `sources/base-system/shadow/tests/cktools/grpck/14_grpck_unknown_user_adm_gshadow/grpck.test`

**Purpose**
- Orchestrates end-to-end test lifecycle: setup, run interactive expect script, verify file outcomes, teardown/restoration.

**Important symbols/configuration**
- `set -e`: abort on command failure.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle calls:
  - `save_config`
  - `change_config`
  - `restore_config` (also in trap)
- Trap on exit:
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`
- Executes `./grpck.exp`.
- Post-checks with `../../../common/compare_file.pl`:
  - `config/etc/passwd` vs `/etc/passwd`
  - `config/etc/group` vs `/etc/group`
  - `config/etc/shadow` vs `/etc/shadow`
  - `data/gshadow` vs `/etc/gshadow`
- On success:
  - `log_status ... "SUCCESS"`
  - `restore_config`
  - `trap '' 0` to avoid false failure log on normal exit.

**Dependencies**
- Shared test framework scripts/perl comparator.
- Privileged environment where `/etc` can be replaced/restored safely.
- Fixture directories `config/etc` and `data`.

**Integration role**
- Connects scenario fixture + interactive validation + deterministic filesystem assertions, ensuring `grpck` edits only intended databases.

**Risks**
- Direct manipulation of `/etc` requires strict isolation (container/chroot); unsafe on host.
- Trap logic could log failure on unexpected exit paths; careful ordering matters.
- Typos in log text (“shadow file” while checking `/etc/shadow`) are cosmetic but can confuse triage.

**Study notes**
- Key value is dual verification: interaction path (`grpck.exp`) and final file state (`compare_file.pl`), which reduces false positives from output-only tests.

