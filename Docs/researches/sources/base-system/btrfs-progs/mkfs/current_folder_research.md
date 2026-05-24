# Folder Research: sources/base-system/btrfs-progs/mkfs

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/mkfs/Makefile`

- Status: `OK`
- Tiny subdir make wrapper for mkfs components. It delegates build work to the parent btrfs-progs build system and provides local object cleanup.
- - `include ../Makefile.inc`: imports shared build variables/rules.

### `sources/base-system/btrfs-progs/mkfs/common.c`

- Status: `OK`
- Implements low-level mkfs bootstrap: creates the temporary-signature superblock, initial tree roots/items, first system chunk mapping, optional free-space/block-group trees, and device suitability checks.
- - Root object mapping table: `reference_root_table[]` maps mkfs block enums to btrfs root object IDs.

### `sources/base-system/btrfs-progs/mkfs/common.h`

- Status: `OK`
- Public mkfs API/config header for mkfs internals and callers. Defines default profile policy, mkfs block layout identifiers, and mkfs entrypoints.
- - Constants:

### `sources/base-system/btrfs-progs/mkfs/main.c`

- Status: `OK`
- Primary mkfs CLI orchestration (`BOX_MAIN(mkfs)`): parses options, validates devices/options, prepares devices, invokes low-level mkfs bootstrap, creates final block groups/roots, optionally imports `--rootdir`, clean...
- - Runtime toggles: `opt_zero_end`, `opt_discard`, `opt_zoned`, `opt_oflags`.

### `sources/base-system/btrfs-progs/mkfs/rootdir.c`

- Status: `OK`
- Implements `mkfs --rootdir` filesystem population: traverses source tree, creates inodes/links/subvolumes/xattrs/file extents, applies inode flags, supports optional compression/reflink optimizations, estimates requir...
- - Global traversal state:

### `sources/base-system/btrfs-progs/mkfs/rootdir.h`

- Status: `OK`
- Public interface for `--rootdir` population and related helpers (subvolume directives, inode flag directives, sizing, shrink).
- - Compression defaults/max levels:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
