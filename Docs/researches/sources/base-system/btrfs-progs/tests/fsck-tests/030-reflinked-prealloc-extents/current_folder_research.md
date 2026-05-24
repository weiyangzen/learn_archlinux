# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/030-reflinked-prealloc-extents

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/030-reflinked-prealloc-extents/reflinked-prealloc-extents.img.xz`

- Status: `OK`
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/030-reflinked-prealloc-extents/reflinked-prealloc-extents.img.xz`
- - Type: XZ compressed data (CRC64 checksum)

### `sources/base-system/btrfs-progs/tests/fsck-tests/030-reflinked-prealloc-extents/test.sh`

- Status: `OK`
- - Defines an fsck regression test ensuring `btrfs check` does not falsely flag checksum inconsistencies for a valid reflink/prealloc shared-extent scenario.
- - Documents the real-world crash/power-fail sequence that can create this state.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
