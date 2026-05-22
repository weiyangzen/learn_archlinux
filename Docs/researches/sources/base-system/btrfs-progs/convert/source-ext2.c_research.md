# Research: sources/base-system/btrfs-progs/convert/source-ext2.c

## Purpose
Ext2/3/4 backend implementing open/scan/copy/close/check operations for btrfs-convert.

## Important Symbols / Flow
- `ext2_open_fs(...)`:
  - Opens readonly with soft-supported + 64-bit flags.
  - Rejects recovery-needed fs and unsupported RO compat features.
  - Loads inode/block bitmaps and populates convert context metadata.
- `ext2_read_used_space(...)` + `__ext2_add_one_block(...)`:
  - Converts ext block bitmap into byte-range used extents.
- Inode/data copy pipeline:
  - `ext2_copy_inodes()` scans all inodes.
  - `ext2_copy_single_inode()` maps inode metadata, inserts/updates btrfs inode item.
  - `ext2_create_file_extents()` iterates either legacy block maps or extents API (`EXT4_EXTENTS_FL`), supports inline-data optimization.
  - `ext2_create_dir_entries()` via `ext2fs_dir_iterate2` and `convert_insert_dirent`.
  - `ext2_create_symlink()` handles fast symlink vs data-block symlink.
- Xattr/ACL conversion:
  - `ext2_copy_extended_attrs()`, `ext2_copy_single_xattr()`, `ext2_acl_to_xattr()`.
  - Prefix mapping includes `user.`, `trusted.`, `security.`, and POSIX ACL keys.
- Flags/state:
  - `ext2_convert_inode_flags()` maps selected EXT2 inode flags to btrfs inode flags.
  - `ext2_check_state()` validates clean/error bits.

## Dependencies
- e2fsprogs APIs (`ext2fs_*`, extent iterator, inode scan).
- Shared block mapping utilities from `source-fs.c` and extent insertion from `common.c`.

## Integration Role
Primary converter for ext2/ext3/ext4 sources; registered as `ext2_convert_ops` and selected by `convert_open_fs` probe order.

## Risks
- Strict feature gating can reject some valid but uncommon ext layouts.
- Extended-time decoding depends on build-time availability of ext4 epoch macros.
- Xattr conversion skips oversized attrs; preserves safety over full fidelity.

## Study Notes
- Transaction commit throttling (`blocks_used` threshold) is an explicit workaround for delayed-ref/block lookup pressure during large inode copies.
