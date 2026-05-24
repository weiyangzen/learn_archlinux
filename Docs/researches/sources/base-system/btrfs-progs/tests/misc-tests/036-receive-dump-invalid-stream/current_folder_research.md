# Folder Research: sources/base-system/btrfs-progs/tests/misc-tests/036-receive-dump-invalid-stream

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/misc-tests/036-receive-dump-invalid-stream/test.sh`

- Status: `OK`
- This test is a regression guard for `btrfs receive --dump` when parsing an invalid receive stream. It ensures the command fails instead of looping indefinitely, including when `--max-errors` is explicitly set.
- - `source "$TEST_TOP/common" || exit`: loads shared btrfs-progs test harness helpers and environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
