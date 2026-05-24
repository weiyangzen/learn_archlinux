# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/006-bad-root-items

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/006-bad-root-items/default_case.tar.xz`

- Status: `OK`
- Binary test fixture archive for `btrfs-progs` fsck test `006-bad-root-items`; provides a corrupted filesystem image used to validate `btrfs check` detection and repair flow.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/006-bad-root-items/default_case.tar.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/006-bad-root-items/skinny_case.tar.xz`

- Status: `OK`
- Binary test fixture archive for the “skinny metadata” variant of fsck test `006-bad-root-items`; exercises the same bad-root-item scenario under a different on-disk metadata format expectation.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/006-bad-root-items/skinny_case.tar.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/006-bad-root-items/test.sh`

- Status: `OK`
- Minimal fsck regression driver that validates `btrfs check` corruption detection/repair across two prepared images: default and skinny bad-root-item cases.
- - `source "$TEST_TOP/common" || exit`: imports shared test harness functions and environment.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
