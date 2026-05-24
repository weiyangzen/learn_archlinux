# Folder Research: sources/base-system/btrfs-progs/tests/convert-tests/021-uuid-fsid

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/convert-tests/021-uuid-fsid/test.sh`

- Status: `OK`
- This test validates `btrfs-convert --uuid` behavior when converting an ext4/ext2-style filesystem to Btrfs on a loop-backed test device. It confirms UUID handling for default conversion, generated UUIDs, copied UUIDs,...
- - `source "$TEST_TOP/common"` and `source "$TEST_TOP/common.convert"`: imports test harness utilities.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
