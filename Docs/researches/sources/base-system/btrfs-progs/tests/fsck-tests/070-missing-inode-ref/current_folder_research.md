# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/070-missing-inode-ref

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/070-missing-inode-ref/.lowmem_repairable`

- Status: `OK`
- Empty sentinel/beacon file used by the btrfs-progs test harness to allow this fsck case to run in low-memory repair mode (`btrfs check --mode=lowmem --repair`).
- - File name: `.lowmem_repairable` (no content, 0 bytes).

### `sources/base-system/btrfs-progs/tests/fsck-tests/070-missing-inode-ref/default.img.xz`

- Status: `OK`
- Compressed btrfs-image test artifact for fsck case `070-missing-inode-ref`. It provides a prebuilt filesystem state used by generic fsck test flow (`check -> repair -> recheck`).
- - Filename/format: `default.img.xz` (`.img` metadata dump compressed with XZ).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
