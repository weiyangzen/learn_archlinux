# Research: sources/base-system/btrfs-progs/tests/mkfs-tests/023-free-space-tree/test.sh

Source group: `group-001116-a0105bc7cb91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/btrfs-progs/tests/mkfs-tests/023-free-space-tree/test.sh`

### Purpose
Validates that `mkfs.btrfs` can create a filesystem with the `free-space-tree` runtime feature and that the resulting superblock reports the feature as both present and valid.

### Important symbols / configuration
- `source "$TEST_TOP/common"`: pulls in shared test harness helpers and variables.
- `check_prereq mkfs.btrfs` / `check_prereq btrfs`: hard gate on required binaries.
- `setup_root_helper`, `prepare_test_dev`: prepares privilege wrapper and disposable test block device.
- `run_check_mkfs_test_dev -O free-space-tree`: runs mkfs against `$TEST_DEV` with feature flag enabled.
- Post-checks:
  - `btrfs inspect-internal dump-super "$TEST_DEV" | grep -q FREE_SPACE_TREE`
  - `... | grep -q FREE_SPACE_TREE_VALID`
  - `_fail "...not created/not valid"` on mismatch.

### Dependencies
- Test harness from `common` (functions + env like `$TEST_DEV`, `$TOP`, `$SUDO_HELPER`).
- External tools: `mkfs.btrfs`, `btrfs`, `grep`.
- Root/sudo execution path via `$SUDO_HELPER`.

### Integration role
Part of mkfs feature regression coverage (`mkfs-tests`). It verifies on-disk metadata flags after format, not just command success, so it guards feature enablement and metadata correctness for `free-space-tree`.

### Risks / limitations
- String-grep based validation can be brittle if `dump-super` output format changes.
- Confirms flags in superblock only; does not exercise runtime behavior of free-space tree.
- Requires privileged device setup; environment issues can cause false negatives unrelated to feature logic.

### Study notes
- This test pattern is “mkfs with `-O <feature>` + `dump-super` grep for feature bits.”
- `FREE_SPACE_TREE` and `FREE_SPACE_TREE_VALID` are the key acceptance signals.
- Useful reference when adding tests for other runtime features that are represented in superblock flags.

