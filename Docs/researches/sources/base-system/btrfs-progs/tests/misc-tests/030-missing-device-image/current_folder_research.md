# Folder Research: sources/base-system/btrfs-progs/tests/misc-tests/030-missing-device-image

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/misc-tests/030-missing-device-image/test.sh`

- Status: `OK`
- This test verifies that `btrfs-image` can still dump an image from a two-device RAID1 filesystem after one member is made unavailable (simulated by wiping filesystem signatures).
- - `source "$TEST_TOP/common"`: imports the shared btrfs test harness.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
