# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/035-inline-bad-ram-bytes

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/035-inline-bad-ram-bytes/offset_by_one.img`

- Status: `OK`
- Binary fixture image used by the btrfs-progs `fsck-tests` case `035-inline-bad-ram-bytes`. It is intended to reproduce an old inline-extent metadata regression (ram_bytes offset-by-one) so `btrfs check`/fsck logic can...
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/035-inline-bad-ram-bytes/offset_by_one.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/035-inline-bad-ram-bytes/test.sh`

- Status: `OK`
- Entry script for btrfs-progs fsck test case `035-inline-bad-ram-bytes`. It documents the historical kernel regression and delegates actual validation to the shared image-driven test helper.
- - Shebang: `#!/bin/bash`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
