# Research: sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/usermod.test

Source group: `group-007458-6d1c9d66c8f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/config.txt`
- **Purpose:** Declares test precondition for this case: a valid baseline user (`foo`) exists before running `usermod` negative-path checks.
- **Important symbols/config:** Human-readable fixture statement only: `user foo exists.` No executable logic here.
- **Dependencies:** Consumed by the surrounding shadow test harness (`change_config` flow in shared scripts), which materializes `/etc/*` fixture state.
- **Integration role:** Ensures the test runs in a controlled account database where the target invalid user (`fooinvalid`) is absent, so failure is specifically “invalid user,” not unrelated setup noise.
- **Risks:** If harness parsing rules for `config.txt` change, this precondition may silently stop applying and invalidate test assumptions.
- **Study notes:** Verify how this text maps to generated `config/etc/{passwd,group,shadow,gshadow}` in the common framework when auditing neighboring tests.

## `sources/base-system/shadow/tests/usertools/38_usermod_invalid_user/usermod.test`
- **Purpose:** Validates `usermod` rejects a nonexistent user (`fooinvalid`) and leaves account databases unchanged.
- **Important symbols/configuration:**
  - `set -e` for fail-fast behavior.
  - Sources shared helpers: `../../common/config.sh`, `../../common/log.sh`.
  - Lifecycle calls: `save_config`, `change_config`, `restore_config`.
  - Failure trap: `trap 'log_status "$0" "FAILURE"; restore_config' 0`.
  - Core command: `usermod -u 100 fooinvalid`.
  - Expected exit code: `6` (`test "$status" = "6"`).
  - Expected stderr fixture: `diff -au data/usermod.err tmp/usermod.err`.
  - Integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies:**
  - Shadow test harness scripts and Perl comparator.
  - Fixture file `data/usermod.err`.
  - Writable `tmp/` directory.
  - Privileged/sandboxed environment where test can stage and compare `/etc/*`.
- **Integration role:** Negative regression test in `usertools` suite, enforcing both API contract (exit status + error text) and safety contract (no mutation on invalid target).
- **Risks:**
  - Error-text diff can be brittle across localization/message wording changes.
  - Exit code expectations are implementation-specific; changes in `usermod` semantics could break test.
  - Trap-on-EXIT with `set -e` is robust, but duplicated `restore_config` path requires consistency to avoid double-restore edge cases.
- **Study notes:**
  - This test is strong because it checks both observable failure and filesystem non-modification.
  - If portability issues appear, consider matching stderr patterns instead of full-text diff while keeping exit-code and file-integrity assertions strict.

