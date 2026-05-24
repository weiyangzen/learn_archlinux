# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/051-invalid-super-bytes-used

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/051-invalid-super-bytes-used/.lowmem_repairable`

- Status: `OK`
- Empty marker file used by the btrfs-progs test harness to allow this fsck case to proceed when `btrfs check --mode=lowmem` is combined with `--repair`.
- - File is intentionally zero-byte (`0 bytes`); presence is the signal.

### `sources/base-system/btrfs-progs/tests/fsck-tests/051-invalid-super-bytes-used/default.img.xz`

- Status: `OK`
- Compressed test image input for fsck case `051-invalid-super-bytes-used`, used to validate `btrfs check` corruption detection and repair behavior for an invalid superblock `bytes_used` scenario.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/051-invalid-super-bytes-used/default.img.xz`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
