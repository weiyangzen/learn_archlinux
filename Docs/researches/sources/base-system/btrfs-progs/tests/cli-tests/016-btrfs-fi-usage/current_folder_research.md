# Folder Research: sources/base-system/btrfs-progs/tests/cli-tests/016-btrfs-fi-usage

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/cli-tests/016-btrfs-fi-usage/test.sh`

- Status: `OK`
- This shell test validates that `btrfs filesystem usage -b` reports expected per-profile data ratio and per-device allocated usage for multiple data profiles (`dup`, `single`, `raid1`, `raid1c3`, `raid1c4`, `raid0`, `r...
- - `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
