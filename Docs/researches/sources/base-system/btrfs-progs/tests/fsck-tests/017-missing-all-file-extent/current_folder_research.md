# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/017-missing-all-file-extent

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/017-missing-all-file-extent/.lowmem_repairable`

- Status: `OK`
- Empty sentinel file used by the btrfs-progs test harness to mark this fsck test case as eligible for `btrfs check --mode=lowmem` when repair mode is requested.
- - File name is the contract: `.lowmem_repairable`.

### `sources/base-system/btrfs-progs/tests/fsck-tests/017-missing-all-file-extent/default_case.img.xz`

- Status: `OK`
- Compressed filesystem test fixture used by fsck test `017-missing-all-file-extent`; it likely encodes a crafted corruption scenario (missing file extent) consumed by test scripts/harness.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/017-missing-all-file-extent/default_case.img.xz`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
