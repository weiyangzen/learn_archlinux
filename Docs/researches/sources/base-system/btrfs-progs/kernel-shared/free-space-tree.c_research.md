# Research: `sources/base-system/btrfs-progs/kernel-shared/free-space-tree.c`

## Purpose
Implements free-space-tree v2 metadata operations: create/load/populate/clear tree, add/remove free ranges, and automatic representation switching between extent items and bitmap items.

## Important Symbols / Config
- Root selection: `btrfs_free_space_root()` (global root aware for `EXTENT_TREE_V2`).
- Threshold tuning: `set_free_space_tree_thresholds()` sets `bitmap_high_thresh`/`bitmap_low_thresh` hysteresis.
- Representation conversion:
  - `convert_free_space_to_bitmaps()`
  - `convert_free_space_to_extents()`
  - `update_free_space_extent_count()` trigger point.
- Range mutation:
  - `modify_free_space_bitmap()` for bitmap mode
  - `add_free_space_extent()` / `remove_free_space_extent()` for extent mode
  - Public wrappers: `add_to_free_space_tree()`, `remove_from_free_space_tree()`.
- Block-group lifecycle integration:
  - `add_block_group_free_space()`
  - `populate_free_space_tree()`
  - `remove_block_group_free_space()`
- Tree create/load/clear:
  - `btrfs_create_free_space_tree()`
  - `load_free_space_tree()` (+ `load_free_space_bitmaps/extents` validators)
  - `btrfs_clear_free_space_tree()`.

## Dependencies
- Depends on ctree search/modify primitives, extent-buffer bit operations, transaction infra, and block-group metadata structures.

## Integration Role
- Canonical source of free-space metadata when compat-ro free-space-tree feature is enabled.
- Keeps in-memory block-group free-space ctl synchronized from tree content during mount/load.

## Risks
- Conversion correctness is sensitive to extent-count bookkeeping and bit-boundary math.
- Many invariant assertions for key ordering/range bounds; malformed tree data can force aborts.
- Operations use write-cow paths and explicit path management; stale path misuse would be high impact.

## Study Notes
- Understand two modes first: extent keys (`FREE_SPACE_EXTENT_KEY`) vs bitmap keys (`FREE_SPACE_BITMAP_KEY`).
- `modify_free_space_bitmap()` computes extent-count delta from neighbor bits (`prev_bit/next_bit`) and is easy to regress.
