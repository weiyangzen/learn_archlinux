# Folder Research: sources/base-system/btrfs-progs/libbtrfs

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 12
- Recursive files: 12
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/libbtrfs/crc32c.c`

- Status: `OK`
- Implements CRC32C calculation used by libbtrfs, with a portable table-based path and an x86_64 SSE4.2 hardware-accelerated path selected at runtime.
- - `__crc32c_le(...)`: baseline software CRC32C (little-endian polynomial table).

### `sources/base-system/btrfs-progs/libbtrfs/crc32c.h`

- Status: `OK`
- Public CRC32C header for libbtrfs users, exposing checksum APIs and a convenience macro.
- - `uint32_t crc32c_le(uint32_t seed, unsigned char const *data, uint32_t length);`

### `sources/base-system/btrfs-progs/libbtrfs/ctree.h`

- Status: `OK`
- Primary libbtrfs core header describing on-disk and in-memory Btrfs structures, key/object/type constants, feature flags, and a large accessor macro/function layer for endian-safe field manipulation.
- - Filesystem identity/layout constants:

### `sources/base-system/btrfs-progs/libbtrfs/ioctl.h`

- Status: `OK`
- Defines Btrfs ioctl UAPI types, constants, command numbers, and capability/compat helper declarations used by userspace tools and libbtrfs.
- - Base ioctl constants:

### `sources/base-system/btrfs-progs/libbtrfs/kerncompat.h`

- Status: `OK`
- Kernel-userspace compatibility shim for libbtrfs: harmonizes types, endian helpers, unaligned access helpers, error-pointer helpers, and minimal kernel-like macros in userspace builds.
- - Type and checker compatibility:

### `sources/base-system/btrfs-progs/libbtrfs/libbtrfs.sym`

- Status: `OK`
- GNU ld version-script file defining the exported ABI surface for `LIBBTRFS_0.1`.
- - Exported (`global`) symbols:

### `sources/base-system/btrfs-progs/libbtrfs/send-stream.c`

- Status: `OK`
- Implements send-stream reader/parser that consumes kernel `btrfs send` protocol records, validates framing/CRC/TLV attributes, and dispatches decoded operations to user-provided callbacks.
- - Context:

### `sources/base-system/btrfs-progs/libbtrfs/send-stream.h`

- Status: `OK`
- Public API header for parsing/processing Btrfs send streams via callback-driven operations.
- - `struct btrfs_send_ops`: callback vtable covering subvol/snapshot create, inode operations, writes/clones, xattrs, ownership/times, and extent updates.

### `sources/base-system/btrfs-progs/libbtrfs/send-utils.c`

- Status: `OK`
- Implements helper utilities for send/receive workflows: subvolume ID-to-path resolution, root/subvolume metadata lookup, and UUID-based subvolume search using either UUID tree or compatibility fallback indexes.
- - Path/root resolution:

### `sources/base-system/btrfs-progs/libbtrfs/send-utils.h`

- Status: `OK`
- Declares send-related subvolume lookup utility types and APIs (UUID/root/path based discovery and subvol ID path resolution).
- - `BTRFS_COMPAT_SEND_NO_UUID_TREE 1`: enables compatibility code paths for older kernels lacking UUID tree support.

### `sources/base-system/btrfs-progs/libbtrfs/send.h`

- Status: `OK`
- Defines Btrfs send-stream wire protocol primitives: stream header, command header, TLV header, command IDs, and attribute IDs.
- - Stream constants:

### `sources/base-system/btrfs-progs/libbtrfs/version.h.in`

- Status: `OK`
- Template header for build-time generation of libbtrfs version macros.
- - `BTRFS_LIB_MAJOR`, `BTRFS_LIB_MINOR`, `BTRFS_LIB_PATCHLEVEL`: substituted from build system variables.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
