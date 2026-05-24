# Folder Research: sources/base-system/btrfs-progs/tests/misc-tests/017-recv-stream-malformatted

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/misc-tests/017-recv-stream-malformatted/test.sh`

- Status: `OK`
- This shell test validates that `btrfs receive` rejects obviously malformed or truncated send streams. It covers three negative-path inputs: empty input, one-byte input, and a 17-byte garbage header.
- - `source "$TEST_TOP/common"`: imports the btrfs test harness helpers and environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
