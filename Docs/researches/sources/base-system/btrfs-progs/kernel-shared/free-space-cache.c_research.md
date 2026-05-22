# Research: `sources/base-system/btrfs-progs/kernel-shared/free-space-cache.c`

## Purpose
Implements legacy free-space-cache loading and in-memory free-space rbtree management for block groups, including bitmap decoding and cache cleanup/removal.

## Important Symbols / Config
- Core structures:
  - `struct io_ctl` (buffer/page/CRC/generation reader state)
  - `struct btrfs_free_space_ctl` / `struct btrfs_free_space`
- Load path: `load_free_space_cache()` and `__load_free_space_cache()`.
- Validation: `io_ctl_check_generation()`, `io_ctl_check_crc()`.
- Tree operations: `tree_insert_offset()`, `tree_search_offset()`, `link_free_space()`, `unlink_free_space()`, `try_merge_free_space()`.
- Bitmap decode/merge: `search_bitmap()`, `merge_space_tree()`.
- Destruction and removal: `__btrfs_remove_free_space_cache()`, `btrfs_clear_free_space_cache()`.

## Dependencies
- Uses `ctree` metadata traversal, extent I/O for inode-backed cache file reads, CRC32C, and rb/list helpers.

## Integration Role
- Historical cache mechanism to reconstruct free-space state for a block group and verify consistency against block-group accounting.
- Provides free-space control structure used by allocator-facing components.

## Risks
- On-disk cache inconsistencies are common failure mode; loader intentionally discards/complains on mismatches.
- `diff > 0` case (cache reports more free space than BG) is treated as serious corruption risk.
- Complex parsing over extent-backed inode data must keep offsets/CRCs/generation in sync.

## Study Notes
- `merge_space_tree()` intentionally canonicalizes bitmap entries into extents for easier verification.
- `btrfs_clear_free_space_cache()` removes header, data extents, and inode item, including backref cleanup.
