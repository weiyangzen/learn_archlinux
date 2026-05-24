# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/013-extent-tree-rebuild

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/013-extent-tree-rebuild/test.sh`

- Status: `OK`
- This test validates that `btrfs check --repair --force --init-extent-tree` can rebuild a corrupted extent tree on a test filesystem. It intentionally corrupts the extent root node and verifies the repair path restores...
- - `source "$TEST_TOP/common"`: Imports the btrfs-progs test harness helpers and shared environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
