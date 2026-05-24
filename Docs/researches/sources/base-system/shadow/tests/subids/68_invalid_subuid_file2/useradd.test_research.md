# Research: sources/base-system/shadow/tests/subids/68_invalid_subuid_file2/useradd.test

Source group: `group-007246-2e6925136f3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/68_invalid_subuid_file2/config.txt`
- **Purpose**: No content is provided in this snapshot; likely a per-test config override file by naming convention, but this cannot be confirmed from file contents alone.
- **Important symbols/configuration**: None present.
- **Dependencies**: Unknown from this file alone.
- **Integration role**: The test script calls `save_config`, `change_config`, and `restore_config`; this file may be part of that flow, but there is no direct evidence in-file.
- **Risks**: Empty/placeholder config can hide implicit defaults, making behavior depend on external harness logic rather than explicit test-local settings.
- **Study notes**: To understand actual effect, inspect `../../common/config.sh` and any test data files used by `change_config`.

### `sources/base-system/shadow/tests/subids/68_invalid_subuid_file2/useradd.test`
- **Purpose**: Regression/integration test verifying `useradd` behavior when `/etc/subuid` contains invalid lines (specifically missing numeric subordinate UID count), ensuring invalid entries are ignored without breaking user creation.
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `log_start`, `log_status`: structured test logging.
  - `save_config` / `change_config` / `restore_config`: test environment setup/teardown hooks.
  - `trap '...restore_config' 0`: guarantees cleanup and marks failure unless success path clears trap.
  - `useradd foo`: operation under test.
  - `compare_file.pl` + `diff -au`: expected-vs-actual validation for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.
- **Dependencies**:
  - Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`.
  - Comparator utility: `../../common/compare_file.pl`.
  - System tools: `useradd`, `diff`, shell runtime.
  - Expected fixture files under local `data/`.
- **Integration role**: Part of Shadow’s `tests/subids` suite; validates robust parsing and non-fatal handling of malformed subordinate-ID data during account creation.
- **Risks**:
  - Test mutates real `/etc/*` paths via harness; isolation/sandbox correctness is critical.
  - Broad file equality checks can be brittle across distro defaults or environment-specific metadata.
  - If cleanup trap fails, host test state may remain altered.
- **Study notes**:
  - Confirm exact malformed `/etc/subuid` fixture content in `data/subuid`.
  - Review `change_config` implementation to see how invalid lines are injected.
  - Cross-check neighboring `subids` tests to map parser edge-case coverage boundaries.

