# Research: sources/base-system/shadow/tests/usertools/57_userdel_locked_group/userdel.test

Source group: `group-007534-adc03c63bb9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/57_userdel_locked_group/config.txt`

- **Purpose**: No content is provided (empty file in this work item view), so there is no explicit per-test configuration documented here.
- **Important symbols/configuration**: None visible.
- **Dependencies**: None visible from file content itself.
- **Integration role**: Likely a placeholder in this test directory; actual setup appears to be driven by shared helpers and baseline files referenced by `userdel.test`.
- **Risks**: Empty config can hide implicit coupling to global/common test configuration, making test behavior less discoverable.
- **Study notes**: Confirm whether this file is intentionally empty in upstream test layout or omitted content in this snapshot.

### `sources/base-system/shadow/tests/usertools/57_userdel_locked_group/userdel.test`

- **Purpose**: Regression/integration test ensuring `userdel foo` fails safely when `/etc/group` is locked (`/etc/group.lock` exists).
- **Important symbols/configuration**:
  - `set -e`: abort on unexpected command failures.
  - Sources shared harness scripts: `../../common/config.sh`, `../../common/log.sh`.
  - `save_config` / `change_config` / `restore_config`: test fixture lifecycle for `/etc/{passwd,group,shadow,gshadow}`.
  - `trap ... 0`: cleanup + failure logging on exit; removes lock file.
  - Expects `userdel` exit status **`10`** under lock condition.
  - Validates stderr against golden file: `data/userdel.err`.
  - Verifies account databases unchanged via `../../common/compare_file.pl`.
- **Dependencies**:
  - System tool under test: `userdel`.
  - Writable `/etc` test environment (or isolated sandbox/chroot).
  - Perl comparator script and expected fixture files under `config/etc/*`.
- **Integration role**: Part of shadow’s usertools test suite; checks lock-handling contract and non-destructive failure semantics.
- **Risks**:
  - Uses real `/etc/group.lock` path; unsafe outside isolated test environment.
  - Exit-code contract (`10`) is implementation-specific and may vary across versions/patches.
  - `set -e` + manual error capture pattern is correct here but fragile if command structure changes.
- **Study notes**:
  - This test covers both **error signaling** (status/message) and **state integrity** (no file mutation), which is key for account-management robustness.
  - The trap logs failure by default unless explicitly cleared at end (`trap '' 0`), a common pattern in this suite.

