# Folder Research: sources/base-system/btrfs-progs/kernel-shared/uapi

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/kernel-shared/uapi/btrfs.h`

- Status: `OK`
- `btrfs.h` is the userspace UAPI contract for Btrfs ioctls. It defines stable ioctl numbers (`BTRFS_IOC_*`), argument structs, flag bitmasks, and size invariants (`_static_assert`) used by tools such as `btrfs-progs` a...
- - Core constants: `BTRFS_IOCTL_MAGIC`, name/path size caps (`BTRFS_VOL_NAME_MAX`, `BTRFS_PATH_NAME_MAX`, `BTRFS_SUBVOL_NAME_MAX`), UUID/FSID sizes.

### `sources/base-system/btrfs-progs/kernel-shared/uapi/btrfs_tree.h`

- Status: `OK`
- `btrfs_tree.h` defines Btrfs on-disk tree format primitives and key namespaces used by metadata leaves/nodes, superblock, extents, inodes, qgroups, chunks, and related items. It is the structural map consumed by low-l...
- - Objectid namespace for major trees: `BTRFS_ROOT_TREE_OBJECTID`, `..._EXTENT_TREE_OBJECTID`, `..._CHUNK_TREE_OBJECTID`, `..._UUID_TREE_OBJECTID`, `..._BLOCK_GROUP_TREE_OBJECTID`, `..._RAID_STRIPE_TREE_OBJECTID`, `......


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
