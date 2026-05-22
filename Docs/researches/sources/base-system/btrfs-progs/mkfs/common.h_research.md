# Research: sources/base-system/btrfs-progs/mkfs/common.h

## Purpose
Public mkfs API/config header for mkfs internals and callers. Defines default profile policy, mkfs block layout identifiers, and mkfs entrypoints.

## Important symbols/config
- Constants:
  - `BTRFS_MKFS_SYSTEM_GROUP_SIZE` (`4M`), `BTRFS_MKFS_SMALL_VOLUME_SIZE` (`1G`).
  - Default profile macros for single vs multi-device metadata/data.
- `enum btrfs_mkfs_block`: logical IDs for tree blocks created during initial image construction.
- `default_blocks[]`: default root/ext/chunk/dev/fs/csum/free-space tree set.
- `struct btrfs_mkfs_config`:
  - Inputs: label, block sizes, feature flags, FS size, csum type, zone size.
  - Outputs: logical block addresses, generated UUIDs, final super offset.
- API declarations:
  - `make_btrfs`, `btrfs_min_dev_size`, validation/safety helpers (`test_*`).

## Dependencies
- Kernel shared btrfs UAPI structures and flags.
- `common/fsfeatures.h` for feature bit policy.
- `kernel-lib/sizes.h` for size constants.

## Integration role
Central contract between CLI orchestration (`main.c`) and low-level super/tree bootstrap (`common.c`). Also reused by device validation and size-planning paths.

## Risks
- Feature-bit interactions are spread across callers; mis-set flags here can invalidate assumptions in `main.c` and `common.c`.
- `default_blocks[]` ordering impacts initial block placement and extent/chunk references.

## Study notes
- `blocks[MKFS_BLOCK_COUNT + 1]` in config intentionally overprovisions index space for mkfs-time root placement bookkeeping.
