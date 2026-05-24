# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/050-invalid-block-group-used

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/050-invalid-block-group-used/.lowmem_repairable`

- Status: `OK`
- ` .lowmem_repairable` is an empty marker file used by the btrfs-progs testsuite to indicate that this fsck case is expected to be repairable when `btrfs check` runs in low-memory mode (`--mode=lowmem`).
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/050-invalid-block-group-used/.lowmem_repairable`

### `sources/base-system/btrfs-progs/tests/fsck-tests/050-invalid-block-group-used/default.img.xz`

- Status: `OK`
- `default.img.xz` is a compressed btrfs-image test artifact for fsck case `050-invalid-block-group-used`. It provides the crafted filesystem state used to validate detection and repair behavior for an invalid block-gro...
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/050-invalid-block-group-used/default.img.xz`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
