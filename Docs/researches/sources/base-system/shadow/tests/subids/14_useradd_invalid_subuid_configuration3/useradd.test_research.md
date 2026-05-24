# Research: sources/base-system/shadow/tests/subids/14_useradd_invalid_subuid_configuration3/useradd.test

Source group: `group-007030-1646714e7e62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/14_useradd_invalid_subuid_configuration3/config.txt`

- **Purpose**: No content is shown in the provided excerpt, so this file appears empty (or content unavailable in this work item).
- **Important symbols/configuration**: None visible.
- **Dependencies**: Indirectly tied to the test harness naming convention (`14_useradd_invalid_subuid_configuration3`), but no direct data is available here.
- **Integration role**: Likely part of test fixture structure for this case, but its functional role cannot be confirmed from the provided empty view.
- **Risks**: Empty or missing fixture data can make test intent harder to understand and may hide reliance on defaults from shared setup scripts.
- **Study notes**: To fully understand this test case, inspect sibling fixture files under this test directory and shared `change_config` behavior in `../../common/config.sh`.

### `sources/base-system/shadow/tests/subids/14_useradd_invalid_subuid_configuration3/useradd.test`

- **Purpose**: Validates that `useradd foo` fails with an **invalid subuid configuration**, returns exit status `16`, prints the expected error text, and leaves account/subid-related files unchanged.
- **Important symbols/configuration**:
  - `set -e`: fail-fast behavior.
  - `. ../../common/config.sh`, `. ../../common/log.sh`: imports shared test helpers.
  - `save_config`, `change_config`, `restore_config`: fixture lifecycle.
  - `trap 'log_status ... FAILURE; restore_config' 0`: default failure cleanup/status on exit unless cleared.
  - Expected exit code check: `test "$status" = "16"`.
  - Error output oracle: `diff -au data/useradd.err tmp/useradd.err`.
- **Dependencies**:
  - External command under test: `useradd`.
  - Shared harness scripts in `../../common/`.
  - Fixture/oracle files: `config/etc/{passwd,group,shadow,gshadow,subgid,subuid}` and `data/useradd.err`.
  - Validation tools: `diff`, `../../common/compare_file.pl`.
- **Integration role**: Negative test in the shadow subids suite; ensures invalid subuid config is detected early and operation is atomic (no unintended mutations to `/etc/*` and subid files).
- **Risks**:
  - Exit code `16` is hard-coded; behavior changes upstream could break test even if semantics stay acceptable.
  - Full stderr diff is strict and locale/text-sensitive.
  - Relies on harness-controlled environment and writable test-managed `/etc` context; fragile outside intended test runner.
- **Study notes**:
  - Good pattern for transactional checks: assert failure + assert unchanged system files.
  - The test explicitly verifies both identity DB files and `/etc/subuid`/`/etc/subgid`, emphasizing subid config validation safety.
  - Follow-up context likely lives in shared `change_config` logic and `data/useradd.err` expected diagnostics.

