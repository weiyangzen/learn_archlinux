# Folder Research: sources/base-system/btrfs-progs/tests/misc-tests/047-raid5-convert

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/misc-tests/047-raid5-convert/test.sh`

- Status: `OK`
- This test validates warning behavior during Btrfs metadata profile conversion with `btrfs balance start`. It specifically checks that converting metadata to `raid5` emits a warning, while conversions to other profiles...
- - `source "$TEST_TOP/common"`: pulls in the shared btrfs-progs test harness and helper functions.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
