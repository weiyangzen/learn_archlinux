# Folder Research: sources/base-system/btrfs-progs/tests/convert-tests/027-large-symbolic-link

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/convert-tests/027-large-symbolic-link/test.sh`

- Status: `OK`
- This test verifies that `btrfs-convert` preserves a maximal-length symbolic link target correctly when converting an ext4 filesystem to Btrfs. It specifically targets a historical off-by-one behavior where conversion...
- - `source "$TEST_TOP/common"`, `source "$TEST_TOP/common.convert"`: imports the shared btrfs-progs test harness and convert-test helpers.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
