# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/071-orphan-fst-entry

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/071-orphan-fst-entry/.lowmem_repairable`

- Status: `OK`
- Empty sentinel file used by the btrfs-progs test harness to allow `btrfs check --mode=lowmem --repair` for this specific fsck test case.
- - Filename-as-flag: `.lowmem_repairable`

### `sources/base-system/btrfs-progs/tests/fsck-tests/071-orphan-fst-entry/orphan_fst_entries.img.xz`

- Status: `OK`
- Compressed filesystem image fixture for fsck test case `071-orphan-fst-entry`, used to validate repair/check behavior around orphan fs tree entry scenarios.
- - Artifact name: `orphan_fst_entries.img.xz`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
