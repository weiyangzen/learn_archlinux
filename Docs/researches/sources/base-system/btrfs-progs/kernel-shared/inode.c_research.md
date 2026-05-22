# Research: `sources/base-system/btrfs-progs/kernel-shared/inode.c`

## Purpose
Provides userspace inode-management operations built on raw btree edits: directory index allocation, link/unlink, orphan insertion, inode creation, mkdir, inode flag updates, and free objectid search.

## Important Symbols / Config
- Directory/index helpers: `btrfs_find_free_dir_index()`, `btrfs_check_dir_conflict()`.
- Link management: `btrfs_add_link()` with optional backref insertion and parent inode size/nlink updates.
- Unlink path: `btrfs_unlink()` coordinates backref, dir_index, and dir_item deletion; optionally adds orphan item.
- Inode creation/update: `fill_inode_item()`, `btrfs_new_inode()`, `btrfs_change_inode_flags()`.
- Directory creation helper: `btrfs_mkdir()` with conflict checks and fallback objectid allocation.
- Objectid scan allocator: `btrfs_find_free_objectid()` walks inode-key space looking for holes.
- Flag inheritance logic: `inherit_inode_flags()` propagates compression/NOCOW/NODATASUM semantics from parent on first link.

## Dependencies
- Depends on inode-item ref functions, dir item/index helpers from ctree, transaction path updates, and POSIX mode bits/time APIs.

## Integration Role
- High-level orchestration layer for filesystem-tree metadata edits in userspace tools where kernel VFS helpers are unavailable.

## Risks
- Multiple metadata updates must stay transactionally consistent (nlink, dir entries, inode size).
- Uses fallback free-objectid scan marked unsafe on corrupted trees.
- Mixed "ignore existed" behavior can hide expected conflict errors if misused.

## Study Notes
- `btrfs_add_link()` and `btrfs_unlink()` are the most behavior-rich entry points and best starting points for functional tracing.
- Parent inode size accounting differs between add/remove paths (add uses `namelen * 2`, remove subtracts `namelen` per dir item/index delete).
