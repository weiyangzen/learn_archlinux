# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/028-block-group-tree/test.sh

Source group: `group-001121-ca2426eb89d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/028-block-group-tree/test.sh`

### Purpose
Smoke-test that `mkfs.btrfs` can create a filesystem with the `block-group-tree` feature and that the resulting superblock advertises it.

### Important symbols / configuration
- `source "$TEST_TOP/common"`: imports shared test harness helpers and variables.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: hard prerequisite checks for required binaries.
- `setup_root_helper`, `prepare_test_dev`: test-device and privilege setup from harness.
- `run_check_mkfs_test_dev -O block-group-tree`: runs `mkfs` on prepared device with feature option enabled.
- Verification pipeline:
  - `run_check_stdout $SUDO_HELPER "$TOP/btrfs" inspect-internal dump-super "$TEST_DEV"`
  - `grep -q BLOCK_GROUP_TREE || _fail "block group tree not created"`

### Dependencies
- External tools: `mkfs.btrfs`, `btrfs` CLI (`inspect-internal dump-super`).
- Test framework contract from `common` (all helper functions + env vars like `TEST_DEV`, `TOP`, `SUDO_HELPER`, `TEST_TOP`).
- Privileged execution context (direct block-device operations).

### Integration role
- Part of `mkfs-tests` in `btrfs-progs`; validates a specific mkfs feature flag at creation time.
- Acts as a low-cost regression guard ensuring feature metadata is written and visible in superblock inspection output.

### Risks / limitations
- String-match based assertion (`grep BLOCK_GROUP_TREE`) is format-sensitive to CLI output changes.
- Only checks presence in superblock dump; does not validate runtime behavior or deeper structural correctness of block-group tree.
- Environment-sensitive due to root/device setup requirements.

### Study notes
- To understand failure modes, inspect `common` for semantics of `run_check_*` and `_fail`.
- This is a capability/advertisement test, not a full functional test of block-group-tree operations.

