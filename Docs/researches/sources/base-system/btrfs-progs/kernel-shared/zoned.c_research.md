# Research: `sources/base-system/btrfs-progs/kernel-shared/zoned.c`

## Purpose
Implements zoned-device behavior for btrfs-progs: zone discovery/reporting, zoned superblock read/write mapping, allocatable-zone search, block-group write-pointer recovery, zone reset/wipe operations, and global zoned-mode validation.

## Important Symbols and Control Paths
- Device model and queue introspection:
- `zoned_model()`, `zone_size()`, `max_zone_append_size()`, `max_active_zone_count()`.
- Zone report collection:
- `report_zones()` plus `emulate_report_zones()` fallback for regular files/devices.
- Superblock logging zone mechanics:
- `sb_write_pointer()`, `sb_log_location()`, `sb_bytenr_to_sb_zone()`, `btrfs_sb_io()`.
- Zone cleanup and zeroing:
- `btrfs_reset_dev_zone()`, `btrfs_reset_zones()`, `zero_zone_blocks()`.
- Allocation compatibility search:
- `btrfs_find_allocatable_zones()` excludes non-empty sequential regions and all superblock/log zones.
- Block-group runtime zone-state reconstruction:
- `btrfs_load_zone_info()` and profile handlers:
- `btrfs_load_block_group_single()`, `*_dup()`, `*_raid1()`, `*_raid0()`, `*_raid10()`.
- `btrfs_load_block_group_zone_info()` orchestrates profile checks and resulting `alloc_offset`/`zone_capacity`.
- Mode and fleet checks:
- `btrfs_get_dev_zone_info_all_devices()`, `btrfs_get_zone_info()`, `btrfs_check_zoned_mode()`.

## Dependencies
- Heavy coupling to `volumes` mapping (`map_lookup`, device lists) and `ctree` block-group metadata.
- Uses Linux block-zone ioctls (`BLKREPORTZONE`, `BLKGETZONESZ`, `BLKRESETZONE`) in zoned builds.
- Relies on common device utilities for queue params, size/discard/zero operations.

## Integration Role
- Provides zoned policy hooks consumed by `volumes.c` allocation and mapping code.
- Converts raw per-zone state into block-group write pointers used by metadata/data allocators.
- Enforces filesystem-level constraints (no mixed zoned/non-zoned device sets, consistent zone sizes, feature-flag consistency).

## Notable Behavior
- Supports zoned emulation with configurable power-of-two zone size (bounded by 4MiB..8GiB).
- Requires enough active zones (`BTRFS_MIN_ACTIVE_ZONES`) when hardware exposes limits.
- Data DUP/RAID1/RAID0/RAID10 support is conditional on raid-stripe-tree availability for data block groups.
- Superblock IO can pivot between paired log zones based on write-pointer and generation ordering.

## Risks
- Multiple hard exits (`exit(1)`) on invalid zoned environment/metadata paths make these routines strict and not library-soft-fail friendly.
- Active-zone accounting and write-pointer reconciliation are profile-specific and sensitive to partial/missing devices.
- Unsupported profiles (RAID5/6 in block-group load path) return errors and can block mount/recovery workflows.
- `btrfs_sb_io()` behavior depends on kernel ioctl semantics; older kernel errno behaviors are explicitly special-cased.

## Study Notes
- For superblock issues, trace `btrfs_sb_io()` together with `sb_write_pointer()` state matrix.
- For allocation anomalies on zoned filesystems, inspect `btrfs_find_allocatable_zones()` and profile-specific `btrfs_load_block_group_*` functions.
- Validate that `btrfs_check_zoned_mode()` runs before chunk allocation so `fs_info->zone_size` and policy are set.
