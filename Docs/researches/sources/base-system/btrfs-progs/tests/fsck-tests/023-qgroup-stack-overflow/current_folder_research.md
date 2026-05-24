# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/023-qgroup-stack-overflow

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/023-qgroup-stack-overflow/quota_balance_loop_backref.raw.xz`

- Status: `OK`
- Compressed Btrfs filesystem test image used by fsck test case `023-qgroup-stack-overflow` to reproduce a historical stack-overflow bug in qgroup verification when relocation-tree backrefs are involved.
- - File format: `XZ compressed data` with `CRC64` integrity check.

### `sources/base-system/btrfs-progs/tests/fsck-tests/023-qgroup-stack-overflow/test.sh`

- Status: `OK`
- Defines fsck regression test execution for qgroup stack-overflow scenario, verifying that `btrfs check` can process the provided image without recursive overflow failures.
- - Shebang: `#!/bin/bash` (Bash test harness script).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
