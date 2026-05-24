# Research: sources/base-system/shadow/tests/failures/userdel/01_userdel_gshadow_rename_failure/userdel.test

Source group: `group-005523-3ac2749ab983`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/01_userdel_gshadow_rename_failure/config.txt`

- **Purpose**: Defines initial group-state fixture for this failure test case.
- **Important symbols/configuration**: `group foo, GID 1000` indicates a group `foo` that should exist before running `userdel foo`.
- **Dependencies**: Consumed indirectly by shared test harness helpers (`change_config`/fixture setup from common scripts).
- **Integration role**: Supplies minimal input state so `userdel` will attempt account/group metadata updates, including `/etc/gshadow`.
- **Risks**: Very sparse fixture; if other required account data is expected by harness, behavior depends on external setup not shown here.
- **Study notes**: This file alone does not define user entries; user presence likely comes from surrounding fixture machinery.

### FILE: `sources/base-system/shadow/tests/failures/userdel/01_userdel_gshadow_rename_failure/userdel.test`

- **Purpose**: Verifies `userdel` error handling when writing `/etc/gshadow` fails during rename.
- **Important symbols/configuration**:
  - `set -e` for fail-fast shell behavior.
  - Sources `../../../common/config.sh` and `../../../common/log.sh`.
  - `trap 'log_status ... "FAILURE"; restore_config' 0` ensures rollback and failure logging unless cleared.
  - Fault injection: `LD_PRELOAD=../../../common/rename_failure.so` with `FAILURE_PATH=/etc/gshadow`.
  - Expected exit status: `10`.
  - Expected stderr compared via `diff -au data/userdel.err tmp/userdel.err`.
  - File integrity checks with `../../../common/compare_file.pl` for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - `userdel` binary from shadow utilities.
  - Shared harness functions: `save_config`, `change_config`, `restore_config`, `log_start`, `log_status`.
  - Fault-injection shared object `rename_failure.so`.
  - External tools: `diff`, Perl script `compare_file.pl`, shell utilities.
- **Integration role**: Part of the shadow failure-test suite ensuring transactional safety/rollback semantics when a critical metadata write fails.
- **Risks**:
  - Hardcoded status code (`10`) can break if upstream error-code mapping changes.
  - Exact stderr diff is brittle across wording/localization changes.
  - Appears to interact with `/etc/*`; correctness depends on harness isolation and cleanup.
- **Study notes**:
  - Test expects non-modification of key account files after failure.
  - Success path explicitly logs `SUCCESS`, restores config, then disables trap (`trap '' 0`) to avoid false failure logging.

