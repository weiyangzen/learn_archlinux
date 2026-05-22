# Research: `sources/base-system/btrfs-progs/kernel-shared/volumes.h`

## Purpose
This header defines the core volume/chunk/device data structures and APIs used by btrfs-progs to manage device sets, chunk mapping, RAID profile metadata, and logical-to-physical translation.

## Important Symbols and Config
- `struct btrfs_device`: runtime device descriptor (fd, rw state, UUIDs, size/accounting, zoned info, discard cache).
- `struct btrfs_fs_devices`: filesystem-wide device set and scan state (`latest_devid`, `lowest_devid`, seed chain, FSID/metadata UUID transition flags, chunk allocation policy).
- `struct map_lookup` and `struct btrfs_multi_bio`: mapping tree payloads for chunk geometry and mapped I/O stripes.
- `struct btrfs_raid_attr` and `btrfs_raid_array[]`: canonical profile properties (min/max devices, copies, parity, tolerated failures, names).
- `enum btrfs_chunk_allocation_policy`: regular vs zoned chunk allocation policy switch.
- Stripe constants: `BTRFS_STRIPE_LEN` (`64KiB`) and shift helpers.
- Balance filter/convert flags (`BTRFS_BALANCE_*`) and RAID parity sentinels (`BTRFS_RAID5_P_STRIPE`, `BTRFS_RAID6_Q_STRIPE`).
- Inline helpers:
- `check_crossing_stripes()`: checks stripe-boundary crossing in block-group local space.
- `calc_stripe_length()`: computes per-stripe logical payload length based on profile.

## Declared APIs (high-value)
- Mapping and reverse mapping: `__btrfs_map_block()`, `btrfs_map_block()`, `btrfs_rmap_block()`.
- Chunk discovery/loading: `btrfs_read_sys_array()`, `btrfs_read_chunk_tree()`, `btrfs_add_system_chunk()`.
- Allocation paths: `btrfs_alloc_chunk()`, `btrfs_alloc_data_chunk()`, `btrfs_insert_dev_extent()`.
- Device lifecycle: `btrfs_scan_one_device()`, `btrfs_open_devices()`, `btrfs_close_devices()`, `btrfs_close_all_devices()`.
- RAID/profile introspection helpers (`btrfs_bg_type_to_*`, `btrfs_bg_flags_to_raid_index()`, `btrfs_bg_type_is_stripey()`).
- Repair helpers: `btrfs_fix_device_size()`, `btrfs_fix_super_size()`, `btrfs_fix_device_and_super_size()`.

## Dependencies
- Kernel-shared structures from `ctree.h`, `uapi/btrfs*.h`.
- Extent cache (`common/extent-cache.h`) for map tree and discard ranges.
- Zoned integration via forward-declared `btrfs_zoned_device_info` and zoned-aware callers in `.c` files.

## Integration Role
`volumes.h` is the contract surface between chunk/device management (`volumes.c`), zoned behavior (`zoned.c`/`zoned.h`), and higher-level filesystem operations that need stable profile semantics and mapping APIs.

## Risks and Constraints
- Flexible-array structs (`map_lookup`, `btrfs_multi_bio`) require strict size calculation (`*_size(n)` macros) to avoid memory corruption.
- Profile behavior is driven by bit flags; incorrect flag composition can silently route to wrong RAID semantics.
- FSID transition fields (`changing_fsid`, `active_metadata_uuid`, `inconsistent_super`) imply multi-stage scan consistency requirements.

## Study Notes
- Use this header first to understand the data model, then read `volumes.c` for scan/allocation/mapping state machines.
- For zoned filesystems, correlate `chunk_alloc_policy` and `zone_info` usage with `zoned.c` profile support rules.
