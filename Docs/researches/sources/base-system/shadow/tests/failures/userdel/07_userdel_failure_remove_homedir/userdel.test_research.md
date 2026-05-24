# Research: sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/userdel.test

Source group: `group-005548-a51e0b500326`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/config.txt`

- **Purpose**
  - Test fixture seed data: defines supplemental group state used by the `userdel` failure scenario.
- **Important symbols/configuration**
  - `group foo, GID 1000`: ensures group `foo` exists with deterministic GID for the test.
- **Dependencies**
  - Consumed by shared test harness helpers (`save_config` / `change_config` in common scripts) that materialize account database state.
- **Integration role**
  - Provides baseline `/etc/group` content so `foo` ownership/chown and later account-file comparisons are stable.
- **Risks**
  - Hard-coded `GID 1000` can collide if test isolation is broken or host contamination leaks into run context.
- **Study notes**
  - Minimal fixture indicates this case is focused on `userdel -r` home-removal failure path, not group-management edge behavior.

### FILE: `sources/base-system/shadow/tests/failures/userdel/07_userdel_failure_remove_homedir/userdel.test`

- **Purpose**
  - Validates that `userdel -r foo` returns the expected failure code and error message when home-directory removal fails, while still keeping account DB files in expected final state.
- **Important symbols/configuration**
  - `set -e`: fail-fast shell behavior.
  - `trap ... 0`: cleanup/restore and failure logging on exit; trap is updated after creating `/home/foo` to also remove test directory.
  - `. ../../../common/config.sh`, `. ../../../common/log.sh`: shared harness functions (`log_start`, `save_config`, `change_config`, `restore_config`, `log_status`).
  - Fault injection:  
    - `LD_PRELOAD=../../../common/rmdir_failure.so`
    - `FAILURE_PATH=/home/foo`
    - Forces `rmdir` failure for target path.
  - Expected exit status: `12`.
  - Golden-output assertion: `diff -au data/userdel.err tmp/userdel.err`.
  - Postconditions: compare `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow` with expected files via `compare_file.pl`.
- **Dependencies**
  - Shared test harness scripts and Perl comparator.
  - `rmdir_failure.so` preload library for deterministic syscall failure simulation.
  - System tools: `userdel`, `mkdir`, `touch`, `chown`, `diff`, `cat`, `rm`.
- **Integration role**
  - Negative-path regression test in Shadow’s `userdel` suite, ensuring error reporting + status contract for home-removal failure and consistent account-file updates.
- **Risks**
  - Relies on environment allowing `LD_PRELOAD`; restricted loaders/sanitized environments could invalidate the injection.
  - Uses real `/home/foo`; weak isolation could interfere with host state if sandboxing/containerization is absent.
  - Exit-code contract (`12`) is implementation-specific; upstream changes could require fixture updates.
- **Study notes**
  - The test intentionally expects command failure (`&& exit 1 || status=$?`) and then asserts exact semantics.
  - Cleanup sequence is careful: config restore plus explicit home removal to avoid residue even on mid-test failure.

