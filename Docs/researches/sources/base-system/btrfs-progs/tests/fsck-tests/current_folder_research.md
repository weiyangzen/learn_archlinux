# Folder Research: sources/base-system/btrfs-progs/tests/fsck-tests

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 0
- Recursive files: 143
- Direct child folders: 70

## Direct Child Folders

- `sources/base-system/btrfs-progs/tests/fsck-tests/001-bad-file-extent-bytenr`
- `sources/base-system/btrfs-progs/tests/fsck-tests/002-bad-transid`
- `sources/base-system/btrfs-progs/tests/fsck-tests/003-shift-offsets`
- `sources/base-system/btrfs-progs/tests/fsck-tests/004-no-dir-index`
- `sources/base-system/btrfs-progs/tests/fsck-tests/005-bad-item-offset`
- `sources/base-system/btrfs-progs/tests/fsck-tests/006-bad-root-items`
- `sources/base-system/btrfs-progs/tests/fsck-tests/007-bad-offset-snapshots`
- `sources/base-system/btrfs-progs/tests/fsck-tests/008-bad-dir-index-name`
- `sources/base-system/btrfs-progs/tests/fsck-tests/009-no-dir-item-or-index`
- `sources/base-system/btrfs-progs/tests/fsck-tests/010-no-rootdir-inode-item`
- `sources/base-system/btrfs-progs/tests/fsck-tests/011-no-inode-item`
- `sources/base-system/btrfs-progs/tests/fsck-tests/012-leaf-corruption`
- `sources/base-system/btrfs-progs/tests/fsck-tests/013-extent-tree-rebuild`
- `sources/base-system/btrfs-progs/tests/fsck-tests/014-no-extent-info`
- `sources/base-system/btrfs-progs/tests/fsck-tests/016-wrong-inode-nbytes`
- `sources/base-system/btrfs-progs/tests/fsck-tests/017-missing-all-file-extent`
- `sources/base-system/btrfs-progs/tests/fsck-tests/018-leaf-crossing-stripes`
- `sources/base-system/btrfs-progs/tests/fsck-tests/019-non-skinny-false-alert`
- `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases`
- `sources/base-system/btrfs-progs/tests/fsck-tests/021-partially-dropped-snapshot-case`
- `sources/base-system/btrfs-progs/tests/fsck-tests/022-qgroup-rescan-halfway`
- `sources/base-system/btrfs-progs/tests/fsck-tests/023-qgroup-stack-overflow`
- `sources/base-system/btrfs-progs/tests/fsck-tests/024-clear-space-cache`
- `sources/base-system/btrfs-progs/tests/fsck-tests/025-file-extents`
- `sources/base-system/btrfs-progs/tests/fsck-tests/026-bad-dir-item-name`
- `sources/base-system/btrfs-progs/tests/fsck-tests/027-bad-extent-inline-ref-type`
- `sources/base-system/btrfs-progs/tests/fsck-tests/028-unaligned-super-dev-sizes`
- `sources/base-system/btrfs-progs/tests/fsck-tests/029-valid-orphan-item`
- `sources/base-system/btrfs-progs/tests/fsck-tests/030-reflinked-prealloc-extents`
- `sources/base-system/btrfs-progs/tests/fsck-tests/031-metadatadump-check-data-csum`
- `sources/base-system/btrfs-progs/tests/fsck-tests/032-corrupted-qgroup`
- `sources/base-system/btrfs-progs/tests/fsck-tests/033-lowmem-collission-dir-items`
- `sources/base-system/btrfs-progs/tests/fsck-tests/034-bad-inode-flags`
- `sources/base-system/btrfs-progs/tests/fsck-tests/035-inline-bad-ram-bytes`
- `sources/base-system/btrfs-progs/tests/fsck-tests/036-bad-dev-extents`
- `sources/base-system/btrfs-progs/tests/fsck-tests/036-rescan-not-kicked-in`
- `sources/base-system/btrfs-progs/tests/fsck-tests/037-freespacetree-repair`
- `sources/base-system/btrfs-progs/tests/fsck-tests/038-missing-one-file-extent`
- `sources/base-system/btrfs-progs/tests/fsck-tests/039-bad-inode-mode`
- `sources/base-system/btrfs-progs/tests/fsck-tests/040-compressed-nodatasum`
- `sources/base-system/btrfs-progs/tests/fsck-tests/041-invalid-root-generation`
- `sources/base-system/btrfs-progs/tests/fsck-tests/042-half-dropped-inode`
- `sources/base-system/btrfs-progs/tests/fsck-tests/043-bad-inode-generation`
- `sources/base-system/btrfs-progs/tests/fsck-tests/044-invalid-extent-item-generation`
- `sources/base-system/btrfs-progs/tests/fsck-tests/045-overlap-csum-item`
- `sources/base-system/btrfs-progs/tests/fsck-tests/047-dev-bytes-used`
- `sources/base-system/btrfs-progs/tests/fsck-tests/049-dir-hard-link`
- `sources/base-system/btrfs-progs/tests/fsck-tests/050-invalid-block-group-used`
- `sources/base-system/btrfs-progs/tests/fsck-tests/051-invalid-super-bytes-used`
- `sources/base-system/btrfs-progs/tests/fsck-tests/052-init-csum-tree`
- `sources/base-system/btrfs-progs/tests/fsck-tests/053-bad-metadata-level`
- `sources/base-system/btrfs-progs/tests/fsck-tests/054-orphan-directory`
- `sources/base-system/btrfs-progs/tests/fsck-tests/055-super-num-devs-mismatch`
- `sources/base-system/btrfs-progs/tests/fsck-tests/056-raid56-false-alerts`
- `sources/base-system/btrfs-progs/tests/fsck-tests/057-seed-false-alerts`
- `sources/base-system/btrfs-progs/tests/fsck-tests/058-bad-free-space-tree-entry`
- `sources/base-system/btrfs-progs/tests/fsck-tests/059-shrunk-device`
- `sources/base-system/btrfs-progs/tests/fsck-tests/060-degraded-check`
- `sources/base-system/btrfs-progs/tests/fsck-tests/061-out-of-order-inline-backref`
- `sources/base-system/btrfs-progs/tests/fsck-tests/063-log-missing-csum`
- `sources/base-system/btrfs-progs/tests/fsck-tests/064-deprecated-inode-cache`
- `sources/base-system/btrfs-progs/tests/fsck-tests/065-valid-log-tree`
- `sources/base-system/btrfs-progs/tests/fsck-tests/066-missing-root-orphan-item`
- `sources/base-system/btrfs-progs/tests/fsck-tests/067-dupe-filename`
- `sources/base-system/btrfs-progs/tests/fsck-tests/068-orphan-dev-extent`
- `sources/base-system/btrfs-progs/tests/fsck-tests/069-unknown-fs-tree-key`
- `sources/base-system/btrfs-progs/tests/fsck-tests/070-missing-inode-ref`
- `sources/base-system/btrfs-progs/tests/fsck-tests/071-orphan-fst-entry`
- `sources/base-system/btrfs-progs/tests/fsck-tests/072-verity-items`
- `sources/base-system/btrfs-progs/tests/fsck-tests/073-squota`

## Direct File Signals

- No direct files in scope.

## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
