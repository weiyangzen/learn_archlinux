# Research: sources/base-system/btrfs-progs/btrfs-debugfs

## Purpose
Python debug utility that queries Btrfs metadata via search ioctl to print file extent mappings or data block-group usage.

## Important Symbols/Config
- Defines ctypes structs for `btrfs_ioctl_search_args`, `btrfs_ioctl_search_header`, extent/block-group items.
- Hardcodes search ioctl number (`3228603409`) for v2 search args layout.
- Modes:
- `--file`: iterate `BTRFS_EXTENT_DATA_KEY` items for a regular file and report logical/disk extents.
- `--block-group`: scan `BTRFS_BLOCK_GROUP_ITEM_KEY` in extent tree and compute free/usage summary.
- Uses `advance_search` pagination logic on min objectid/type/offset.

## Dependencies
- Python stdlib (`os`, `fcntl`, `ctypes`, `argparse`, `stat`) and kernel ioctl ABI compatibility.

## Integration Role
Low-level inspection tool for developers/operators when investigating layout, fragmentation, and free-space balancing heuristics.

## Risks
- IOCTL number and structure packing are architecture/ABI sensitive.
- Read-only diagnostic intent, but wrong assumptions can yield misleading output.

## Study Notes
Script predates some modern wrappers; keep in sync with kernel UAPI changes before relying on it in automated tooling.
