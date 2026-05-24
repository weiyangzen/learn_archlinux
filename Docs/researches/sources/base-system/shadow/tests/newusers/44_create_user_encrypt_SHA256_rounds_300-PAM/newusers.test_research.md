# Research: sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/newusers.test

Source group: `group-006770-50934987bb1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/config.txt`

- **Purpose**: No content is present in this file, so this test case appears to rely on default/shared configuration behavior from common test helpers rather than per-test config overrides.
- **Important symbols/configuration**: None defined locally.
- **Dependencies**: Indirect only; any configuration effects likely come from `../../common/config.sh` logic in the paired test script.
- **Integration role**: Acts as a placeholder artifact for this test directory (possibly required by shared harness conventions).
- **Risks**: Empty file can be ambiguous:
  - If harness expects explicit settings, behavior may silently depend on global defaults.
  - Future maintainers may assume config was intentionally omitted without documenting why.
- **Study notes**: Confirm in `common/config.sh` whether empty `config.txt` means “no overrides” vs “reset to defaults.”

---

### FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/newusers.test`

- **Purpose**: Regression/integration test for `newusers` under PAM/SHA256 settings, specifically validating that a too-low SHA256 rounds request (300) is clamped to the minimum accepted value (1000), or omitted.
- **Important symbols/configuration**:
  - `set -e`: fail-fast execution.
  - `log_start`, `log_status`: test lifecycle logging from `../../common/log.sh`.
  - `save_config`, `change_config`, `restore_config`: environment/config mutation + rollback from `../../common/config.sh`.
  - `trap '... restore_config' 0`: cleanup and failure logging on script exit.
  - `newusers data/newusers.list`: action under test.
  - `rounds=$(sed -n 's/^foo:\$5\$rounds=\([0-9]*\)\$.*$/\1/p' /etc/shadow)`: extracts SHA256 rounds for user `foo`.
  - Acceptance rule: rounds must be `1000` or empty (`""`), else fail.
- **Dependencies**:
  - Shell tools: `sed`, `grep`.
  - Shadow utilities/environment: `newusers`, writable `/etc/{passwd,group,shadow,gshadow}` in test context.
  - Helper comparator: `../../common/compare_file.pl`.
  - Test fixtures: `data/newusers.list`, expected `data/{passwd,group,shadow,gshadow}`.
- **Integration role**:
  - Part of the `shadow` test suite validating password hash policy enforcement in account provisioning flows.
  - Verifies both full file state and specific crypt parameter normalization behavior.
- **Risks**:
  - **Environment-coupling**: touches real `/etc/*`; must run in isolated test root/chroot/container.
  - **PAM/crypto variability**: allows empty rounds, indicating backend-dependent formatting; may hide subtle regressions.
  - **Pattern fragility**: `sed` extraction assumes `$5$rounds=...$` format and user `foo` line shape.
  - **False negatives/positives**: full-file comparisons depend on deterministic ordering/content in fixtures.
- **Study notes**:
  - Check sibling tests to confirm expected behavior for SHA256 rounds values around boundary (e.g., 999, 1000, >1000).
  - Review how `change_config` sets encryption method/PAM settings for this case.
  - Clarify why empty rounds is accepted (likely default rounds not explicitly serialized).

