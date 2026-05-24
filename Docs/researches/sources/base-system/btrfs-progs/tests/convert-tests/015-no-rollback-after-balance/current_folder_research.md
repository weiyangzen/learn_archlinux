# Folder Research: sources/base-system/btrfs-progs/tests/convert-tests/015-no-rollback-after-balance

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/convert-tests/015-no-rollback-after-balance/test.sh`

- Status: `OK`
- This test validates a safety invariant of `btrfs-convert`: once a converted filesystem has been balanced, rollback (`btrfs-convert -r`) must be refused, and metadata needed for integrity checks remains intact.
- - `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: pulls in the btrfs-progs test harness helpers.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
