# Folder Research: sources/base-system/btrfs-progs/tests/cli-tests/010-subvol-show-qgroup

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/cli-tests/010-subvol-show-qgroup/test.sh`

- Status: `OK`
- This CLI test validates `btrfs subvolume show` behavior around qgroup visibility and limits. It checks output paths for three states: quotas disabled, quotas enabled with an exclusive limit applied, and subvolumes wit...
- - `source "$TEST_TOP/common"`: pulls in the btrfs-progs test harness functions and environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
