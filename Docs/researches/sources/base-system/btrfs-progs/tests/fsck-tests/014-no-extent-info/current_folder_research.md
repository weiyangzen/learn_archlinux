# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/014-no-extent-info

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/014-no-extent-info/.lowmem_repairable`

- Status: `OK`
- Empty beacon file used by the btrfs-progs test harness to mark this fsck case as allowed to continue in low-memory repair mode (`btrfs check --mode=lowmem --repair`).
- - File is intentionally empty (`0` bytes).

### `sources/base-system/btrfs-progs/tests/fsck-tests/014-no-extent-info/no_extent.raw.xz`

- Status: `OK`
- Compressed raw Btrfs filesystem image used as crafted corruption input for fsck test case `014-no-extent-info`.
- - Format: `XZ compressed data, checksum CRC64`.

### `sources/base-system/btrfs-progs/tests/fsck-tests/014-no-extent-info/no_extent_bad_dev.img`

- Status: `OK`
- Binary metadata-dump style test artifact paired with case `014-no-extent-info`, likely representing a damaged-device variant for fsck behavior coverage.
- - File type: generic `data` (not directly recognized by `file` as raw filesystem).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
