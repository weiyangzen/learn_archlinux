# Research: sources/base-system/shadow/tests/su/12_su_child_failure/config.txt

Source group: `group-006972-162d120e42b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/su/12_su_child_failure/config.txt`
- **Purpose**: Documents test credentials used by this `su` test scenario; no executable config is present.
- **Important symbols/configuration**:
  - Commented note: “no testsuite password”.
  - Commented credential hints for `root` and `myuser` passwords.
- **Dependencies**: Indirectly depends on the surrounding test harness honoring these credential assumptions during setup.
- **Integration role**: Serves as human-readable fixture metadata alongside `su.test`, helping maintainers understand required account/password state.
- **Risks**:
  - Credentials are in comments only; if harness behavior changes, this file may drift from reality.
  - Plaintext password hints can be sensitive if copied outside controlled test environments.
- **Study notes**:
  - Treat this as documentation, not a parsed input file.
  - Verify where `save_config/change_config` load account state to confirm whether this file is consumed or just informational.

### `sources/base-system/shadow/tests/su/12_su_child_failure/su.test`
- **Purpose**: Validates that `su` returns the child command’s failure status when running `false` under `myuser`.
- **Important symbols/configuration**:
  - `set -e`: fail fast for unexpected errors.
  - Sources shared helpers: `../../common/config.sh`, `../../common/log.sh`.
  - `log_start`, `log_status`: standardized test lifecycle logging.
  - `save_config`, `change_config`, `restore_config`: test environment/account state management.
  - `trap '... restore_config' 0`: cleanup + failure logging on exit unless cleared.
  - Core assertion flow:
    - Run: `su -l myuser -c false`.
    - Capture nonzero status in `status`.
    - Assert: `[ "$status" = "1" ]`.
- **Dependencies**:
  - Shell (`/bin/sh`) behavior for `set -e`, trap handling, and short-circuit logic.
  - Presence of user `myuser` and valid auth setup from harness.
  - Functional `su` binary from shadow package under test.
- **Integration role**: One focused regression/behavior test in shadow’s `su` test suite; confirms status propagation from child process to caller.
- **Risks**:
  - Subtle `set -e` interactions can differ across shells if executed outside expected environment.
  - Assumes child failure maps to exit code `1`; platform/implementation changes could alter expected code.
  - Auth prompts/TTY requirements could make this flaky if harness setup is incomplete.
- **Study notes**:
  - The `&& exit || { status=$?; }` construct intentionally avoids aborting under `set -e` while preserving failure code.
  - Cleanup is robust: trap is explicitly cleared only after success path restores config.

