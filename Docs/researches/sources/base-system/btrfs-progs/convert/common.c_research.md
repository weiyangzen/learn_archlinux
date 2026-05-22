# Research: sources/base-system/btrfs-progs/convert/common.c

## Purpose
Builds temporary btrfs on top of source filesystem free areas and provides low-level file-extent insertion logic used during conversion.

## Important Symbols / Flow
- Temporary fs construction pipeline:
  - `make_convert_btrfs(...)` reserves free space for temp super, system chunk, metadata chunk.
  - Initializes temporary super (`BTRFS_MAGIC_TEMPORARY`) and root/chunk/dev/fs/csum/(optional bg-tree) roots.
  - Writes temporary extent and block-group items to make a coherent minimal filesystem.
- Key helpers:
  - `reserve_free_space()` first-fit allocator over `cache_tree` free ranges.
  - `setup_temp_super()`, `setup_temp_*_tree()` family.
  - `insert_temp_extent_item()` handles skinny vs non-skinny metadata encoding.
- Extent insertion for converted files:
  - `btrfs_convert_file_extent()` loops by chunked size and delegates to `__btrfs_convert_file_extent()`.
  - Overlap detection with `btrfs_search_overlap_extent()` to reuse existing extents when needed.
  - For new extents: inserts extent item, updates block groups, removes from free-space tree, inserts file extent item, bumps inode nbytes, and increments extent refs.

## Dependencies
- Deep btrfs internals: ctree, extent IO, volumes, transaction, free-space-tree APIs.
- mkfs config/features and convert context range trees.

## Integration Role
Core storage-layout and metadata correctness engine used before inode copy starts and during every data/hole extent insertion.

## Risks
- Placement assumptions are strict (ordering assertions, alignment, contiguous metadata layout).
- Error in temporary tree/bootstrap logic can make filesystem non-openable before finalize.
- Manual tree item construction is sensitive to btrfs format changes.

## Study Notes
- `BTRFS_CONVERT_META_GROUP_SIZE` fixed at 32M; comments acknowledge scalability limits and TODOs for dynamic sizing.
