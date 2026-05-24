# Research: sources/base-system/shadow/tests/failures/groupadd/02_groupadd_group_rename_failure/groupadd.test

Source group: `group-005260-87f76bd26df3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/groupadd/02_groupadd_group_rename_failure/config.txt`
- **Purpose**: Defines the baseline test fixture state for this failure scenario: an existing group `foo` with `GID 1000`.
- **Important symbols/config**: Single declarative entry `group foo, GID 1000`.
- **Dependencies**: Consumed by the surrounding test harness (`save_config`/`change_config`) to materialize `/etc/*` test files.
- **Integration role**: Establishes expected pre-test account database content used later for file-compare assertions.
- **Risks**: Very minimal file; risk is mostly fixture drift if parser expectations for this format change.
- **Study notes**: Confirms the scenario is about persistence/write failure handling, not group creation semantics from an empty state.

### `sources/base-system/shadow/tests/failures/groupadd/02_groupadd_group_rename_failure/groupadd.test`
- **Purpose**: Verifies `groupadd` behavior when saving the updated group database fails during rename, and ensures no partial system-file mutations remain.
- **Important symbols/config**:
  - `set -e`: strict shell failure behavior.
  - `. ../../../common/config.sh`, `. ../../../common/log.sh`: harness utilities.
  - `save_config`, `change_config`, `restore_config`: test environment lifecycle.
  - `trap 'log_status ... "FAILURE"; restore_config' 0`: cleanup + failure logging on exit.
  - `LD_PRELOAD=.../rename_failure.so FAILURE_PATH=/etc/group`: fault injection to force rename failure on `/etc/group`.
  - Expected `groupadd` exit code: `10`.
  - Error output check: `diff -au data/groupadd.err tmp/groupadd.err`.
  - Integrity checks: `compare_file.pl` against `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shared harness scripts and Perl comparator.
  - Fault-injection shared object `rename_failure.so`.
  - External command `groupadd`.
  - Golden stderr file `data/groupadd.err`.
- **Integration role**: Negative-path regression test in Shadow’s failure suite; validates transactional behavior and user-facing error reporting when persistent update fails.
- **Risks**:
  - Exit status `10` is hard-coded; upstream code/status mapping changes will break test.
  - Error text diff is exact; message wording/localization changes can cause false failures.
  - Relies on `LD_PRELOAD` mechanics; environment/toolchain differences may affect determinism.
- **Study notes**:
  - The `&& exit 1 || { status=$?; }` pattern ensures failure is expected and captured.
  - Final file comparisons assert rollback/no-write side effects across all account databases, not only `/etc/group`.

