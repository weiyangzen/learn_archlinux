# Research: sources/base-system/shadow/tests/failures/usermod/01_usermod_change_user_name_gshadow_rename_failure/usermod.test

Source group: `group-005584-bfeb004eed0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/usermod/01_usermod_change_user_name_gshadow_rename_failure/config.txt`
- **Purpose**: Seeds test fixture state with a single group entry (`foo`, GID `1000`) for a `usermod` failure-path scenario.
- **Important symbols/configuration**: Literal line `group foo, GID 1000` is likely consumed by shared test setup tooling (`change_config`/fixture generators from common scripts).
- **Dependencies**: Indirectly depends on harness logic in `../../../common/config.sh` that interprets this config format.
- **Integration role**: Defines the minimal group baseline required before invoking `usermod -l bar foo` in the paired test.
- **Risks**: Format is terse and custom; if parser expectations change (spacing, commas, keywords), fixture generation could silently fail or misconfigure `/etc/group`.
- **Study notes**: Verify how `config.sh` parses `group ...` lines to confirm whether this file drives `/etc/group`, `/etc/gshadow`, or both.

## `sources/base-system/shadow/tests/failures/usermod/01_usermod_change_user_name_gshadow_rename_failure/usermod.test`
- **Purpose**: Validates `usermod` behavior when writing `/etc/gshadow` fails during a login rename (`foo` → `bar`), ensuring correct exit code, error output, and rollback/consistency of account DB files.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `save_config` / `restore_config` / `change_config`: harness lifecycle for sandboxing passwd/group/shadow state.
  - `trap 'log_status "$0" "FAILURE"; restore_config' 0`: guarantees cleanup and failure logging on early exit.
  - Fault injection: `LD_PRELOAD=../../../common/rename_failure.so` with `FAILURE_PATH=/etc/gshadow`.
  - Expected status check: `test "$status" = "10"` (semantic contract for this failure class).
  - Output oracle: `diff -au data/usermod.err tmp/usermod.err`.
  - File integrity checks via `../../../common/compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Shared test assets/tools: `rename_failure.so`, `compare_file.pl`, `data/*`, `config/etc/gshadow`.
  - System binary under test: `usermod`.
- **Integration role**: Part of shadow’s negative/failure regression suite, specifically covering atomicity/error-handling when low-level file rename/write fails for `gshadow`.
- **Risks**:
  - Assumes specific exit code (`10`) and exact stderr text; may be brittle across upstream message/errno mapping changes.
  - Uses hard-coded `/etc/*` paths and preload-based fault injection, so environment isolation must be correct.
  - Comment says `groupmod` while command runs `usermod`; can confuse future maintainers.
- **Study notes**:
  - Confirm whether `usermod -l` should affect group naming in this harness context or if wording is legacy/copied text.
  - Review `rename_failure.so` implementation to understand exactly which syscall/path transitions are intercepted.
  - Check companion tests in `tests/failures/usermod/*` for consistency of expected status code taxonomy.

