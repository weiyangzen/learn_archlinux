# Research: sources/base-system/btrfs-progs/libbtrfsutil/btrfs_tree.h

## Purpose
Defines on-disk/tree item constants and packed structures for B-tree objects retrieved via tree-search ioctls.

## Important symbols/config
- Object IDs and key types (`BTRFS_ROOT_TREE_OBJECTID`, `BTRFS_FS_TREE_OBJECTID`, `BTRFS_ROOT_REF_KEY`, `BTRFS_ROOT_BACKREF_KEY`, `BTRFS_ORPHAN_ITEM_KEY`, etc.).
- Packed key/item structs (`btrfs_disk_key`, `btrfs_root_item`, `btrfs_root_ref`, `btrfs_dir_item`, `btrfs_timespec`, qgroup structures).
- Profile/space flags and helper inline conversions (`chunk_to_extended`, `extended_to_chunk`).
- Qgroup status bits and version markers.

## Dependencies
- Includes `btrfs.h`; consumed through `btrfsutil_internal.h` and directly interpreted in `subvolume.c` search-buffer parsing.

## Integration role
- Supplies structural schema for parsing raw search buffers (`BTRFS_IOC_TREE_SEARCH`) without pulling full kernel tree code.
- Enables lib code to extract subvolume lineage, names, and orphan lists safely.

## Risks
- Packed little-endian fields require explicit conversion; naive dereference breaks on alignment/endian boundaries.
- Reused/obsolete key IDs require careful interpretation across kernel generations.

## Study notes
- `subvolume.c` uses these definitions with custom unaligned access helpers, not direct field reads.
- Central to understanding privileged iterator/path construction logic.
