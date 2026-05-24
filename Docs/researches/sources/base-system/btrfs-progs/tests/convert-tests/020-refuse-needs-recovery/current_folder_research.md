# Folder Research: sources/base-system/btrfs-progs/tests/convert-tests/020-refuse-needs-recovery

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/convert-tests/020-refuse-needs-recovery/ext4.raw.xz`

- Status: `OK`
- Binary test fixture used by the btrfs-convert test case `020-refuse-needs-recovery`. It provides a prebuilt ext4 image that is intentionally marked unclean (`needs_recovery`) so conversion must be rejected.
- - Path: `sources/base-system/btrfs-progs/tests/convert-tests/020-refuse-needs-recovery/ext4.raw.xz`

### `sources/base-system/btrfs-progs/tests/convert-tests/020-refuse-needs-recovery/test.sh`

- Status: `OK`
- Defines convert test `020-refuse-needs-recovery`: ensure `btrfs-convert` fails on an ext filesystem image with `needs_recovery` set.
- - `source "$TEST_TOP/common"`: imports shared test framework functions and variables.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
