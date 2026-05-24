# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/058-bad-free-space-tree-entry

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/058-bad-free-space-tree-entry/corrupt-free-space-tree.img.xz`

- Status: `OK`
- Prebuilt corrupted Btrfs metadata image fixture used by `btrfs-progs` fsck test case `058-bad-free-space-tree-entry`. It is intended to make `btrfs check` detect and repair a bad free-space-tree entry through the gene...
- - Source path: `sources/base-system/btrfs-progs/tests/fsck-tests/058-bad-free-space-tree-entry/corrupt-free-space-tree.img.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/058-bad-free-space-tree-entry/corrupt-free-space-tree2.img.xz`

- Status: `OK`
- Second prebuilt corrupted Btrfs metadata image fixture for fsck test case `058-bad-free-space-tree-entry`. It broadens coverage by supplying a different free-space-tree corruption layout from `corrupt-free-space-tree....
- - Source path: `sources/base-system/btrfs-progs/tests/fsck-tests/058-bad-free-space-tree-entry/corrupt-free-space-tree2.img.xz`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
