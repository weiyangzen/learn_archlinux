# Research: sources/base-system/shadow/tests/cktools/pwck/13_pwck_duplicate_entry_passwd/config.txt

Source group: `group-004972-de55dd22a100`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config.txt` (`13_pwck_duplicate_entry_passwd/config.txt`)

**Purpose**
Defines test identities to seed the fixture for a `pwck` duplicate-entry scenario.

**Important Symbols / Configuration**
- `user foo`: creates or references a user named `foo`.
- `group foo with typo in group`: indicates a group fixture for `foo`; inline phrase suggests intentionally malformed metadata/commentary in the test input context.

**Dependencies**
- Consumed indirectly by shared test harness helpers (`change_config` from `common/config.sh`) that materialize `/etc/*` test files.

**Integration Role**
- Provides baseline account/group setup so the subsequent `pwck` run can hit a duplicate passwd-entry path while keeping other account DB files controlled.

**Risks**
- The free-form phrase `with typo in group` is ambiguous without parser docs; behavior depends on how fixture tooling interprets this syntax.
- If fixture parser changes, test intent may drift silently.

**Study Notes**
- Verify how `save_config/change_config/restore_config` parse this file before editing fixture syntax.
- Correlate with generated `config/etc/group` in test data to confirm intended group-state outcome.

---

## `pwck.exp` (`13_pwck_duplicate_entry_passwd/pwck.exp`)

**Purpose**
Automates an interactive `pwck` session and validates prompts/exit behavior when duplicate passwd entries are found.

**Important Symbols / Configuration**
- `set timeout 2`: strict timing; keeps test fast but brittle on slow systems.
- `expect_after default { ... FAIL ... }`: any unexpected output/path fails immediately.
- Spawns `/bin/sh`, normalizes prompt to root (`# `) based on `id -u`.
- Interaction checks:
  - expects `"duplicate password entry"`,
  - confirms deletion prompt for line `'foo:x:1000:1000::/home:/bin/sh'`,
  - sends `yes`,
  - expects `"pwck: the files have been updated"`,
  - checks shell `$?` equals `2`.

**Dependencies**
- `expect` runtime.
- `pwck` binary in shell PATH.
- Test fixture must guarantee root context and deterministic duplicate line content.

**Integration Role**
- Core behavioral assertion layer for this case: validates both interactive remediation and expected nonzero status semantics.

**Risks**
- Prompt/output text is string-matched exactly; locale or wording changes in `pwck` can break test.
- Hardcoded duplicate line content (`foo...`) tightly couples to fixture generation.
- Timeout `2` may cause flaky failures under CI load.

**Study Notes**
- If failures appear after upstream message changes, consider regex/locale-stable matching.
- Exit code `2` is part of contract here; check broader suite for consistent interpretation.

---

## `pwck.test` (`13_pwck_duplicate_entry_passwd/pwck.test`)

**Purpose**
Shell wrapper that orchestrates setup, runs `pwck.exp`, validates resulting system database files, and handles cleanup/logging.

**Important Symbols / Configuration**
- `set -e`: abort on command failure.
- Sources shared helpers:
  - `../../../common/config.sh`
  - `../../../common/log.sh`
- Lifecycle:
  - `save_config`
  - `trap '... restore_config' 0` for failure-safe rollback
  - `change_config`
  - run `./pwck.exp`
  - compare expected vs actual:
    - `data/passwd` vs `/etc/passwd`
    - `config/etc/group` vs `/etc/group`
    - `config/etc/shadow` vs `/etc/shadow`
    - `config/etc/gshadow` vs `/etc/gshadow`
  - success log + restore + clear trap.

**Dependencies**
- Shared test framework scripts and `compare_file.pl`.
- Writable `/etc` test environment (likely isolated harness/container/chroot).
- `expect` script sibling file.

**Integration Role**
- End-to-end harness bridge between fixture setup and post-`pwck` filesystem state verification.

**Risks**
- Operates on `/etc/*`; unsafe outside controlled test isolation.
- Description string in `log_start` says `"grpck check that user are uniq"` (likely copy/paste mismatch), which can mislead triage.
- Any mismatch between expected files (`data/passwd`, `config/etc/*`) and fixture generator causes hard fail.

**Study Notes**
- Confirm this suite’s isolation mechanism before local execution.
- The final comparisons imply `pwck` should only mutate passwd, leaving group/shadow/gshadow aligned with expected fixture outputs.

