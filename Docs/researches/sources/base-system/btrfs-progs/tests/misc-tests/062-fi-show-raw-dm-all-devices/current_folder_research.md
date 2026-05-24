# Folder Research: sources/base-system/btrfs-progs/tests/misc-tests/062-fi-show-raw-dm-all-devices

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/misc-tests/062-fi-show-raw-dm-all-devices/test.sh`

- Status: `OK`
- This test validates that `btrfs filesystem show` can correctly recognize and report a filesystem when the device is addressed through both the canonical `/dev/mapper/<name>` node and its raw resolved path (`readlink -...
- - `source "$TEST_TOP/common"`: imports the btrfs test harness utilities and shared environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
