# Research: sources/base-system/btrfs-progs/libbtrfsutil/subvolume.c

## Purpose
Primary implementation unit for subvolume operations: validation, metadata queries, path resolution, read-only/default flags, create/snapshot/delete, iterator traversal (privileged/unprivileged), and deleted-subvolume listing.

## Important symbols/config
- Core helper patterns:
  - `is_root()` toggles privileged strategy paths.
  - `openat_parent_and_name()` canonicalizes `path -> (parent fd, basename)`.
  - `SAVE_ERRNO_AND_CLOSE` used consistently for cleanup.
- Subvolume identification:
  - validity checks via `statfs/fstatfs` + inode/type checks.
  - ID via `BTRFS_IOC_INO_LOOKUP`.
- Path resolution by ID:
  - Iterative `BTRFS_IOC_TREE_SEARCH` on root backrefs + `BTRFS_IOC_INO_LOOKUP` to reconstruct relative path.
- Info retrieval:
  - Privileged path parses `BTRFS_ROOT_ITEM_KEY`/`BTRFS_ROOT_BACKREF_KEY` from tree search.
  - Unprivileged fast path uses `BTRFS_IOC_GET_SUBVOL_INFO` (id==0 case).
- Read-only/default operations:
  - RO flag: `BTRFS_IOC_SUBVOL_GETFLAGS`/`SETFLAGS`.
  - Default subvol get/set via tree search on `default` dir item and `BTRFS_IOC_DEFAULT_SUBVOL`.
- Create/snapshot/delete:
  - Create uses `BTRFS_IOC_SUBVOL_CREATE_V2`.
  - Snapshot uses `BTRFS_IOC_SNAP_CREATE_V2`, supports RO and recursive (userspace recursion).
  - Delete uses `BTRFS_IOC_SNAP_DESTROY` or by-id V2 ioctl; recursive delete is userspace post-order traversal.
- Iterator internals:
  - `struct btrfs_util_subvolume_iterator` with dynamic search stack and path buffer.
  - Two traversal engines:
    - Privileged: `BTRFS_IOC_TREE_SEARCH` + root refs.
    - Unprivileged: `BTRFS_IOC_GET_SUBVOL_ROOTREF` + `BTRFS_IOC_INO_LOOKUP_USER`.
  - Supports pre-order and post-order.
  - Checks mounted-over paths/filesystem mismatch using `BTRFS_IOC_FS_INFO` and ID verification.
- Deleted-subvolume listing:
  - Searches orphan items and filters to true subvolumes by probing matching root item info.

## Dependencies
- Heavy dependency on UAPI structures/constants from `btrfs.h` and key semantics from `btrfs_tree.h`.
- Uses alignment-safe accessors from `btrfsutil_internal.h`.
- Uses portability helper `reallocarray` from `stubs.h`.

## Integration role
- Implements most exported symbols listed in `btrfsutil.h` and versioned in `libbtrfsutil.sym`.
- Central behavior layer used by both C consumers and Python bindings.

## Risks
- Recursive snapshot/delete are explicitly non-atomic userspace orchestration; interruptions can leave partial state.
- Traversal and path reconstruction depend on kernel ioctl support and permissions; fallback behavior differs by privilege/kernel version.
- Concurrent filesystem mutations can race iterator/search results; code skips some ENOENT/EACCES cases intentionally.
- Dynamic allocation growth for paths/stacks must remain robust for deep trees.

## Study notes
- This file encodes key compatibility logic for privileged vs unprivileged operation; changes require careful cross-kernel testing.
- Path/fd dual API pattern is repeated throughout and should be preserved for consistency.
