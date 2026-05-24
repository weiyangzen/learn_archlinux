# Folder Research: sources/base-system/btrfs-progs/tests/convert-tests/019-ext4-copy-timestamps

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/convert-tests/019-ext4-copy-timestamps/test.sh`

- Status: `OK`
- This shell test validates that `btrfs-convert` preserves ext4 inode timestamps (`atime`, `mtime`, `ctime`) with full precision when converting an ext4 filesystem to btrfs.
- - `source "$TEST_TOP/common"`, `source "$TEST_TOP/common.convert"`: imports the btrfs-progs test harness utilities.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
