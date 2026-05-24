# Research: sources/base-system/shadow/tests/failures/gpasswd/11_gpasswd_gshadow_rename_failure/gpasswd.test

Source group: `group-005253-e17faeadaaf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/gpasswd/11_gpasswd_gshadow_rename_failure/config.txt`

- **Purpose**: Defines initial fixture state for the test by declaring one group entry: `foo` with GID `1000`.
- **Important symbols/configuration**: `group foo, GID 1000` is the key input that ensures `gpasswd -a root foo` has a valid target group.
- **Dependencies**: Consumed by the shared test harness (`save_config`/`change_config` flow from common scripts), not directly executable.
- **Integration role**: Seeds `/etc/group`-related state before fault-injection; enables deterministic validation of no unintended file mutations after failure.
- **Risks**: Minimal fixture could hide edge cases (multiple members, conflicting GIDs, missing group). If parser expectations in harness change, this terse format could break silently.
- **Study notes**: This file is intentionally tiny; most behavior is driven by `gpasswd.test` plus common harness scripts.

## FILE: `sources/base-system/shadow/tests/failures/gpasswd/11_gpasswd_gshadow_rename_failure/gpasswd.test`

- **Purpose**: Negative/failure-path test verifying `gpasswd` reports and handles commit failure when `/etc/gshadow` rename fails.
- **Important symbols/configuration**:
  - `set -e`: fail-fast shell behavior.
  - `. ../../../common/config.sh` and `. ../../../common/log.sh`: harness utilities for environment setup/logging.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: guarantees cleanup and failure logging on early exit.
  - `LD_PRELOAD=../../../common/rename_failure.so FAILURE_PATH=/etc/gshadow`: fault injection hook forcing rename failure for gshadow path.
  - Expected exit status check: `test "$status" = "1"`.
  - Output oracle: `diff -au data/gpasswd.err tmp/gpasswd.err`.
  - File integrity checks via `compare_file.pl` across `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shared harness scripts (`config.sh`, `log.sh`), preload library (`rename_failure.so`), comparator (`compare_file.pl`), and golden files (`data/gpasswd.err`, `data/group`, `config/etc/*`).
  - System command under test: `gpasswd`.
- **Integration role**: Part of shadow’s failure regression suite; ensures transactional safety and user-facing diagnostics when gshadow write/rename cannot be committed.
- **Risks**:
  - Hardcoded expectation of status `1` may be brittle across platform/build variants.
  - Error-message diff is strict; minor wording/localization changes can fail test despite correct behavior.
  - Depends on dynamic linker preload behavior and exact path `/etc/gshadow`; environment differences can invalidate injection.
- **Study notes**:
  - Test validates both **diagnostic correctness** (stderr) and **state rollback/no partial writes** (all account files unchanged except expected group baseline).
  - Uses explicit success path end (`log_status ... "SUCCESS"; restore_config; trap '' 0`) to avoid trap reporting false failure.

