# Research: sources/base-system/btrfs-progs/convert/source-reiserfs.c

## Purpose
Reiserfs backend implementing metadata/data/xattr copy into btrfs, including inline-tail conversion and rollback-safe image compatibility.

## Important Symbols / Flow
- `reiserfs_open_fs()` / `reiserfs_close_fs()`:
  - Opens fs and bitmap, populates context stats/uuid/label.
  - Initializes `reiserfs_convert_info` state and optional inode-attrs copy support.
- Hardlink handling:
  - `lookup_cached_objectid()` / `insert_cached_objectid()` maintain sorted cache to avoid duplicate insertion for multiply linked regular files.
- Data extent handling:
  - `reiserfs_record_indirect_extent()` feeds block iterator.
  - `reiserfs_record_direct_extent()` concatenates multiple reiserfs tails.
  - `reiserfs_convert_tail()` chooses inline extent or direct extent write.
  - `reiserfs_record_file_extents()` finalizes outstanding ranges and trailing holes.
- Metadata/dir traversal:
  - `reiserfs_copy_meta()` recursively resolves stat-data items, inserts inode, and handles files/dirs/symlinks.
  - `reiserfs_copy_dirent()` inserts directory entries and triggers child metadata copy.
- Xattr/ACL:
  - `reiserfs_copy_xattrs()` walks private xattr trees.
  - `reiserfs_acl_to_xattr()` converts ACL formats.
- Used-space scan:
  - `reiserfs_read_used_space()` derives used ranges from full bitmap via bit-scans.

## Dependencies
- libreiserfs APIs for tree/key/path iteration and bitmap access.
- Shared conversion primitives (`convert_insert_dirent`, `record_file_blocks`, `btrfs_convert_file_extent`).

## Integration Role
Alternative backend selected at runtime when source probe matches reiserfs; exported as `reiserfs_convert_ops`.

## Risks
- Per-direntry transaction pattern can be expensive on huge trees.
- Hardlink cache uses repeated `qsort` on append; functional but potentially O(n log n) hot path.
- Corrupted xattrs are skipped for safety, reducing fidelity.

## Study Notes
- Tail handling is backend-specific complexity: reiserfs may split one file into indirect blocks plus multiple inline tails, unlike btrfs expectations.
