# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/001-bad-file-extent-bytenr

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/001-bad-file-extent-bytenr/.lowmem_repairable`

- Status: `OK`
- This zero-byte marker file flags the fsck test case as eligible for low-memory repair runs. It is a control beacon, not data payload.
- - Beacon filename: `.lowmem_repairable`

### `sources/base-system/btrfs-progs/tests/fsck-tests/001-bad-file-extent-bytenr/default_case.img`

- Status: `OK`
- Binary fixture for fsck test case `001-bad-file-extent-bytenr`. It is one of the crafted `.img` inputs consumed by the generic fsck test flow to exercise `btrfs check` behavior on a corrupted file-extent bytenr scenario.
- - Filename convention: `default_case.img` (auto-discovered by the fsck test harness).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
