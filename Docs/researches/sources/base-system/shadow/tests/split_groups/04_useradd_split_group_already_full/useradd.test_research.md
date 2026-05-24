# Research: sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/useradd.test

Source group: `group-006917-38b86101c863`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/config.txt`
- **Purpose**: Declares test fixture context for a split-group scenario where a user is added to a group that is already beyond a configured per-line member limit.
- **Important symbols / configuration**:
  - Comments note known credentials for test accounts (`root`, `myuser`), likely used by shared harness setup.
  - `user foo, in group users` indicates pre-seeded account/group state expected before the test action.
- **Dependencies**:
  - Consumed indirectly by shared test setup scripts (`config.sh` via `change_config`/fixture loading pattern).
  - Depends on test harness conventions for parsing plain-text fixture directives.
- **Integration role**:
  - Provides baseline identity/group topology so `useradd.test` can exercise behavior when appending supplementary group membership to a “full” split-group entry.
- **Risks / edge cases**:
  - If fixture parser semantics change, this minimal declaration may no longer seed state as intended.
  - Credential comments can become stale and mislead debugging if underlying fixture data changes.
- **Study notes**:
  - Verify where and how `config.txt` lines are interpreted in `../../common/config.sh`.
  - Check companion `data/*` files to confirm the exact expected split-group representation.

### `sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/useradd.test`
- **Purpose**: End-to-end regression test for `useradd -G foo foo4` when target supplementary group already exceeds normal member capacity (split-group behavior).
- **Important symbols / configuration**:
  - `set -e`: hard-fails on first command error.
  - `log_start`, `log_status`: standardized test lifecycle logging.
  - `save_config` / `restore_config` / `change_config`: harness-controlled mutation and rollback of system account files.
  - `trap '...FAILURE...restore_config' 0`: ensures cleanup and failure logging on abnormal exit; cleared on success via `trap '' 0`.
  - Validation via `../../common/compare_file.pl` against golden files: `data/passwd`, `data/group`, `data/shadow`, `data/gshadow`.
- **Dependencies**:
  - Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`.
  - Perl comparator utility and expected fixture outputs in local `data/`.
  - System tools/files: `useradd`, `/etc/passwd`, `/etc/group`, `/etc/shadow`, `/etc/gshadow`.
- **Integration role**:
  - Confirms user/group database updates are correct and stable across all four account databases after split-group append logic.
  - Acts as a guardrail for regressions in shadow’s group membership write path.
- **Risks / edge cases**:
  - Writes to real `/etc/*` paths in test environment; isolation is critical.
  - `set -e` + trap makes failures safe but can obscure the first failing assertion unless logs are captured.
  - Test assumes deterministic ordering/format in account files; formatting changes could cause false negatives.
- **Study notes**:
  - Inspect `data/group` expected structure to understand exact split-group line continuation rules being asserted.
  - Review `change_config` implementation to see which limits/settings (e.g., max members per group entry) are being forced for this case.

