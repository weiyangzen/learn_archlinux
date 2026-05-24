# Folder Research: sources/base-system/btrfs-progs/tests/convert-tests/006-large-hole-extent

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/convert-tests/006-large-hole-extent/test.sh`

- Status: `OK`
- This shell test is a focused regression check for `btrfs-convert` handling of a very large sparse-hole extent in an ext4 source filesystem. It creates one file with data at offset 1 GiB (`seek=1024` with `bs=1M`) to f...
- - `source "$TEST_TOP/common"`, `source "$TEST_TOP/common.convert"`: imports shared test harness functions and environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
