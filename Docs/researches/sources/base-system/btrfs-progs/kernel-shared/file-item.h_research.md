# Research: `sources/base-system/btrfs-progs/kernel-shared/file-item.h`

## Purpose
Declares file-extent and checksum helper interfaces and inline sizing utilities for inline extent payloads.

## Important Symbols / Config
- `BTRFS_FILE_EXTENT_INLINE_DATA_START` and inline-size helpers:
  - `BTRFS_MAX_INLINE_DATA_SIZE()`
  - `btrfs_file_extent_inline_item_len()`
  - `btrfs_file_extent_calc_inline_size()`
- Inline insertion and csum APIs: `btrfs_insert_file_extent()`, `btrfs_insert_file_block_csum()`, `btrfs_lookup_csum()`, `btrfs_del_csums()`.
- Max inline constraints:
  - `btrfs_symlink_max_size()` (bounded by `PATH_MAX-1`)
  - `btrfs_data_inline_max_size()` (bounded by `sectorsize-1`)
- Notes one userspace-only API addition: `btrfs_insert_file_extent()` marked modified vs kernel.

## Dependencies
- Pulls `ctree`, accessors, compression enum, and UAPI tree structures.

## Integration Role
- Public contract for file metadata/csum operations used by higher-level inode/file mutation paths.

## Risks
- Callers must respect inline-size limits and alignment expectations from implementation.
- Header mixes kernel-like and userspace-specific interfaces; portability assumptions should be checked.

## Study Notes
- Inline sizing helpers are central to preventing malformed inline extent items.
