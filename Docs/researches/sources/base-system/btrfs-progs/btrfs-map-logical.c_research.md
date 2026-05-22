# Research: sources/base-system/btrfs-progs/btrfs-map-logical.c

## Purpose
Maps logical Btrfs addresses to physical device stripes and can optionally dump extent data to a file/stdout.

## Important Symbols/Config
- CLI: `-l` logical offset (required), `-c` mirror, `-b` bytes, `-o` output path (`-` for stdout data + stderr mapping info).
- Search helper `map_one_extent` locates nearest extent item (`BTRFS_EXTENT_ITEM_KEY`/`BTRFS_METADATA_ITEM_KEY`) in extent tree.
- Mapping helper `__print_mapping_info` uses `btrfs_map_block` and iterates mirrors (`btrfs_num_copies`).
- Data extraction helper `write_extent_content` reads from disk by logical range and writes buffered chunks (`64K`).

## Dependencies
- Internal tree, volume, extent, and disk I/O APIs; requires open ctree and device access.

## Integration Role
Standalone forensic/diagnostic utility for understanding RAID/mirror placement and extracting raw logical-range contents.

## Risks
- Assumes caller range alignment with extent boundaries in several paths; edge cases can return `-ENOENT`.
- Wrong mirror/copy selections can produce unexpected data in degraded scenarios.

## Study Notes
Tool intentionally separates human-readable mapping stream from binary payload stream when output is stdout.
