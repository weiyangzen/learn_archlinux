# Folder Research: sources/base-system/btrfs-progs/tests/convert-tests/012-reiserfs-large-hole-extent

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/convert-tests/012-reiserfs-large-hole-extent/test.sh`

- Status: `OK`
- This test is a focused regression check for `btrfs-convert` handling a ReiserFS file that contains a very large sparse-hole extent. It creates a ReiserFS test image, writes a 1 MiB data block at a large offset (`seek=...
- - `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports shared test framework helpers.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
