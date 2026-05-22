# Research: `sources/base-system/btrfs-progs/kernel-shared/dir-item.c`

## Purpose
Implements Btrfs directory/xattr item insertion, lookup, match, and deletion logic inside B-tree leaves, including hash-collision overflow handling and validation for dir item payload layout.

## Important symbols and config
- Core insertion helper: `insert_with_overflow()`.
  - Handles `-EEXIST` by checking same-name collision and extending item payload when hash key collides with different name.
- Public operations:
  - `btrfs_insert_xattr_item()`
  - `btrfs_insert_dir_item()` (writes both `DIR_ITEM` and optional `DIR_INDEX`)
  - `btrfs_lookup_dir_item()`
  - `btrfs_lookup_dir_index_item()`
  - `btrfs_delete_one_dir_name()`
  - `btrfs_match_dir_item_name()`
- Validation gate: `verify_dir_item()` checks name/data length limits and xattr-specific name limits.

## Dependencies
- Tree/path/item primitives from `ctree.h`, `extent_io.h`, `accessors.h`, and transaction handling.
- Hashing via `btrfs_name_hash()`.
- Leaf mutation helpers (`btrfs_insert_empty_item`, `btrfs_extend_item`, `btrfs_del_item`, `btrfs_truncate_item`, extent-buffer read/write/memmove helpers).

## Integration role
- Used by higher-level inode, fs-tree, and xattr paths to maintain directory entries and secondary index ordering.
- Ensures on-leaf packed dir-entry format consistency when multiple dir records share one item slot.
- Supports metadata update sequencing by setting dir transid and marking leaf dirty after mutation.

## Risks and caveats
- `btrfs_insert_xattr_item()` has a hard `BUG_ON(IS_ERR(dir_item))`; no graceful fallback for oversize/problematic xattr insert path.
- Corruption handling in deletion is conservative: if computed sub-item length is suspicious, entire item is deleted.
- Collision handling assumes name matching via linear scan in item payload; malformed payload can lead to NULL matches and recovery-oriented behavior.

## Study notes
- The two-index insert logic (`DIR_ITEM` + `DIR_INDEX`) is skipped for `tree_root`; this is an important special case.
- `btrfs_match_dir_item_name()` is the critical parser for packed variable-sized entries; understand its `cur/this_len` walk thoroughly.
- For reliability analysis, inspect callers that pass `mod` into lookup functions, as this controls COW/search-slot write intent.
