# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/041-invalid-root-generation

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/041-invalid-root-generation/.lowmem_repairable`

- Status: `OK`
- Empty marker file used by the btrfs-progs test harness to declare that this fsck test case supports `btrfs check --mode=lowmem --repair` continuation semantics.
- - Filename contract: `.lowmem_repairable`.

### `sources/base-system/btrfs-progs/tests/fsck-tests/041-invalid-root-generation/default_case.img`

- Status: `OK`
- Binary fixture image for fsck test case `041-invalid-root-generation`. It represents a crafted filesystem state used to validate checker/repair behavior around invalid root generation metadata.
- - Fixture name follows harness convention: `default_case.img`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
