# Research: sources/base-system/btrfs-progs/common/extent-tree-utils.c

- Purpose: Small traversal utility to locate next data/metadata extent item while scanning extent tree.
- Important symbols/config: `btrfs_next_extent_item` loops with `btrfs_next_item` until key type is `BTRFS_EXTENT_ITEM_KEY` or `BTRFS_METADATA_ITEM_KEY`, with `max_objectid` cap.
- Dependencies: btrfs key/item accessors and `ctree` traversal primitives.
- Integration role: Simplifies callers that need filtered sequential extent-tree iteration.
- Risks: Caller must initialize and maintain valid `btrfs_path`; feature-dependent interpretation (skinny metadata/no-holes) is explicitly delegated to caller.
- Study notes: Return `1` indicates termination condition (beyond max key), not a hard error.
