# Research: sources/base-system/btrfs-progs/convert/source-reiserfs.h

## Purpose
Header for reiserfs conversion backend with per-backend state structures and constants.

## Important Symbols / Config
- Guarded by `#if BTRFSCONVERT_REISERFS`.
- `OID_OFFSET`: maps reiserfs objectids into btrfs objectid space.
- `REISERFS_ACL_VERSION` ACL format discriminator.
- `struct reiserfs_convert_info`:
  - feature toggle `copy_attrs`, xattr root keys, progress pointer, hardlink/objectid cache.
- `struct reiserfs_blk_iterate_data`: shared block iterator + inline tail accumulator.
- `struct reiserfs_dirent_data`, `struct reiserfs_xattr_data`: callback payloads.

## Dependencies
- `libreiserfs` headers (`misc`, `io`, `reiserfs_lib`, `reiserfs_fs`).
- Shared conversion API (`source-fs.h`).

## Integration Role
Defines working state for traversal-heavy reiserfs copy pipeline in `source-reiserfs.c`, including xattr and hardlink handling.

## Risks
- Objectid cache correctness is essential for hardlink dedup semantics; stale or unsorted handling would duplicate inode insertion.

## Study Notes
- Inline tail handling scaffolding reflects a major format difference vs btrfs inline extents.
