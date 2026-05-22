# Research: `sources/base-system/btrfs-progs/kernel-shared/inode-item.c`

## Purpose
Implements low-level inode item/ref/extref insertion, lookup, and deletion against btree items, including inline name matching and fallback to extended refs.

## Important Symbols / Config
- Name scan helpers:
  - `find_name_in_backref()` for `BTRFS_INODE_REF_KEY` item payload arrays
  - `btrfs_find_name_in_ext_backref()` for `BTRFS_INODE_EXTREF_KEY` collision buckets
- Inode and ref operations:
  - `btrfs_insert_inode_ref()`, `btrfs_del_inode_ref()`, `btrfs_lookup_inode_ref()`
  - `btrfs_insert_inode_extref()`, `btrfs_del_inode_extref()`, `btrfs_lookup_inode_extref()`
  - `btrfs_lookup_inode()`, `btrfs_insert_inode()`
- Feature gating: `EXTENDED_IREF` fallback path when classic inode-ref insertion/deletion cannot represent link count/name entry.

## Dependencies
- Uses ctree mutation/search APIs, accessors, and extent-buffer mem ops (`memcmp/write/memmove_extent_buffer`).

## Integration Role
- Forms the primitive backref layer consumed by higher-level link/unlink/inode management (`inode.c`).

## Risks
- Variable-length packed item updates are offset-sensitive; bad size math can corrupt ref arrays.
- Fallback between inode_ref and extref relies on precise error handling (`-EMLINK`, `-ENOENT`).
- No locking primitives in this file; assumes transaction/path discipline by callers.

## Study Notes
- Compare delete paths for regular refs vs extrefs; both perform in-item compaction when only one subentry is removed.
