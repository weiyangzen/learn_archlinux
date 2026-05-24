# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 4
- Recursive files: 4
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree/already-present.img.xz`

- Status: `OK`
- Binary test fixture for fsck test `065-valid-log-tree`. This image represents a valid Btrfs log-tree state variant named "already-present", used to verify `btrfs check` does **not** emit false corruption alerts.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree/already-present.img.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree/compressed.img.xz`

- Status: `OK`
- Binary test fixture for fsck test `065-valid-log-tree`. This variant appears to represent a valid log-tree case involving compressed extents/items, ensuring `btrfs check` accepts the image without false alarms.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree/compressed.img.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree/hole.img.xz`

- Status: `OK`
- Binary test fixture for fsck test `065-valid-log-tree`. This variant is named "hole" and likely models a valid log-tree involving sparse/hole file extents, used to guard against false-positive corruption reports.
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree/hole.img.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree/test.sh`

- Status: `OK`
- Driver script for fsck regression case `065-valid-log-tree`. It verifies that `btrfs check` does not produce false alerts for all image fixtures in this directory.
- - Shebang: `#!/bin/bash`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
