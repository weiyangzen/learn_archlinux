# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/026-bad-dir-item-name

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/026-bad-dir-item-name/default_case.img.xz`

- Status: `OK`
- `default_case.img.xz` is the crafted fsck test image payload for case `026-bad-dir-item-name`. It is used to verify that `btrfs check` detects and repairs directory-item name hash corruption.
- - Source path: `sources/base-system/btrfs-progs/tests/fsck-tests/026-bad-dir-item-name/default_case.img.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/026-bad-dir-item-name/description.txt`

- Status: `OK`
- This file explains the corruption scenario encoded in `default_case.img.xz` for fsck test case `026-bad-dir-item-name`.
- - Documents fs tree dump snippet with key records:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
