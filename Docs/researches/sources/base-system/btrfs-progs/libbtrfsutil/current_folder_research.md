# Folder Research: sources/base-system/btrfs-progs/libbtrfsutil

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 14
- Recursive files: 31
- Direct child folders: 1

## Direct Child Folders

- `sources/base-system/btrfs-progs/libbtrfsutil/python`

## Direct File Signals

### `sources/base-system/btrfs-progs/libbtrfsutil/COPYING`

- Status: `OK`
- Canonical LGPL-2.1 license text used by `libbtrfsutil` distribution.
- - Declares GNU Lesser General Public License version 2.1 (February 1999).

### `sources/base-system/btrfs-progs/libbtrfsutil/README.md`

- Status: `OK`
- Primary human-facing API guide for C and Python `libbtrfsutil`, including operation semantics, privilege requirements, and extension workflow.
- - Error model: `enum btrfs_util_error` + `errno`, with `btrfs_util_strerror()`.

### `sources/base-system/btrfs-progs/libbtrfsutil/btrfs.h`

- Status: `OK`
- Vendored Btrfs UAPI header providing ioctl numbers, ioctl argument structs, feature flags, and protocol constants consumed by `libbtrfsutil`.
- - Core ioctl magic and size constants (`BTRFS_IOCTL_MAGIC`, path/name limits).

### `sources/base-system/btrfs-progs/libbtrfsutil/btrfs_tree.h`

- Status: `OK`
- Defines on-disk/tree item constants and packed structures for B-tree objects retrieved via tree-search ioctls.
- - Object IDs and key types (`BTRFS_ROOT_TREE_OBJECTID`, `BTRFS_FS_TREE_OBJECTID`, `BTRFS_ROOT_REF_KEY`, `BTRFS_ROOT_BACKREF_KEY`, `BTRFS_ORPHAN_ITEM_KEY`, etc.).

### `sources/base-system/btrfs-progs/libbtrfsutil/btrfsutil.h`

- Status: `OK`
- Public C API contract for `libbtrfsutil`: exported functions, error enums, feature flags, iterator/Qgroup opaque types, and ABI version macros.
- - Version macros: `BTRFS_UTIL_VERSION_MAJOR 1`, `MINOR 4`, `PATCH 0`.

### `sources/base-system/btrfs-progs/libbtrfsutil/btrfsutil_internal.h`

- Status: `OK`
- Internal helper header shared across library implementation files: visibility/alias attributes, endian/unaligned access helpers, and errno-preserving close macro.
- - `PUBLIC` visibility attribute and `LIBBTRFSUTIL_ALIAS` alias attribute.

### `sources/base-system/btrfs-progs/libbtrfsutil/errors.c`

- Status: `OK`
- Maps `enum btrfs_util_error` values to human-readable strings via `btrfs_util_strerror()`.
- - Static indexed message table keyed by enum constants.

### `sources/base-system/btrfs-progs/libbtrfsutil/filesystem.c`

- Status: `OK`
- Implements filesystem-wide sync APIs (`sync`, `start_sync`, `wait_sync`) and fd/path variants.
- - Path wrappers open read-only fd then delegate to fd variant.

### `sources/base-system/btrfs-progs/libbtrfsutil/libbtrfsutil.pc.in`

- Status: `OK`
- `pkg-config` template for distributing compile/link metadata of `libbtrfsutil`.
- - Variables: `@prefix@`, `@exec_prefix@`, `@libdir@`, `@includedir@` substituted at build/install time.

### `sources/base-system/btrfs-progs/libbtrfsutil/libbtrfsutil.sym`

- Status: `OK`
- GNU ld version script defining exported symbols and symbol-version history for ABI compatibility.
- - Version blocks: `LIBBTRFSUTIL_1.1`, `1.2`, `1.3`, `1.4`.

### `sources/base-system/btrfs-progs/libbtrfsutil/qgroup.c`

- Status: `OK`
- Implements qgroup inheritance helper object lifecycle and mutation APIs for create/snapshot calls.
- - `btrfs_util_create_qgroup_inherit()` allocates zeroed `struct btrfs_qgroup_inherit` (opaque casted as util type).

### `sources/base-system/btrfs-progs/libbtrfsutil/stubs.c`

- Status: `OK`
- Compatibility shim providing `reallocarray()` when unavailable on target libc/platform.
- - Compiled only when `HAVE_REALLOCARRAY != 1`.

### `sources/base-system/btrfs-progs/libbtrfsutil/stubs.h`

- Status: `OK`
- Declares compatibility stub prototypes used by `libbtrfsutil` implementation.
- - Declares `void *reallocarray(void *ptr, size_t nmemb, size_t size);`.

### `sources/base-system/btrfs-progs/libbtrfsutil/subvolume.c`

- Status: `OK`
- Primary implementation unit for subvolume operations: validation, metadata queries, path resolution, read-only/default flags, create/snapshot/delete, iterator traversal (privileged/unprivileged), and deleted-subvolume...
- - Core helper patterns:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
