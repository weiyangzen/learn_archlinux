# Research: sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/useradd.test

Source group: `group-007054-ca690eea6224`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/config.txt`

- **Purpose**: No test-local configuration is defined in this file (content is empty).
- **Important symbols/configuration**: None present.
- **Dependencies**: Indirect only; the test still relies on shared config logic from `../../common/config.sh`.
- **Integration role**: Acts as a placeholder for per-test config overrides; currently all behavior comes from defaults/common helpers.
- **Risks**: Empty file means assumptions are implicit in shared harness state; future readers may miss that no local overrides are intended.
- **Study notes**: Confirm whether other subid tests use non-empty `config.txt` to understand what knobs are typically customized.

### FILE: `sources/base-system/shadow/tests/subids/20_useradd_locked_subgid/useradd.test`

- **Purpose**: Verifies `useradd` fails cleanly when `/etc/subgid` is lock-blocked (`/etc/subgid.lock` exists), and that no account-related files are modified.
- **Important symbols/configuration**:
  - `set -e`: hard-fail on unexpected command errors.
  - `save_config` / `change_config` / `restore_config`: snapshot, apply test fixture, and restore system files.
  - `trap '... restore_config; rm -f /etc/subgid.lock' 0`: cleanup on any exit path.
  - Captures `useradd foo` stderr to `tmp/useradd.err`; expects failure exit status `18`.
  - Compares stderr with golden file `data/useradd.err`.
  - Verifies unchanged `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`, `/etc/subgid`, `/etc/subuid`.
- **Dependencies**:
  - Shell harness: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - System command under test: `useradd`.
  - Writable `/etc` test environment and permission to create `/etc/subgid.lock`.
- **Integration role**: Negative-path regression test in Shadow’s subid suite, validating lock handling and rollback safety for user creation.
- **Risks**:
  - Global path `/etc/subgid.lock` can conflict with parallel test execution.
  - Exit code `18` is asserted as fixed; code mapping changes could break test even if behavior remains acceptable.
  - Relies on exact stderr text (`diff`), so message wording/localization changes can cause brittle failures.
- **Study notes**:
  - This test checks both API-level contract (exit code/message) and state integrity (no file mutation), which is strong for failure-path coverage.
  - The explicit lock file deletion before assertions ensures the post-checks are not affected by residual lock state.

