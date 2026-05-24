# Folder Research: sources/base-system/btrfs-progs/tests/misc-tests/059-qgroup-show-stale-qgroup-crash

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/misc-tests/059-qgroup-show-stale-qgroup-crash/test.sh`

- Status: `OK`
- This shell test reproduces a quota-group edge case in Btrfs where stale qgroup metadata can exist after a sequence of subvolume create/delete operations. It validates that `btrfs qgroup show --sort path` completes wit...
- - `source "$TEST_TOP/common"`: Imports shared test harness helpers and environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
