# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/018-leaf-crossing-stripes

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/018-leaf-crossing-stripes/default_case.raw.xz`

- Status: `OK`
- Compressed filesystem image fixture used by fsck test `018-leaf-crossing-stripes` to reproduce a specific metadata corruption condition: a leaf crossing RAID stripe boundary. This file is test input, not executable so...
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/018-leaf-crossing-stripes/default_case.raw.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/018-leaf-crossing-stripes/test.sh`

- Status: `OK`
- Defines fsck regression test `018-leaf-crossing-stripes`: verifies `btrfs check` reports an error message containing `crossing stripe boundary` for the provided crafted image.
- - Shebang: `#!/bin/bash`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
