# Research: sources/base-system/btrfs-progs/check/repair.c

## Purpose
Implements shared repair/check helpers for tree-key fixups, corrupt extent recording, used-block discovery, block-group accounting rebuild, orphan device-extent removal, and per-block structural validation hooks.

## Important symbols and configuration
- `int opt_check_repair`: global mode flag (declared extern in header) influencing broader check behavior.
- Key mutation helpers:
- `btrfs_fixup_low_keys()`: propagates corrected low keys upward in parent nodes.
- `btrfs_set_item_key_unsafe()`: fsck-only item-key rewrite bypassing normal safety checks.
- Corruption tracking:
- `btrfs_add_corrupt_extent_record()`: inserts records into `info->corrupt_blocks` extent cache.
- Used-space discovery:
- `btrfs_mark_used_tree_blocks()`: marks/pins extents reachable from chunk/tree/(optional block-group) roots.
- `btrfs_mark_used_blocks()`: marks extents from extent roots plus remap tree traversal.
- Accounting rebuild:
- `btrfs_fix_block_accounting()`: recomputes block-group/superblock bytes_used from discovered used extents.
- Device-extent cleanup:
- `btrfs_remove_dev_extent()`: transactionally remove orphan dev extent item and adjust device `bytes_used`.
- Structural checker bridge:
- `btrfs_check_block_for_repair()`: run node/leaf checker; if corrupt in extent tree, enqueue corrupt extent record.

## Dependencies
- Tree and transaction internals: `ctree`, `disk-io`, `transaction`, `accessors`, `tree-checker`, `volumes`, `extent_io`.
- Extent bitmap/cache utilities: `extent-io-tree`, `common/extent-cache.h`.
- Logging/error reporting via `common/messages.h`.

## Integration role
- Widely called from `check/main.c` and `check/mode-lowmem.c` for repair actions during fsck workflows.
- `btrfs_fix_block_accounting()` is also consumed by conversion/check flows to rebaseline usage metadata.
- `btrfs_mark_used_blocks()` is reused by cache-clearing utilities (`common/clear-cache.c`).

## Risks and edge cases
- Traversal routines recurse through tree blocks; malformed trees can still trigger expensive walks despite duplicate-range guards.
- `btrfs_set_item_key_unsafe()` is intentionally dangerous and depends on caller correctness; misuse can break key ordering.
- `btrfs_remove_dev_extent()` adjusts `bytes_used` defensively (clamps to zero on underflow warning), signaling potential prior metadata inconsistency.
- Accounting rebuild accuracy depends on successful extent-tree/remap traversal; early errors can leave partial results.
- Checker only records corrupt blocks for extent-tree owner; corruption in other trees is reported upstream but not added to this specific record cache.

## Study notes
- Marking logic distinguishes pinning (`pinned_extents`) vs dirty-bit marking depending on target tree.
- `populate_used_from_extent_root()` accepts both `EXTENT_ITEM` and `METADATA_ITEM`; validates sector alignment before marking.
- `btrfs_fix_block_accounting()` resets every block group to zero-used first, then reapplies usage from marked ranges and updates superblock bytes-used.
