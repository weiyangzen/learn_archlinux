# Research: sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/newusers.test

Source group: `group-006622-ade9e3f187c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/config.txt`
- **Purpose**: Per-test configuration override file, but currently empty.
- **Important symbols/configuration**: None present.
- **Dependencies**: Indirect only (consumed by shared test harness if it reads `config.txt` files).
- **Integration role**: Acts as a placeholder in this test case directory; indicates no extra config is required beyond common setup.
- **Risks**: Empty file can hide missing intended overrides if the test was expected to carry local config.
- **Study notes**: Confirm from harness code whether empty `config.txt` is expected/no-op vs. accidental omission.

### `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/newusers.test`
- **Purpose**: End-to-end regression test verifying `newusers` can create a user/group setup where numeric IDs are explicitly provided and equal (per test title/message).
- **Important symbols/configuration**:
  - `set -e`: fail fast on command errors.
  - `save_config` / `change_config` / `restore_config`: snapshot and restore account DB state.
  - `trap '...; restore_config' 0`: cleanup + failure logging on script exit unless cleared.
  - `newusers data/newusers.list`: mutation step under test.
  - `compare_file.pl` checks expected vs actual for `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Dependencies**:
  - Shared helpers: `../../common/config.sh`, `../../common/log.sh`, `../../common/compare_file.pl`.
  - Test fixtures: `data/newusers.list`, `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`.
  - System command: `newusers`.
- **Integration role**: Part of Shadow’s `newusers` test suite; validates full account database side effects, not just command exit status.
- **Risks**:
  - Touches real `/etc/*` paths, so correctness depends on isolation/chroot/containerized test environment.
  - String says “pid and gid”; likely intended “uid and gid” (wording inconsistency may confuse maintenance).
  - `set -e` + trap makes failures safe for cleanup, but partial writes before failure still rely on `restore_config` robustness.
- **Study notes**:
  - Review `data/newusers.list` to confirm exact UID/GID scenario and edge conditions.
  - Review common helper implementations to verify how backups/restores are done and whether they are atomic.

