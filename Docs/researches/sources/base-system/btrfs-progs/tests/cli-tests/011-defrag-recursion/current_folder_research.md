# Folder Research: sources/base-system/btrfs-progs/tests/cli-tests/011-defrag-recursion

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/cli-tests/011-defrag-recursion/test.sh`

- Status: `OK`
- This CLI test validates recursion boundaries for `btrfs filesystem defrag -r`. It checks that recursive defragmentation does **not** cross into subvolumes or snapshots when started from the mounted filesystem root.
- - `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
