# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/060-degraded-check

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/060-degraded-check/test.sh`

- Status: `OK`
- This shell test validates that `btrfs check` can run successfully against a degraded RAID5 filesystem after one member device is wiped. It executes three permutations so each of the three devices is removed once.
- - `source "$TEST_TOP/common"`: imports the btrfs test harness helpers and shared environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
