# Research: sources/base-system/shadow/tests/usertools/58_userdel_locked_shadow/userdel.test

Source group: `group-007538-7a5a837149a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/58_userdel_locked_shadow/config.txt`

- **Purpose**: No content provided in this work item; likely a placeholder metadata/config file for this test case directory.
- **Important symbols/configuration**: None visible.
- **Dependencies**: None visible from file contents.
- **Integration role**: If used by harness, that behavior is not inferable from this snippet alone.
- **Risks**: Empty file can be intentional, but it may also hide missing per-test configuration if the harness expects entries.
- **Study notes**: Verify in the parent test framework whether `config.txt` is optional, parsed, or used for test registration.

### `sources/base-system/shadow/tests/usertools/58_userdel_locked_shadow/userdel.test`

- **Purpose**: Validates that `userdel foo` fails when `/etc/shadow` is locked (`/etc/shadow.lock` exists), and confirms no account database files are modified.
- **Important symbols/configuration**:
  - `set -e`: fail-fast behavior.
  - `save_config` / `change_config` / `restore_config`: test fixture lifecycle from sourced common scripts.
  - `trap ... 0`: cleanup + failure logging on exit unless explicitly cleared.
  - Lock simulation: `touch /etc/shadow.lock`.
  - Expected failure semantics:
    - command must fail (`userdel foo ... && exit 1 || status=$?`)
    - expected exit code: `1`
    - expected stderr compared against golden file: `data/userdel.err`.
  - State integrity checks:
    - compares `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` against `config/etc/*` snapshots via `../../common/compare_file.pl`.
- **Dependencies**:
  - Shell test harness pieces: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - System tools/files: `userdel`, `diff`, writable `/etc/shadow.lock`, `/etc/*` account files.
  - Test data: `data/userdel.err`, `config/etc/{passwd,group,shadow,gshadow}`.
- **Integration role**: Negative-path regression test in `shadow` usertools suite, ensuring lock handling and transactional safety (no partial user deletion when lock contention exists).
- **Risks**:
  - Requires privileged access to manipulate `/etc/shadow.lock` and read/compare `/etc/*`.
  - Global system side effects if run outside isolated test environment.
  - Brittle stderr diff if error wording/localization changes.
  - `set -e` + trap behavior can mask intermediate diagnostics unless logs are preserved.
- **Study notes**:
  - The test encodes both API contract (exit code `1`) and UX contract (specific error message).
  - Cleanup removes stale lock file in trap (`rm -f /etc/shadow.lock`), reducing cross-test contamination risk.
  - Useful reference for how this suite validates “no mutation on failure” across all account databases.

