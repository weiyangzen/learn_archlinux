# Research: `sources/base-system/btrfs-progs/kernel-shared/free-space-cache.h`

## Purpose
Declares in-memory free-space cache control structures and APIs used for loading, querying, and mutating block-group free-space cache state.

## Important Symbols / Config
- `struct btrfs_free_space`: rb-node keyed by offset, extent length, optional bitmap, list linkage.
- `struct btrfs_free_space_ctl`: rb root, aggregate counters (`free_space`, `free_extents`, `total_bitmaps`), allocation granularity (`unit`, `sectorsize`), and owner metadata.
- APIs: `load_free_space_cache()`, `btrfs_find_free_space()`, `btrfs_add_free_space()`, `btrfs_remove_free_space_cache()`, `btrfs_clear_free_space_cache()`, etc.

## Dependencies
- Relies on rb-tree/list infrastructure and block-group/fs/transaction forward declarations.

## Integration Role
- Header contract between free-space-cache implementation and extent/block-group allocation logic.

## Risks
- `unit`/`sectorsize` consistency is required for bitmap math correctness.
- `private` opaque pointer ties ctl lifecycle to block-group ownership; misuse can dangle.

## Study Notes
- This API models both extent-style free runs and bitmap-compressed runs in one tree.
