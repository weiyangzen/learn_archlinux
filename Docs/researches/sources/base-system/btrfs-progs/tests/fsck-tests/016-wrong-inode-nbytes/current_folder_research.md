# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/016-wrong-inode-nbytes

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/016-wrong-inode-nbytes/.lowmem_repairable`

- Status: `OK`
- Zero-byte beacon file used by the btrfs-progs test harness to allow this fsck case to run in low-memory repair mode. Its presence is a control signal, not content-bearing data.
- - Filename contract: `.lowmem_repairable`

### `sources/base-system/btrfs-progs/tests/fsck-tests/016-wrong-inode-nbytes/default_case.img.xz`

- Status: `OK`
- Compressed filesystem-image fixture for fsck test case `016-wrong-inode-nbytes`. It provides deterministic on-disk corruption/input state consumed by the test harness.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/016-wrong-inode-nbytes/default_case.img.xz`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
