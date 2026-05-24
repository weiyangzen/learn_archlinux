# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/036-bad-dev-extents

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/036-bad-dev-extents/over_dev_boundary.img.xz`

- Status: `OK`
- Compressed test fixture image used by the Btrfs `fsck-tests/036-bad-dev-extents` case. It provides a hand-crafted minimal filesystem image that should trigger `btrfs check` failure for device-extents crossing device b...
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/036-bad-dev-extents/over_dev_boundary.img.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/036-bad-dev-extents/test.sh`

- Status: `OK`
- Defines fsck regression test `036-bad-dev-extents`, verifying that `btrfs check` rejects a crafted image containing invalid device extents that cross a device boundary.
- - `source "$TEST_TOP/common" || exit`: imports shared test harness helpers and exits if unavailable.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
