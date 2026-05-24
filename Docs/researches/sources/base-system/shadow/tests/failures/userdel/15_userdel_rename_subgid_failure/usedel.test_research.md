# Research: sources/base-system/shadow/tests/failures/userdel/15_userdel_rename_subgid_failure/usedel.test

Source group: `group-005580-813ffcbce9d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/userdel/15_userdel_rename_subgid_failure/config.txt`

- **Purpose**: Defines initial fixture data for this failure scenario.
- **Important symbols/configuration**: `group foo, GID 1000` seeds a group entry for `foo`.
- **Dependencies**: Consumed by surrounding test harness (`save_config`/`change_config` flow in the test script).
- **Integration role**: Provides deterministic starting state so `userdel foo` behavior can be validated under injected write/rename failure conditions.
- **Risks**: Very minimal file; correctness depends on parser expectations in shared test tooling.
- **Study notes**: This config is intentionally tiny; most scenario setup appears to come from shared `common` helpers and fixture files.

## `sources/base-system/shadow/tests/failures/userdel/15_userdel_rename_subgid_failure/usedel.test`

- **Purpose**: Negative test verifying `userdel` error handling when writing `/etc/subgid` fails.
- **Important symbols/configuration**:
  - `set -e` for strict failure behavior.
  - `trap 'log_status ... "FAILURE"; restore_config' 0` ensures cleanup/logging on exit.
  - Failure injection: `LD_PRELOAD=../../../common/rename_failure.so` with `FAILURE_PATH=/etc/subgid`.
  - Expected exit code: `18`.
  - Output assertion: `diff -au data/userdel.err tmp/userdel.err`.
  - Post-condition assertions: compares `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid` against fixtures.
- **Dependencies**:
  - Shared scripts: `../../../common/config.sh`, `../../../common/log.sh`.
  - Tools/binaries: `userdel`, `diff`, `cat`, shell.
  - Test utilities/artifacts: `../../../common/compare_file.pl`, `rename_failure.so`, `data/*`, `config/etc/subgid`, `tmp/`.
- **Integration role**: Part of `shadow` failure-regression coverage for `userdel`; validates both **error reporting** and **state integrity/rollback** under low-level file update failure.
- **Risks**:
  - Brittle to exact stderr text and exact numeric status (`18`).
  - Assumes controlled environment where preload-based fault injection works reliably.
  - Assumes deterministic fixture layout and permissions for `/etc/*` test sandboxing.
- **Study notes**:
  - The script defaults to failure status via `trap`, then explicitly marks success and disables trap at end.
  - Filename is `usedel.test` while content exercises `userdel`; worth noting as naming inconsistency for navigation/search.

