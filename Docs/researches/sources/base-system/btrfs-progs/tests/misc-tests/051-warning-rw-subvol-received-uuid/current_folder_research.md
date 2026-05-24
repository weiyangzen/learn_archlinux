# Folder Research: sources/base-system/btrfs-progs/tests/misc-tests/051-warning-rw-subvol-received-uuid

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/misc-tests/051-warning-rw-subvol-received-uuid/subvol-rw-recv.img`

- Status: `OK`
- This file is a crafted binary Btrfs filesystem image used by the paired test script to reproduce a specific metadata state: a read-write subvolume with `received_uuid` set, which should trigger a warning in `btrfs sub...
- - Path: `sources/base-system/btrfs-progs/tests/misc-tests/051-warning-rw-subvol-received-uuid/subvol-rw-recv.img`

### `sources/base-system/btrfs-progs/tests/misc-tests/051-warning-rw-subvol-received-uuid/test.sh`

- Status: `OK`
- Regression test for warning policy in `btrfs subvolume show` regarding `received_uuid`.
- It verifies:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
