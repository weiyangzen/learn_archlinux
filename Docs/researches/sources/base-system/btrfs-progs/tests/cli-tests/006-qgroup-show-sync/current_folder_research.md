# Folder Research: sources/base-system/btrfs-progs/tests/cli-tests/006-qgroup-show-sync

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/cli-tests/006-qgroup-show-sync/test.sh`

- Status: `OK`
- This CLI test validates that `btrfs qgroup show -re` works correctly across three option forms (`''`, `'--'`, and `'--sync'`) after quota-limited writes to a subvolume. The focus is the `--sync` parsing/behavior path...
- - `source "$TEST_TOP/common"`: imports test harness helpers and environment variables.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
