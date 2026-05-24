# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/004-no-dir-index

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/004-no-dir-index/.lowmem_repairable`

- Status: `OK`
- Empty beacon file used by the btrfs test harness to mark this fsck case as safe to continue when `btrfs check --repair` is executed with `--mode=lowmem`.
- - Filename contract: `.lowmem_repairable`

### `sources/base-system/btrfs-progs/tests/fsck-tests/004-no-dir-index/default_case.img`

- Status: `OK`
- Binary fixture image for fsck case `004-no-dir-index`. It is consumed by generic fsck test logic to validate `btrfs check`/repair behavior against a crafted corruption scenario (missing directory index per case name).
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/004-no-dir-index/default_case.img`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
