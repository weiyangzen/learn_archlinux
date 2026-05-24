# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/012-leaf-corruption

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/012-leaf-corruption/good.img.xz`

- Status: `OK`
- `good.img.xz` is the baseline Btrfs filesystem image fixture used by the paired `test.sh` fsck test. The script extracts it, mutates specific leaf-checksum bytes to induce controlled corruption, then validates `btrfs...
- - Path: `sources/base-system/btrfs-progs/tests/fsck-tests/012-leaf-corruption/good.img.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/012-leaf-corruption/test.sh`

- Status: `OK`
- This test validates Btrfs fsck recovery behavior after intentional leaf checksum corruption in leaves that do not include regular/preallocated data extents. It checks whether selected inodes are salvaged into `lost+fo...
- - `source "$TEST_TOP/common"`: imports shared test harness functions and env.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
