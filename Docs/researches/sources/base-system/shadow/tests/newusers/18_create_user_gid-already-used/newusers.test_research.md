# Research: sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/newusers.test

Source group: `group-006666-1a7503ec101c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/config.txt`
- **Purpose**: No content is provided (empty file in this work item). Likely used as a per-test config override placeholder, but no active behavior can be confirmed from this file alone.
- **Important symbols/configuration**: None present.
- **Dependencies**: None directly visible.
- **Integration role**: If consumed, it would be via shared test helpers (`config.sh`) during `save_config`/`change_config`/`restore_config`; this cannot be verified from empty content.
- **Risks**: Silent no-op can hide missing intended overrides; test may rely entirely on defaults.
- **Study notes**: Verify whether sibling tests populate `config.txt` and whether `change_config` reads this path conditionally.

### `sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/newusers.test`
- **Purpose**: End-to-end regression test asserting `newusers` can create a user even when the target GID is already in use.
- **Important symbols/configuration**:
  - `set -e`: aborts on first failing command.
  - Sources shared helpers: `../../common/config.sh`, `../../common/log.sh`.
  - Lifecycle: `save_config` → `change_config` → run `newusers data/newusers.list` → validate `/etc/{passwd,group,shadow,gshadow}`.
  - Exit trap: `trap 'log_status ... "FAILURE"; restore_config' 0` ensures cleanup and failure logging unless explicitly cleared.
  - Success path ends with `log_status ... "SUCCESS"`, `restore_config`, `trap '' 0`.
- **Dependencies**:
  - External command: `newusers`.
  - Test fixtures: `data/newusers.list`, `data/passwd`, `data/shadow`, `config/etc/group`, `config/etc/gshadow`.
  - Comparator utility: `../../common/compare_file.pl`.
  - Writable test environment with controllable `/etc/*` files (likely sandbox/chroot managed by harness).
- **Integration role**: Part of shadow’s `newusers` test suite, validating account/group database semantics against exact expected file snapshots.
- **Risks**:
  - Highly environment-sensitive if isolation is incomplete (touches `/etc/*` paths).
  - Exact-file comparisons are brittle to formatting/order differences not functionally relevant.
  - `set -e` plus trap is robust, but partial writes before failure still depend on `restore_config` correctness.
- **Study notes**:
  - Confirm expected behavior source: whether reused GID should map user to existing group without group-file mutation (implied by checking `config/etc/group`).
  - Read `config.sh` to understand how `/etc` is redirected or backed up, which is critical for safe execution semantics.

