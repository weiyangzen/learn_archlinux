# Research: `sources/base-system/btrfs-progs/kernel-shared/zoned.h`

## Purpose
Defines zoned-device interfaces and compile-time behavior for btrfs-progs, including zoned model metadata, superblock logging zone layout, and helpers/stubs that gate zoned features.

## Important Symbols and Config
- `enum btrfs_zoned_model`: `ZONED_NONE`, `ZONED_HOST_AWARE`, `ZONED_HOST_MANAGED`.
- `struct btrfs_zoned_device_info`: zone size/count, active-zone limits, zone descriptors, emulation flag.
- Superblock log-zone constants:
- `BTRFS_NR_SB_LOG_ZONES` (2 zones per mirror location).
- mirror offsets: primary `0`, first copy `512GiB`, second copy `4TiB`.
- Inline utilities:
- `sbread()/sbwrite()` wrappers around `btrfs_sb_io()` in zoned builds.
- `zone_is_sequential()`, `btrfs_dev_is_empty_zone()`, `btrfs_dev_is_sequential()`.
- `sb_zone_number()` computes mirror-to-zone mapping based on zone-size shift.
- Feature gating with `#ifdef BTRFS_ZONED`:
- zoned-enabled declarations provide runtime implementations.
- zoned-disabled path provides mostly no-op or `-EOPNOTSUPP` stubs.

## Exported APIs
- Discovery and validation: `zoned_model()`, `zone_size()`, `btrfs_get_zone_info()`, `btrfs_check_zoned_mode()`.
- Zone lifecycle: `btrfs_reset_dev_zone()`, `btrfs_reset_zones()`, `zero_zone_blocks()`.
- Allocation/load support: `btrfs_find_allocatable_zones()`, `btrfs_load_block_group_zone_info()`.
- Metadata handling: `btrfs_sb_io()`, `btrfs_wipe_temporary_sb()`, `btrfs_sb_zone_exists()`.
- Runtime bookkeeping helpers: `btrfs_get_dev_zone_info_all_devices()`, `btrfs_reset_chunk_zones()`.

## Dependencies
- Pulls in `volumes.h` and `disk-io.h` types for device/fs integration.
- Uses block-zone kernel UAPI (`<linux/blkzoned.h>`) when zoned support is compiled in.

## Integration Role
`zoned.h` is the compatibility boundary between generic volume logic and zoned-specific behavior, letting the rest of btrfs-progs compile on systems with/without zoned support while preserving consistent call sites.

## Risks and Constraints
- Stub mode (`!BTRFS_ZONED`) may hide operational gaps until runtime checks; callers must still enforce incompat-feature correctness.
- `sb_zone_number()` assumes valid mirror index and power-of-two zone sizing logic.
- Active-zone and sequential-zone helpers depend on accurate `zone_info` population from `zoned.c`.

## Study Notes
- Pair this header with `zoned.c` to understand real behavior vs stub behavior.
- Verify each caller’s expectation under both compile modes, especially reset and superblock I/O paths.
