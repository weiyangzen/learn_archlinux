# Research: `sources/base-system/btrfs-progs/kernel-shared/extent_io.h`

## Purpose
Header defining `extent_buffer` representation, flag bits, bitmap helpers, and the public API for extent-buffer memory, dirty-state, and disk I/O operations.

## Important Symbols / Config
- Flags: `EXTENT_BUFFER_UPTODATE`, `EXTENT_BUFFER_DIRTY`, `EXTENT_BUFFER_BAD_TRANSID`, `EXTENT_BUFFER_DUMMY`.
- Block-group type bits: `BLOCK_GROUP_DATA`, `BLOCK_GROUP_METADATA`, `BLOCK_GROUP_SYSTEM`.
- Bitmap endian-safe macros: `BIT_BYTE`, `BITMAP_FIRST_BYTE_MASK`, `BITMAP_LAST_BYTE_MASK`, `le_test_bit()`.
- `struct extent_buffer`: cache node, bytenr, len, refs, flags, fs pointer, inline `data[]`.
- Inline helpers: `extent_buffer_get()`, `set/clear/ test_extent_buffer_uptodate()`.
- Exposed APIs include allocation/search/free, mem ops, dirty ops, disk IO ops, bitmap ops, cache init/free, and child readahead.

## Dependencies
- Includes `bitops`, `list`, `extent-cache` primitives; forward-declares `btrfs_fs_info` and transaction handle.

## Integration Role
- Contract shared by metadata tree code (`ctree`/item accessors) and low-level IO implementation (`extent_io.c`).

## Risks
- `extent_buffer` refcount is manual; misuse causes leaks or invalid frees.
- Bitmap operations are byte-oriented by design due LE on-disk format and potential unaligned placement.

## Study Notes
- Good entry point for understanding how userspace `btrfs-progs` emulates kernel extent-buffer workflows.
