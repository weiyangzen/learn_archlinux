# Research: sources/base-system/btrfs-progs/kernel-shared/uapi/btrfs_tree.h

## Purpose
`btrfs_tree.h` defines Btrfs on-disk tree format primitives and key namespaces used by metadata leaves/nodes, superblock, extents, inodes, qgroups, chunks, and related items. It is the structural map consumed by low-level tools and by `TREE_SEARCH` result decoding.

## Important Symbols and Config
- Objectid namespace for major trees: `BTRFS_ROOT_TREE_OBJECTID`, `..._EXTENT_TREE_OBJECTID`, `..._CHUNK_TREE_OBJECTID`, `..._UUID_TREE_OBJECTID`, `..._BLOCK_GROUP_TREE_OBJECTID`, `..._RAID_STRIPE_TREE_OBJECTID`, `..._REMAP_TREE_OBJECTID`.
- Key type namespace for item decoding:
  - inode/xattr/dir/extents (`BTRFS_INODE_ITEM_KEY`, `BTRFS_DIR_ITEM_KEY`, `BTRFS_EXTENT_DATA_KEY`)
  - roots/backrefs (`BTRFS_ROOT_ITEM_KEY`, `BTRFS_ROOT_REF_KEY`)
  - block-group/free-space/qgroup/device/uuid item keys
  - verity and remap related keys.
- Core key and tree block structs:
  - `btrfs_disk_key`, `btrfs_key`
  - `btrfs_header`, `btrfs_leaf`, `btrfs_node`, `btrfs_item`, `btrfs_key_ptr`.
- Superblock and recovery metadata:
  - `btrfs_super_block`, `BTRFS_SYSTEM_CHUNK_ARRAY_SIZE`, `BTRFS_NUM_BACKUP_ROOTS`, `btrfs_root_backup`.
- Allocation and mapping structures:
  - `btrfs_dev_item`, `btrfs_chunk`, `btrfs_stripe`, `btrfs_dev_extent`
  - `btrfs_block_group_item`/`_v2`, block-group/profile masks.
- Extent reference/accounting:
  - `btrfs_extent_item`, inline refs, owner refs, shared/data refs.
- Inode/root metadata:
  - `btrfs_inode_item`, `btrfs_root_item`, `btrfs_root_ref`, legacy size helper.
- Balance persisted config:
  - `btrfs_disk_balance_args`, `btrfs_balance_item`.
- Quota and verity metadata:
  - `btrfs_qgroup_status_item`, `btrfs_qgroup_info_item`, `btrfs_qgroup_limit_item`
  - `btrfs_verity_descriptor_item`.

## Dependencies
- Includes `"kernel-shared/uapi/btrfs.h"` for shared constants/UAPI sizes and `<linux/types.h>`.
- Uses endian-qualified types (`__le64`, `__le32`) and packed layout annotations to represent disk byte order exactly.
- `offsetof()` use for legacy root item size detection (`btrfs_legacy_root_item_size`).

## Integration Role
- Serves as the canonical schema for reading/writing Btrfs metadata blocks and interpreting key/value payloads.
- Userspace tools (fsck/checker/inspector/restore) depend on this for safe decoding of raw trees and superblock data.
- Complements `btrfs.h`: `btrfs.h` defines ioctl transport; `btrfs_tree.h` defines payload semantics and item layouts returned by tree search.

## Risks and Gotchas
- Disk format strictness: any structure packing or endian mistake corrupts interpretation.
- Key type reuse policy matters; some key values are obsolete and explicitly reserved or documented as reusable only under controlled evolution.
- Flags mix domains (super flags, extent flags, inode flags, profile flags); using wrong mask family causes misclassification.
- Backref/revision bits (`BTRFS_BACKREF_REV_*`) and newer items (e.g., simple quota/remap/verity) require version-aware parsing.

## Study Notes
- Learn in layers: objectid space -> key types -> common block header -> per-item structs.
- Focus on invariants: packed structs, little-endian fields, and strict flag/key numeric contracts.
- When decoding `TREE_SEARCH` output, map `(objectid,type,offset)` to these key namespaces before parsing item bytes.
- Superblock and root backup definitions are high-value for recovery-oriented workflows.
