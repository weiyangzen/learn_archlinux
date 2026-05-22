# Research: `sources/base-system/btrfs-progs/kernel-shared/volumes.c`

## Purpose
Implements btrfs-progs device/chunk control plane: RAID profile metadata, scanned device registry, chunk and dev-extent allocation, logical<->physical mapping, chunk-tree/sys-array ingestion, RAID56 parity-write path, and size-repair helpers.

## Important Symbols and Control Paths
- Global RAID profile table: `btrfs_raid_array[]`.
- In-memory scan registry: static `fs_uuids` list of `btrfs_fs_devices`.
- FSID transition matchers:
- `find_fsid_with_metadata_uuid()`, `find_fsid_inprogress()`, `find_fsid_changed()`, `find_fsid_reverted_metadata()`.
- Device attach path: `device_list_add()` (creates/updates `btrfs_fs_devices` and `btrfs_device` entries).
- Open/close lifecycle: `btrfs_open_devices()`, `btrfs_close_devices()`, `btrfs_close_all_devices()`.
- Dev extent allocation search:
- `find_free_dev_extent_start()` with policy hooks `dev_extent_search_start()` and `dev_extent_hole_check()` (regular vs zoned).
- Chunk allocation pipeline:
- `init_alloc_chunk_ctl*()` -> `decide_stripe_size*()` -> `create_chunk()` -> `btrfs_alloc_chunk()`.
- Explicit 1:1 data chunk placement: `btrfs_alloc_data_chunk()`.
- Mapping read/write core: `__btrfs_map_block()` (RAID1/10/56, DUP, remap tree, stripe-tree override).
- Reverse mapping: `btrfs_rmap_block()`.
- Chunk-tree/sys-array loaders: `btrfs_read_sys_array()`, `btrfs_read_chunk_tree()`, `read_one_chunk()`, `read_one_dev()`.
- RAID56 write path: `write_raid56_with_parity()` + helpers `split_eb_for_raid56()`, `rmw_eb()`, parity sort.
- Repair operations:
- `btrfs_fix_device_size()`, `btrfs_fix_super_size()`, `btrfs_fix_device_and_super_size()`.

## Dependencies
- Tree and transaction operations from `kernel-shared/ctree.h`, `disk-io.h`, `transaction.h`.
- RAID parity generators from `kernel-lib/raid56.h`.
- Zoned allocation constraints via `kernel-shared/zoned.h`.
- Buffer IO and extent helpers: `extent_io.h`, `accessors.h`, `tree-checker.h`.
- Device utilities for size and open behavior.

## Integration Role
- Acts as the central mapper/allocation backend for btrfs-progs tooling.
- Consumes superblock + chunk tree metadata and populates `fs_info->mapping_tree`.
- Exposes mapping APIs used by read/write paths and recovery code.
- Coordinates with zoned logic by switching policy (`chunk_alloc_policy`) and alignment/zone checks.

## Notable Behavior
- RAID geometry is derived from profile attributes; chunk sizing is capped and aligned, with adaptive fallback when devices are insufficient.
- Missing devices are represented by synthetic `btrfs_device` entries to keep maps readable during degraded scans.
- RAID56 mapping can return full-stripe raid maps with parity/syndrome stripes and parity-last sorting for write/recovery.
- Optional remap-tree translation (`BTRFS_BLOCK_GROUP_REMAPPED`) alters logical address before final map resolution.

## Risks
- FSID/metadata UUID migration handling is complex and order-dependent; wrong matching can cross-associate devices.
- Allocation fallback loops (`again:` in chunk allocation) rely on precise min/max stripe logic; regressions can cause premature `-ENOSPC` or oversized chunks.
- Several `BUG()/BUG_ON()` assertions mean unexpected metadata states become hard failures.
- Degraded-mode placeholders (missing devices) preserve availability but can defer hard errors to write/mount-time paths.
- Size repair writes metadata and superblocks; incorrect preconditions can risk destructive shrink interpretation.

## Study Notes
- Read in this order for comprehension: profile table/helpers -> scan/device registry -> chunk allocation -> map translation -> loaders -> repair helpers.
- For zoned filesystems, track all call sites that branch on `chunk_alloc_policy` and `zone_info` alignment.
- For debugging map errors, focus on `__btrfs_map_block()` plus `read_one_chunk()` map insertion flow.
