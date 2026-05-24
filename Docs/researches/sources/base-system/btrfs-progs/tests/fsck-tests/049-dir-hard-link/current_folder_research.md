# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/049-dir-hard-link

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/049-dir-hard-link/default.img.xz`

- Status: `OK`
- `default.img.xz` is the compressed test fixture image used by fsck test `049-dir-hard-link`. It likely contains a deliberately corrupted Btrfs filesystem state where a directory has an invalid hard-link count scenario...
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/049-dir-hard-link/default.img.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/049-dir-hard-link/test.sh`

- Status: `OK`
- This test script validates that `btrfs check` detects a corrupted directory hard-link condition (directory with two links / overlapped dir case) and fails accordingly.
- - `source "$TEST_TOP/common" || exit`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
