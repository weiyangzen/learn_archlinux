# Research: `sources/base-system/btrfs-progs/kernel-shared/file-item.c`

## Purpose
Implements file-extent item insertion helpers (regular/hole/inline) and checksum-tree mutation logic (lookup/insert/update/delete of csum items).

## Important Symbols / Config
- Hole extent insertion: `btrfs_insert_hole_extent()` with NO_HOLES handling.
- Core extent item insert: `btrfs_insert_file_extent()`.
- Inline extent insertion: `btrfs_insert_inline_extent()` with size validation vs inline/symlink limits.
- Csum lookup and mutation: `btrfs_lookup_csum()`, `btrfs_insert_file_block_csum()`, `btrfs_csum_file_block()`.
- Csum range deletion path: `truncate_one_csum()`, `btrfs_del_csums()`.
- Macro `MAX_CSUM_ITEMS()` bounds per-item csum packing.

## Dependencies
- Uses `ctree` search/insert/delete APIs, `extent_io` read/write buffer helpers, transaction context, and checksum helpers (`btrfs_csum_data`).

## Integration Role
- Critical bridge between file extent metadata and checksum tree maintenance during allocation, write, and free operations.

## Risks
- Csum item split/extend/truncate logic is delicate; incorrect offsets can corrupt csum coverage.
- NO_HOLES mode behavior intentionally skips physical hole item insertion; callers must align expectations.
- Multiple BUG/WARN assumptions on tree shape and return codes.

## Study Notes
- Read `btrfs_insert_file_block_csum()` carefully for item growth strategy and neighbor-aware preallocation.
- `btrfs_del_csums()` contains complex overlap cases (full delete, front/back truncate, middle split).
