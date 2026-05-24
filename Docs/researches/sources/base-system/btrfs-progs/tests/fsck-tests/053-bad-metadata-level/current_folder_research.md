# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/053-bad-metadata-level

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/053-bad-metadata-level/default.img.xz`

- Status: `OK`
- Binary corruption fixture for fsck test `053-bad-metadata-level`. It is the input image that should make `btrfs check` fail due to invalid metadata backref level.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/053-bad-metadata-level/default.img.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/053-bad-metadata-level/test.sh`

- Status: `OK`
- Regression test ensuring `btrfs check` detects an invalid metadata backref level corruption and does not silently succeed.
- - `source "$TEST_TOP/common" || exit`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
