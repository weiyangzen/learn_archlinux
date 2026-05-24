# Folder Research: sources/base-system/btrfs-progs/tests/misc-tests/049-btrfstune-transid-mismatch

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/misc-tests/049-btrfstune-transid-mismatch/default_case.img`

- Status: `OK`
- `default_case.img` is a small binary fixture used by misc test `049-btrfstune-transid-mismatch` to validate failure behavior in `btrfstune` when filesystem transaction IDs are inconsistent.
- - Path: `sources/base-system/btrfs-progs/tests/misc-tests/049-btrfstune-transid-mismatch/default_case.img`

### `sources/base-system/btrfs-progs/tests/misc-tests/049-btrfstune-transid-mismatch/test.sh`

- Status: `OK`
- Defines misc test `049-btrfstune-transid-mismatch`, asserting that `btrfstune` rejects an image with transaction-ID mismatch errors.
- - `source "$TEST_TOP/common" || exit`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
