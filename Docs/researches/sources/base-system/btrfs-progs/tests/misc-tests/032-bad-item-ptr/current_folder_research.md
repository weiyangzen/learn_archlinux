# Folder Research: sources/base-system/btrfs-progs/tests/misc-tests/032-bad-item-ptr

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/misc-tests/032-bad-item-ptr/bad_item_ptr.raw.xz`

- Status: `OK`
- Binary test fixture used by btrfs-progs misc test `032-bad-item-ptr` to validate behavior on a heavily corrupted Btrfs tree leaf. The goal is regression coverage for issue `#128` (segfault prevention during tree dump...
- - Path: `sources/base-system/btrfs-progs/tests/misc-tests/032-bad-item-ptr/bad_item_ptr.raw.xz`

### `sources/base-system/btrfs-progs/tests/misc-tests/032-bad-item-ptr/test.sh`

- Status: `OK`
- Minimal misc regression test ensuring `btrfs inspect-internal dump-tree` does not segfault on a heavily corrupted tree leaf, while `btrfs check` still reports failure for that corruption (issue `#128`).
- - `source "$TEST_TOP/common"`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
