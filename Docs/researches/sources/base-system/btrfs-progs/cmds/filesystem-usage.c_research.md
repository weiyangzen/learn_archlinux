# Research: sources/base-system/btrfs-progs/cmds/filesystem-usage.c

## Purpose
Implements `btrfs filesystem usage` and shared helpers to compute overall/per-profile/per-device space usage from chunk tree + ioctl space info.

## Important Symbols / Config
- Data acquisition:
  - `load_chunk_info` via tree search on `BTRFS_CHUNK_TREE_OBJECTID`
  - `load_device_info` via `BTRFS_IOC_FS_INFO` + `device_get_info`
  - `load_space_info` via `BTRFS_IOC_SPACE_INFO`.
- Exported helpers (`filesystem-usage.h`):
  - `load_chunk_and_device_info`, `print_device_chunks`, `print_device_sizes`, `dev_to_fsid`.
- RAID56 handling:
  - `get_raid56_logical_ratio`, `get_raid56_space_info` approximate raw/logical mapping using stripes/parity counts.
- Overall report:
  - `print_filesystem_usage_overall` computes allocated/unallocated/missing/slack, data/metadata ratio, estimated free/min free.
- Formatters:
  - linear output and tabular matrix `_cmd_filesystem_usage_tabular`.

## Dependencies
- ioctl + tree-search helpers, sysfs/device helpers, string-table formatting.
- Reused by `device usage` command for per-device chunk summaries.

## Integration Role
Central accounting module used directly by `filesystem usage` and indirectly by `device usage`.

## Risks / Edge Cases
- Without root, chunk details may be unavailable (`-EPERM`), reducing per-device precision.
- RAID56 values can be unreliable if chunk details are missing; explicitly warned.
- Seed device detection may depend on kernel/sysfs support or fallback superblock reads.

## Study Notes
- Distinguishes raw (physical) vs logical accounting consistently (`r_*`, `l_*` naming).
- Includes zoned filesystem metrics (`zone_unusable`, zone size) when supported.
