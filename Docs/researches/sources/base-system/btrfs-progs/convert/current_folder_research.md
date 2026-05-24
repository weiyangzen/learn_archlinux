# Folder Research: sources/base-system/btrfs-progs/convert

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 10
- Recursive files: 10
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/convert/Makefile`

- Status: `OK`
- Thin subdirectory make wrapper for the `convert/` component. It delegates actual build logic to parent makefiles and provides local cleanup of object artifacts.
- - `include ../Makefile.inc`: imports shared build variables/rules.

### `sources/base-system/btrfs-progs/convert/common.c`

- Status: `OK`
- Builds temporary btrfs on top of source filesystem free areas and provides low-level file-extent insertion logic used during conversion.
- - Temporary fs construction pipeline:

### `sources/base-system/btrfs-progs/convert/common.h`

- Status: `OK`
- Shared convert-layer API contract for creating initial btrfs structures and file extents during conversion.
- - `struct btrfs_convert_context`: central runtime state (source fs stats, UUID/label, chosen converter ops, and cache trees for used/data/free spaces).

### `sources/base-system/btrfs-progs/convert/main.c`

- Status: `OK`
- Top-level `btrfs-convert` command implementation: CLI handling, source-fs probing, used-space planning, conversion execution, rollback, and finalization.
- - Backend registry/probing:

### `sources/base-system/btrfs-progs/convert/source-ext2.c`

- Status: `OK`
- Ext2/3/4 backend implementing open/scan/copy/close/check operations for btrfs-convert.
- - `ext2_open_fs(...)`:

### `sources/base-system/btrfs-progs/convert/source-ext2.h`

- Status: `OK`
- Header for ext2/3/4 conversion backend; provides compatibility shims, ext2-specific constants, and callback context structs.
- - Guarded by `#if BTRFSCONVERT_EXT2`.

### `sources/base-system/btrfs-progs/convert/source-fs.c`

- Status: `OK`
- Implements generic helpers shared by all converters: reserved-range logic, context lifecycle, block-iteration barriering, directory insertion helper, and extent remapping lookup in convert image root.
- - `btrfs_reserved_ranges`: `[0,1M)`, and two backup superblock windows.

### `sources/base-system/btrfs-progs/convert/source-fs.h`

- Status: `OK`
- Filesystem-agnostic conversion interface and shared helpers used by source backends.
- - `CONV_IMAGE_SUBVOL_OBJECTID`: objectid reserved for saved source-image subvolume.

### `sources/base-system/btrfs-progs/convert/source-reiserfs.c`

- Status: `OK`
- Reiserfs backend implementing metadata/data/xattr copy into btrfs, including inline-tail conversion and rollback-safe image compatibility.
- - `reiserfs_open_fs()` / `reiserfs_close_fs()`:

### `sources/base-system/btrfs-progs/convert/source-reiserfs.h`

- Status: `OK`
- Header for reiserfs conversion backend with per-backend state structures and constants.
- - Guarded by `#if BTRFSCONVERT_REISERFS`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
