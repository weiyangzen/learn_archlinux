# Research: sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/useradd.test

Source group: `group-007258-0a51c0f65a00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/config.txt`
- **Purpose**: Empty per-test config override file; likely present to satisfy test harness conventions where each case can provide custom settings.
- **Important symbols/configuration**: None defined in this file.
- **Dependencies**: Indirectly depends on harness logic in `../../common/config.sh` that may read/use this file path.
- **Integration role**: Placeholder signaling “no extra config needed” for this test case while still fitting standard test directory structure.
- **Risks**: Easy to assume it is unused noise and delete it; if harness expects file existence, removal could break discovery or setup behavior.
- **Study notes**: Verify in `common/config.sh` whether empty `config.txt` triggers defaults, and whether file presence itself is semantically meaningful.

### `sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/useradd.test`
- **Purpose**: Regression/behavior test validating that `useradd -r -F` (system user creation) writes subordinate ID entries to both `/etc/subgid` and `/etc/subuid`.
- **Important symbols/configuration**:
  - `set -e`: abort on first failing command.
  - `log_start`, `log_status`: structured test logging.
  - `save_config`, `change_config`, `restore_config`: harness-managed environment/file state controls.
  - `trap '...; restore_config' 0`: ensures cleanup and failure status on exit unless explicitly cleared.
  - `useradd -r -F foo`: core operation under test.
  - `diff -au data/subgid /etc/subgid` and `diff -au data/subuid /etc/subuid`: exact expected-output assertions.
- **Dependencies**:
  - Harness scripts: `../../common/config.sh`, `../../common/log.sh`.
  - System tools: `useradd`, `diff`, shell coreutils.
  - Fixture files: `data/subgid`, `data/subuid`.
  - Writable test environment that can safely modify `/etc/subuid` and `/etc/subgid` (likely isolated/chroot/container).
- **Integration role**: One targeted test case in Shadow’s `subids` suite, covering system-account subordinate-ID allocation semantics.
- **Risks**:
  - High environment sensitivity: touching real `/etc/*` files is dangerous outside isolation.
  - Non-idempotence if cleanup fails (e.g., interrupted run before `restore_config`).
  - Assumes deterministic subid output matching fixtures exactly; can fail if allocation policy changes.
  - Hardcoded username `foo` may conflict if preexisting in test environment.
- **Study notes**:
  - Clarify semantics of `-F` in current Shadow version and why combined with `-r` should allocate subids.
  - Inspect fixture generation logic to understand expected subid ranges/order.
  - Confirm whether test runner guarantees namespace/isolation and pre-run account absence.

