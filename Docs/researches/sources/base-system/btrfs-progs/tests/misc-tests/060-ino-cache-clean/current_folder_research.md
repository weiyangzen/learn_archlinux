# Folder Research: sources/base-system/btrfs-progs/tests/misc-tests/060-ino-cache-clean

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/misc-tests/060-ino-cache-clean/ino-cache-enabled.raw.xz`

- Status: `OK`
- This file is a compressed Btrfs test image fixture used by the `060-ino-cache-clean` misc test. It provides a prebuilt filesystem state where inode cache data exists and can be removed/validated by the test script.
- - Path: `sources/base-system/btrfs-progs/tests/misc-tests/060-ino-cache-clean/ino-cache-enabled.raw.xz`

### `sources/base-system/btrfs-progs/tests/misc-tests/060-ino-cache-clean/test.sh`

- Status: `OK`
- This shell test validates that `btrfs rescue clear-ino-cache` removes inode-cache-related items from a prepared filesystem image and leaves checksum-tree state empty afterward.
- - `source "$TEST_TOP/common"`: imports shared test harness helpers and environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
