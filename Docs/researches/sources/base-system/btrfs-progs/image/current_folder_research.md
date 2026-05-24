# Folder Research: sources/base-system/btrfs-progs/image

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 9
- Recursive files: 9
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/image/Makefile`

- Status: `OK`
- Thin subdirectory make wrapper for the `btrfs-image` component. It delegates build work to the parent btrfs-progs make system.
- - `include ../Makefile.inc`: imports common build flags/rules from the parent directory.

### `sources/base-system/btrfs-progs/image/common.c`

- Status: `OK`
- Shared low-level helpers for metadump version detection, block checksum updates, backup super writes, and multi-device superblock patching during restore.
- - `dump_versions[]`: supported image formats.

### `sources/base-system/btrfs-progs/image/common.h`

- Status: `OK`
- Public declaration header for cross-file image utilities used by create/restore/CLI flows.
- - Forward declaration: `struct btrfs_fs_info`.

### `sources/base-system/btrfs-progs/image/image-create.c`

- Status: `OK`
- Implements metadump creation: traverses filesystem metadata (and optional data extents), sanitizes sensitive leaf contents, optionally compresses items asynchronously, then writes clustered dump format.
- - Worker pipeline:

### `sources/base-system/btrfs-progs/image/image-restore.c`

- Status: `OK`
- Implements metadump restore: parses dump clusters, optionally decompresses items, reconstructs logical-to-physical mapping from chunk metadata, writes restored blocks, and performs post-restore chunk/device fixups for...
- - Restore lifecycle:

### `sources/base-system/btrfs-progs/image/main.c`

- Status: `OK`
- CLI entrypoint for `btrfs-image`; parses options, validates mode constraints, configures threading/compression/sanitization, and dispatches to create or restore workflows.
- - `image_usage[]`: command help text and option semantics.

### `sources/base-system/btrfs-progs/image/metadump.h`

- Status: `OK`
- Central format/runtime header for `btrfs-image` metadump create/restore implementation. Defines on-disk cluster layout, runtime worker structs, chunk mapping structs, supported dump-version metadata, and public create...
- - Format constants:

### `sources/base-system/btrfs-progs/image/sanitize.c`

- Status: `OK`
- Implements metadata sanitization for dumped names/xattrs. Supports two modes: fast random obfuscation and slower CRC32C-collision-preserving name substitution for direntry hash compatibility.
- - Collision engine:

### `sources/base-system/btrfs-progs/image/sanitize.h`

- Status: `OK`
- Header for name/xattr sanitization types and API used by metadump creation.
- - `struct name`: RB tree node for original value (`val`) and substituted value (`sub`) cache entries.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
