# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/036-rescan-not-kicked-in

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/036-rescan-not-kicked-in/no_rescan_kicked_in.img`

- Status: `OK`
- Binary test fixture consumed by the fsck test harness for case `036-rescan-not-kicked-in`. It represents a crafted on-disk state used to validate that `btrfs check` does **not** emit a false qgroup accounting-differen...
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/036-rescan-not-kicked-in/no_rescan_kicked_in.img`

### `sources/base-system/btrfs-progs/tests/fsck-tests/036-rescan-not-kicked-in/test.sh`

- Status: `OK`
- Shell test entrypoint for fsck test case `036-rescan-not-kicked-in`. It verifies a known quota-rescan corner case does not trigger a false qgroup accounting difference error when running `btrfs check` on provided imag...
- - Shebang: `#!/bin/bash`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
