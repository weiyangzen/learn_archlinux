# Research: sources/base-system/btrfs-progs/common/extent-cache.c

- Purpose: Red-black-tree backed extent interval cache with optional objectid dimension and range-merge insertion.
- Important symbols/config: `cache_tree_init`, `add_cache_extent`, `lookup/search_cache_extent[2]`, `insert_cache_extent[2]`, `add_merge_cache_extent`, traversal helpers (`first/next/prev/last`), free helpers.
- Dependencies: `kernel-lib/rbtree*`, `common/rbtree-utils.h`, libc allocation.
- Integration role: Reusable in-memory extent indexing primitive used by multiple metadata/data tracking routines.
- Risks: `add_merge_cache_extent` assumes no overlap beyond adjacency; violating that precondition triggers `BUG_ON` and can crash.
- Study notes: Distinguishes “covering lookup” vs “nearest search” behavior, which is important for callers doing gap/merge logic.
