# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests/043-bad-inode-generation

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/tests/fsck-tests/043-bad-inode-generation/.lowmem_repairable`

- Status: `OK`
- Empty marker file that flags this fsck test directory as eligible for low-memory repair runs.
- - Filename contract: `.lowmem_repairable`.

### `sources/base-system/btrfs-progs/tests/fsck-tests/043-bad-inode-generation/bad_inode_geneartion.img.xz`

- Status: `OK`
- Prebuilt compressed fsck fixture image for test case `043-bad-inode-generation`, likely representing inode-generation corruption for generic `btrfs check`/`--repair` validation.
- - Path/name: `bad_inode_geneartion.img.xz` (note upstream typo: `geneartion`).

### `sources/base-system/btrfs-progs/tests/fsck-tests/043-bad-inode-generation/bad_inode_transid.img.xz`

- Status: `OK`
- Prebuilt compressed fsck fixture image for test case `043-bad-inode-generation`, likely targeting inode transaction-id inconsistency handling in repair/check paths.
- - Path/name: `bad_inode_transid.img.xz`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
