# Folder Research: sources/base-system/btrfs-progs/tests/misc-tests/005-convert-progress-thread-crash

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/misc-tests/005-convert-progress-thread-crash/test.sh`

- Status: `OK`
- This shell test stress-checks `btrfs-convert` against an ext4-formatted test device in repeated cycles to expose a historical crash scenario related to convert progress/thread behavior. It runs conversion 20 times to...
- - `source "$TEST_TOP/common"`: imports the btrfs-progs test harness utilities and environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
