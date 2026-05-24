# Folder Research: sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/drdhdhdrd.e2image.raw.xz`

- Status: `OK`
- - Path: `sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/drdhdhdrd.e2image.raw.xz`
- - Type: binary fixture (`XZ compressed data`, CRC64)

### `sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/drdhdhrh.e2image.raw.xz`

- Status: `OK`
- - Path: `sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/drdhdhrh.e2image.raw.xz`
- - Type: binary fixture (`XZ compressed data`, CRC64)

### `sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/hrhdhdrd.e2image.raw.xz`

- Status: `OK`
- - Path: `sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/hrhdhdrd.e2image.raw.xz`
- - Type: binary fixture (`XZ compressed data`, CRC64)

### `sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/hrhdhrh.e2image.raw.xz`

- Status: `OK`
- Binary test fixture used by btrfs-progs convert test `004-ext2-backup-superblock-ranges` to exercise ext2 backup-superblock migration edge cases during `btrfs-convert` and rollback.
- - Path: `sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/hrhdhrh.e2image.raw.xz`

### `sources/base-system/btrfs-progs/tests/convert-tests/004-ext2-backup-superblock-ranges/test.sh`

- Status: `OK`
- Test driver for btrfs-progs convert test `004-ext2-backup-superblock-ranges`; verifies ext2 images with tricky backup superblock ranges can be converted to btrfs and rolled back safely.
- - `source "$TEST_TOP/common" || exit`: imports shared test harness and exits if unavailable.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
