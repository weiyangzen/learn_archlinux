# Research: sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/newusers.test

Source group: `group-007218-6c8297d06e89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/config.txt`

- **Purpose**: Placeholder/fixture config file for this test case directory.
- **Important symbols/configuration**: No content is present in the provided file, so there are no explicit settings to document.
- **Dependencies**: Likely consumed indirectly by shared test harness logic (if that harness scans per-test `config.txt` files), but this cannot be confirmed from this file alone.
- **Integration role**: Serves as test metadata/config surface in the case layout; currently contributes no runtime parameters.
- **Risks**: Empty config may hide implicit defaults from shared scripts, making behavior depend on external harness defaults rather than local explicit config.
- **Study notes**: Verify in `tests/common/config.sh` whether `config.txt` is parsed and whether empty means “use defaults” vs “no-op”.

## `sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/newusers.test`

- **Purpose**: Regression/integration test ensuring `newusers` does **not** allocate new subordinate GIDs when the target user already has subgid entries.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `log_start`, `log_status`: standardized test lifecycle logging.
  - `save_config` / `restore_config` / `change_config`: test-environment setup/teardown hooks from shared harness.
  - `trap '...restore_config' 0`: guarantees cleanup and failure logging on exit.
  - `newusers data/newusers.list`: action under test.
  - `compare_file.pl` checks expected fixtures against `/etc/{passwd,group,shadow,gshadow,subgid,subuid}`.
- **Dependencies**:
  - Shared scripts: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Fixture files under `data/` and `config/etc/`.
  - System tools/files: `newusers`, `/etc/*` account databases.
- **Integration role**: One scenario in the `subids` test suite validating subordinate ID management semantics around pre-existing subgid ownership.
- **Risks**:
  - Test mutates `/etc/*`; correctness depends on strong isolation/sandboxing from `change_config`.
  - No explicit assertion text beyond file diffs; debugging relies on fixture diffs and harness logs.
  - `config/etc/subgid` vs `data/subuid` split is intentional but easy to misread when updating fixtures.
- **Study notes**:
  - Confirm fixture intent: `subgid` should remain unchanged for existing user while `subuid` matches expected post-state.
  - Review `data/newusers.list` and expected files to understand exact edge case (existing subordinate GID ownership mapping).


