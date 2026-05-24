# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/040-compressed-nodatasum

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/040-compressed-nodatasum/compressed_extent_without_csum.raw.xz`

- Status: `OK`
- This file is a crafted Btrfs filesystem test image used by fsck test case `040-compressed-nodatasum`. It encodes an invalid on-disk state: a compressed file extent without checksum coverage, which `btrfs check` should...
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/040-compressed-nodatasum/compressed_extent_without_csum.raw.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/040-compressed-nodatasum/test.sh`

- Status: `OK`
- Defines fsck regression test `040-compressed-nodatasum`, asserting that `btrfs check` fails when an image contains a compressed extent without checksums.
- - Shebang: `#!/bin/bash`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
