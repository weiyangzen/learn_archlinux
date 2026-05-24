# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/068-orphan-dev-extent

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/068-orphan-dev-extent/.lowmem_repairable`

- Status: `OK`
- Empty sentinel file that marks this fsck case as eligible for low-memory repair-mode execution.
- - Beacon name: `.lowmem_repairable`

### `sources/base-system/btrfs-progs/tests/fsck-tests/068-orphan-dev-extent/default.img.xz`

- Status: `OK`
- Binary fsck fixture for case `068-orphan-dev-extent`; provides crafted filesystem state consumed by the generic fsck image workflow.
- - Filename pattern: `*.img.xz` (picked up by `check_all_images()` in `tests/common`).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
