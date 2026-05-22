# Research: sources/base-system/btrfs-progs/tests/misc-tests/057-btrfstune-free-space-tree/test.sh

## Purpose
This test validates `btrfstune --convert-to-free-space-tree` on a prepared Btrfs test device and ensures the filesystem remains consistent after conversion.

## Important symbols/config
- `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared test harness helpers and conversion-specific utilities.
- `check_prereq mkfs.btrfs|btrfstune|btrfs`: hard prerequisite gates for required tools.
- `setup_root_helper`, `prepare_test_dev`, `check_kernel_support_acl`: environment and capability setup before filesystem operations.
- `run_check_mkfs_test_dev -O ^free-space-tree`: formats test device explicitly without free-space-tree feature.
- `run_check_mount_test_dev`, `populate_fs`, `run_check_umount_test_dev`: mount/populate/unmount lifecycle to produce realistic metadata state.
- Superblock feature guard:
  - `btrfs inspect-internal dump-super "$TEST_DEV" | grep -q "FREE_SPACE_TREE"`
  - If already enabled, `_not_run` skips test due to page-size behavior where v1 free-space cache is unavailable and free-space-tree is forced.
- Main action: `btrfstune --convert-to-free-space-tree "$TEST_DEV"`.
- Post-check: `btrfs check "$TEST_DEV"` validates filesystem integrity after conversion.

## Dependencies
- External binaries: `mkfs.btrfs`, `btrfstune`, `btrfs`, `grep`, `getconf`.
- Test framework variables/helpers: `TEST_TOP`, `TOP`, `TEST_DEV`, `SUDO_HELPER`, `run_check*`, `_not_run`, `populate_fs`.
- Requires privileged operations (mkfs/mount/tune/check), mediated by helper wrappers.

## Integration role
- Located in `misc-tests`, this script is a targeted regression/feature test for offline conversion from classic free-space cache mode to free-space-tree mode.
- It integrates with the btrfs-progs test harness and is designed to be skipped safely on environments where the initial non-free-space-tree state cannot be maintained.

## Risks and edge cases
- Environment-sensitive skip path: systems with page-size constraints may always set `FREE_SPACE_TREE`, reducing test coverage.
- Depends on correctness of shared helper scripts; failures there may appear as test-level issues.
- Uses `btrfs check` post-conversion; if check tool behavior changes across versions, test outcomes may shift.

## Study notes
- The most significant logic is the explicit precondition to create a filesystem *without* free-space-tree and then verify that precondition still holds before conversion.
- The skip rationale documents an implementation detail: some environments cannot support v1 free-space cache, so conversion becomes non-testable.
- The test is concise but exercises a full lifecycle: create -> mount/use -> unmount -> inspect -> convert -> validate.
