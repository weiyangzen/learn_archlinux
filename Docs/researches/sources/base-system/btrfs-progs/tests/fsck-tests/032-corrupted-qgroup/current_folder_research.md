# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/032-corrupted-qgroup

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/032-corrupted-qgroup/qgroup_corrupted.img`

- Status: `OK`
- Binary test fixture consumed by the fsck test case `032-corrupted-qgroup`. It is intended to represent a Btrfs filesystem image with qgroup metadata corruption so `btrfs check` can validate detection/repair behavior.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/032-corrupted-qgroup/qgroup_corrupted.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/032-corrupted-qgroup/test.sh`

- Status: `OK`
- Defines fsck test `032-corrupted-qgroup` behavior: verify that `btrfs check` fails on a corrupted qgroup image, then verify `--repair --force` succeeds to ensure recoverability.
- - Shebang: `#!/bin/bash`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
