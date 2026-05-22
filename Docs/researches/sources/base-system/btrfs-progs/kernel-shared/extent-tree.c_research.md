# Research: `sources/base-system/btrfs-progs/kernel-shared/extent-tree.c`

## Purpose
Implements core extent-tree and block-group lifecycle logic for `btrfs-progs` userspace: block group discovery/caching, extent backref accounting, extent allocation/freeing, delayed-ref execution, and block-group-tree conversion handling.

## Important Symbols / Config
- `struct pending_extent_op`: internal op descriptor for delayed extent updates.
- Block-group cache/search: `btrfs_add_block_group_cache()`, `btrfs_lookup_block_group()`, `btrfs_lookup_first_block_group()`, `btrfs_find_block_group()`.
- Extent backref hashing/matching: `hash_extent_data_ref()`, `lookup_extent_data_ref()`, `insert_extent_data_ref()`, `remove_extent_data_ref()`.
- Inline backref path: `lookup_inline_extent_backref()`, `setup_inline_extent_backref()`, `update_inline_extent_backref()`.
- Refcount mutation APIs: `btrfs_inc_extent_ref()`, `btrfs_free_extent()`, `__free_extent()`.
- Allocation path: `find_free_extent()`, `btrfs_reserve_extent()`, `alloc_tree_block()`, `btrfs_alloc_tree_block()`.
- Space accounting/pinning: `update_block_group()`, `update_pinned_extents()`, `btrfs_finish_extent_commit()`.
- Delayed refs: `select_delayed_ref()`, `run_delayed_tree_ref()`, `btrfs_run_delayed_refs()`.
- BG tree conversion: `read_converting_block_groups()`, `btrfs_convert_one_bg()`, `last_converted_bg_bytenr` logic.
- Feature-gated behavior: `SKINNY_METADATA`, `EXTENT_TREE_V2`, `BLOCK_GROUP_TREE`, `REMAP_TREE`, zoning paths, `BTRFS_SUPER_FLAG_CHANGING_BG_TREE`.

## Dependencies
- Heavy coupling to `ctree`, `transaction`, `delayed-ref`, `free-space-cache`, `free-space-tree`, `extent_io`, `volumes`, `disk-io`, and checksum helpers (`crc32c`).
- Uses extent I/O trees for allocator state: `free_space_cache`, `pinned_extents`, `extent_ins`, and `excluded_extents`.

## Integration Role
- Central allocator/refcount engine invoked by tree operations, chunk/block-group management, and transaction commit.
- Bridges logical extent metadata and physical allocation state: updates extent items/backrefs, free-space tree entries, block-group usage, and super counters.
- Acts as conversion orchestrator when switching between extent-tree-owned and block-group-tree-owned BG metadata.

## Risks
- Corruption-sensitive invariants are enforced with `BUG_ON()/ASSERT()`: malformed refs or key ordering can hard-fail.
- Conversion mode branches are subtle; wrong `last_converted_bg_bytenr` routing can write BG items into wrong root.
- Allocation safety depends on multiple exclusion trees (`extent_ins`, `pinned_extents`, excluded ranges); ordering bugs can expose double allocation.
- Delayed-ref replay ordering (add before drop) is correctness-critical.
- Mixed skinny/fat metadata compatibility paths are easy to regress.

## Study Notes
- Conceptually split file into: (1) block-group cache/read/write, (2) backref primitives, (3) allocation/freeing/accounting, (4) delayed refs, (5) conversion helpers.
- Start debugging ENOSPC/double-alloc from `find_free_extent()` and `update_block_group()` interaction.
- For refcount mismatches, trace from `btrfs_run_delayed_refs()` to `run_delayed_tree_ref()` and `__free_extent()`.
