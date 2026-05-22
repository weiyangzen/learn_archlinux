# Research: sources/base-system/btrfs-progs/cmds/inspect.c

## Purpose
Implements the main `btrfs inspect-internal` command group (inode/logical/subvol/root resolution, min-dev-size, list-chunks, map-swapfile) and registers dump/stats subcommands.

## Important Symbols / Config
- Path/inode resolution:
  - `__ino_to_path_fd` via `BTRFS_IOC_INO_PATHS`
  - `cmd_inspect_logical_resolve` via `BTRFS_IOC_LOGICAL_INO(_V2)`.
- `cmd_inspect_min_dev_size`:
  - scans device extents from dev tree and estimates shrink floor,
    considering relocation holes, superblock mirror collision, scratch space.
- `cmd_inspect_list_chunks`:
  - scans chunk tree, enriches with blockgroup usage,
  - supports multi-key sorting (`devid,pstart,lstart,usage,length,type,profile`) and tabular output.
- `cmd_inspect_map_swapfile`:
  - validates swapfile constraints (Btrfs, NOCOW, non-compressed, extent type/profile/device)
  - computes physical start and resume offset.

## Dependencies
- Extensive kernel-shared tree/ioctl accessors and common sorting/table helpers.
- Integrates subcommand structs from `inspect-dump-super.c`, `inspect-dump-tree.c`, `inspect-tree-stats.c`.

## Integration Role
Acts as aggregation/entrypoint for internal inspection and forensic commands.

## Risks / Edge Cases
- Some operations assume mounted subvolume mapping can be discovered from mountinfo.
- Swapfile mapping rejects many valid-file shapes (holes/inline/compressed/multi-device), by design.
- Min-device-size estimate is conservative and includes extra relocation/system-chunk headroom.

## Study Notes
- Good example of combining direct tree-search ioctls with higher-level convenience commands.
- Sorting infrastructure (`compare_*`) enables composable output ordering without duplicating sort logic.
