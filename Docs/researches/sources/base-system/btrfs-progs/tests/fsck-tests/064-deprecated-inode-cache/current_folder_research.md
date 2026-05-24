# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/064-deprecated-inode-cache

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/064-deprecated-inode-cache/4k_nodesize.img.xz`

- Status: `OK`
- Compressed fixture image for `btrfs-progs` fsck test case `064-deprecated-inode-cache`. It is intended to trigger a validation failure in `btrfs check` when deprecated inode-cache metadata is present.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/064-deprecated-inode-cache/4k_nodesize.img.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/064-deprecated-inode-cache/test.sh`

- Status: `OK`
- Minimal fsck regression test script that asserts `btrfs check` fails on images containing deprecated inode-cache metadata.
- - `source "$TEST_TOP/common" || exit`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
