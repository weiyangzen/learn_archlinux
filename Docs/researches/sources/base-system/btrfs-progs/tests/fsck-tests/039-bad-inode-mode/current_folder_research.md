# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/039-bad-inode-mode

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/039-bad-inode-mode/.lowmem_repairable`

- Status: `OK`
- Zero-byte beacon file used by the btrfs-progs test harness to allow low-memory repair mode (`btrfs check --mode=lowmem --repair`) for this fsck test directory.
- - Filename contract: `.lowmem_repairable`

### `sources/base-system/btrfs-progs/tests/fsck-tests/039-bad-inode-mode/bad_free_space_cache_imode.raw.xz`

- Status: `OK`
- Compressed raw Btrfs filesystem image used as a crafted corruption fixture in fsck test `039-bad-inode-mode`. It targets inode mode corruption associated with free-space-cache context (per filename semantics).
- - Artifact name: `bad_free_space_cache_imode.raw.xz`

### `sources/base-system/btrfs-progs/tests/fsck-tests/039-bad-inode-mode/bad_imodes_in_subvolume_tree.img.xz`

- Status: `OK`
- Compressed Btrfs metadata-dump style fixture (by `.img.xz` convention) for inode-mode corruption in subvolume tree structures (per filename). Used by generic fsck image pipeline in test `039-bad-inode-mode`.
- - Artifact name: `bad_imodes_in_subvolume_tree.img.xz`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
