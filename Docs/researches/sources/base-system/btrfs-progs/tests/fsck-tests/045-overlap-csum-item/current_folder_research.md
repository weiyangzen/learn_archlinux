# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/045-overlap-csum-item

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/045-overlap-csum-item/overlap_csum_item.img.xz`

- Status: `OK`
- Binary test fixture used by btrfs-progs fsck tests to validate detection of overlapping checksum (csum) items. It is consumed indirectly by the test harness via `check_all_images` in the sibling `test.sh`.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/045-overlap-csum-item/overlap_csum_item.img.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/045-overlap-csum-item/test.sh`

- Status: `OK`
- Defines fsck regression test behavior for detecting overlapped csum items in a crafted btrfs image. The script asserts that `btrfs check` must fail on the fixture.
- - `source "$TEST_TOP/common" || exit`: imports shared test harness utilities and exits early if unavailable.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
