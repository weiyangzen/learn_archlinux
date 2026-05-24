# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/034-bad-inode-flags

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/034-bad-inode-flags/default_case.img`

- Status: `OK`
- `default_case.img` is a prebuilt, intentionally corrupted btrfs test image used by fsck test case `034-bad-inode-flags`. Its role is to trigger inode-flag validation failures during `btrfs check`.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/034-bad-inode-flags/default_case.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/034-bad-inode-flags/test.sh`

- Status: `OK`
- This shell test validates that `btrfs check` detects invalid inode flags on symlink metadata states that cannot be set through standard syscall/ioctl paths. It is a negative test: successful behavior is command failur...
- - `source "$TEST_TOP/common" || exit`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
