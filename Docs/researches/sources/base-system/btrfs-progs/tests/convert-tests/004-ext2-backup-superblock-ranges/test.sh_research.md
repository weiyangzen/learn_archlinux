# Research: sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/test.sh

## Purpose
Test driver for btrfs-progs convert test `004-ext2-backup-superblock-ranges`; verifies ext2 images with tricky backup superblock ranges can be converted to btrfs and rolled back safely.

## Important Symbols / Config
- `source "$TEST_TOP/common" || exit`: imports shared test harness and exits if unavailable.
- Prerequisite checks:
  - `check_prereq btrfs-convert`
  - `check_prereq btrfs`
  - `check_global_prereq e2fsck`
  - `check_global_prereq xzcat`
- Environment setup:
  - `setup_root_helper`
  - `prepare_test_dev`
- Overrides harness function `check_image()` to define this test’s per-image validation pipeline.
- Final dispatcher: `check_all_images` (iterates image fixtures in directory via common harness behavior).

## Dependencies
- Shared harness script at `$TEST_TOP/common` for helpers (`run_check`, mount helpers, image iteration, env vars like `TOP`, `TEST_DEV`, `TEST_MNT`, `SUDO_HELPER`).
- External tools: `e2fsck`, `btrfs-convert`, `btrfs`, `xzcat`, `umount`.
- Fixture images (`*.e2image.raw.xz`) in same directory.

## Integration Role
`check_image()` enforces end-to-end integrity for each fixture:
1. Validate original ext2 state (`e2fsck -n -f`).
2. Convert to btrfs (`btrfs-convert`).
3. Validate converted FS (`btrfs check`, `btrfs inspect-internal dump-super`).
4. Mount and validate saved ext2 rollback image at `$TEST_MNT/ext2_saved/image`.
5. Re-check btrfs, rollback via `btrfs-convert -r`, then verify ext2 again.
6. Remove test device image (`rm -f "$TEST_DEV"`).

This script is a regression guard for known failure modes listed in comments: free-space-tree asserts, inode-copy errors, discontinuous/overlapping extents, and rollback failures.

## Risks
- Heavy reliance on harness globals means subtle breakage if `$TEST_TOP/common` interfaces change.
- `rm -f "$TEST_DEV"` assumes `TEST_DEV` is safely scoped by harness; misconfiguration could delete unintended paths.
- Tool output is only pass/fail through `run_check`; root-cause visibility depends on harness logging detail.

## Study Notes
- The explicit `dump-super` step is useful for diagnosing metadata-placement bugs after conversion.
- This test is stronger than simple convert checks because it validates both forward conversion and reverse rollback on each image variant.
