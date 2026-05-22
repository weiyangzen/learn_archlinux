# Research: sources/base-system/btrfs-progs/kernel-shared/ctree.h

## Purpose
Primary shared Btrfs metadata header defining filesystem/tree structures, key type constants, feature masks, and core API declarations.

## Important Symbols / Config
- Global constants/features:
  - `BTRFS_MAGIC_TEMPORARY`, blocksize/super offsets.
  - `BTRFS_FEATURE_COMPAT_RO_SUPP`, `BTRFS_FEATURE_INCOMPAT_SUPP`.
- Core structs:
  - `btrfs_path`, `btrfs_space_info`, `btrfs_block_group`, `btrfs_fs_info`, `btrfs_root`.
- Key-type namespace:
  - Extensive `BTRFS_*_KEY` definitions (inode, dir, extent, root refs, free-space, remap, qgroup, etc.).
- Inline helpers:
  - leaf/node sizing, qgroup id helpers, fs feature checks, name/extref hashing.
  - inode/root timespec pointer helpers and device stats accessors.
- API declarations spanning multiple modules:
  - extent tree management
  - ctree search/mutation
  - root/dir/inode/file item operations
  - delayed refs entry point.

## Dependencies
- Includes accessors, extent I/O/tree-locking headers, UAPI tree definitions, crc32c helper.
- Acts as dependency hub for most kernel-shared Btrfs code.

## Integration Role
Defines shared ABI and data model for nearly all metadata code paths; `ctree.c`, `backref.c`, delayed refs, and others compile against this contract.

## Risks
- Any struct/constant mismatch with on-disk format or upstream kernel semantics has broad blast radius.
- Feature-mask assumptions (`*_SUPP`) directly influence compatibility behavior.

## Study Notes
- Use as reference map of tree object/key taxonomy before diving into implementation.
- Track fields in `btrfs_fs_info` and `btrfs_root` to understand module coupling/state ownership.
