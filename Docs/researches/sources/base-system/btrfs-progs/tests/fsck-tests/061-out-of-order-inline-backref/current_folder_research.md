# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/061-out-of-order-inline-backref

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/061-out-of-order-inline-backref/btrfs_image.img.xz`

- Status: `OK`
- This is the compressed test fixture consumed by the fsck regression script in the same directory. It represents a crafted Btrfs metadata image intended to trigger detection of out-of-order inline backref items.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/061-out-of-order-inline-backref/btrfs_image.img.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/061-out-of-order-inline-backref/test.sh`

- Status: `OK`
- This test script validates that `btrfs check` detects a specific metadata corruption pattern: out-of-order inline backref items. It codifies a regression scenario reportedly produced by `ntfs2btrfs` where earlier `btr...
- - `source "$TEST_TOP/common"`: imports the btrfs-progs test harness helpers and environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
