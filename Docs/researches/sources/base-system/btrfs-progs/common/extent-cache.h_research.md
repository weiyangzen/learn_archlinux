# Research: sources/base-system/btrfs-progs/common/extent-cache.h

- Purpose: Type and API definitions for extent cache trees.
- Important symbols/config: `struct cache_tree`, `struct cache_extent` (`objectid,start,size`), APIs for lookup/search/insert/remove/free, macro generators for type-specific free wrappers.
- Dependencies: `kerncompat.h` and rb-tree headers.
- Integration role: Shared abstraction for interval management across btrfs-progs internals.
- Risks: API expects non-overlapping extents for most operations; misuse can yield `-EEXIST` or assertion failures.
- Study notes: `cache_tree_empty` inline simplifies fast-path checks in callers.
