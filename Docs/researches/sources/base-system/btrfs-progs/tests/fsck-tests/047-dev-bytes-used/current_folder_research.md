# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/047-dev-bytes-used

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/047-dev-bytes-used/.lowmem_repairable`

- Status: `OK`
- This file is an intentional zero-byte marker (beacon) used by the btrfs-progs test harness to allow low-memory repair mode for this specific fsck test case.
- - Marker filename: `.lowmem_repairable`

### `sources/base-system/btrfs-progs/tests/fsck-tests/047-dev-bytes-used/default_case.img.xz`

- Status: `OK`
- This is a compressed crafted filesystem image used as test input for fsck test case `047-dev-bytes-used`. It provides a reproducible corruption/layout state for checker validation and repair behavior.
- - Filename: `default_case.img.xz`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
