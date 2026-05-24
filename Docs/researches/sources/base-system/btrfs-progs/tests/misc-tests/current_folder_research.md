# Folder Research: sources/base-system/btrfs-progs/tests/misc-tests

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 0
- Recursive files: 87
- Direct child folders: 70

## Direct Child Folders

- `sources/base-system/btrfs-progs/tests/misc-tests/001-btrfstune-features`
- `sources/base-system/btrfs-progs/tests/misc-tests/002-uuid-rewrite`
- `sources/base-system/btrfs-progs/tests/misc-tests/003-zero-log`
- `sources/base-system/btrfs-progs/tests/misc-tests/004-shrink-fs`
- `sources/base-system/btrfs-progs/tests/misc-tests/005-convert-progress-thread-crash`
- `sources/base-system/btrfs-progs/tests/misc-tests/006-image-on-missing-device`
- `sources/base-system/btrfs-progs/tests/misc-tests/007-subvolume-sync`
- `sources/base-system/btrfs-progs/tests/misc-tests/008-leaf-crossing-stripes`
- `sources/base-system/btrfs-progs/tests/misc-tests/009-subvolume-sync-must-wait`
- `sources/base-system/btrfs-progs/tests/misc-tests/010-convert-delete-ext2-subvol`
- `sources/base-system/btrfs-progs/tests/misc-tests/011-delete-missing-device`
- `sources/base-system/btrfs-progs/tests/misc-tests/012-find-root-no-result`
- `sources/base-system/btrfs-progs/tests/misc-tests/013-subvolume-sync-crash`
- `sources/base-system/btrfs-progs/tests/misc-tests/014-filesystem-label`
- `sources/base-system/btrfs-progs/tests/misc-tests/015-dump-super-garbage`
- `sources/base-system/btrfs-progs/tests/misc-tests/016-send-clone-src`
- `sources/base-system/btrfs-progs/tests/misc-tests/017-recv-stream-malformatted`
- `sources/base-system/btrfs-progs/tests/misc-tests/018-recv-end-of-stream`
- `sources/base-system/btrfs-progs/tests/misc-tests/019-receive-clones-on-mounted-subvol`
- `sources/base-system/btrfs-progs/tests/misc-tests/020-fix-superblock-corruption`
- `sources/base-system/btrfs-progs/tests/misc-tests/021-image-multi-devices`
- `sources/base-system/btrfs-progs/tests/misc-tests/022-filesystem-du-on-empty-subvol`
- `sources/base-system/btrfs-progs/tests/misc-tests/023-device-usage-with-missing-device`
- `sources/base-system/btrfs-progs/tests/misc-tests/024-inspect-internal-rootid`
- `sources/base-system/btrfs-progs/tests/misc-tests/025-zstd-compression`
- `sources/base-system/btrfs-progs/tests/misc-tests/026-image-non-printable-chars`
- `sources/base-system/btrfs-progs/tests/misc-tests/027-subvol-list-deleted-toplevel`
- `sources/base-system/btrfs-progs/tests/misc-tests/028-superblock-recover`
- `sources/base-system/btrfs-progs/tests/misc-tests/029-send-p-different-mountpoints`
- `sources/base-system/btrfs-progs/tests/misc-tests/030-missing-device-image`
- `sources/base-system/btrfs-progs/tests/misc-tests/031-qgroup-parent-child-relation`
- `sources/base-system/btrfs-progs/tests/misc-tests/032-bad-item-ptr`
- `sources/base-system/btrfs-progs/tests/misc-tests/033-filename-length-limit`
- `sources/base-system/btrfs-progs/tests/misc-tests/034-metadata-uuid`
- `sources/base-system/btrfs-progs/tests/misc-tests/035-receive-common-mount-point-prefix`
- `sources/base-system/btrfs-progs/tests/misc-tests/036-receive-dump-invalid-stream`
- `sources/base-system/btrfs-progs/tests/misc-tests/037-fi-show-on-new-file`
- `sources/base-system/btrfs-progs/tests/misc-tests/038-backup-root-corruption`
- `sources/base-system/btrfs-progs/tests/misc-tests/039-receive-clone-from-current-subvolume`
- `sources/base-system/btrfs-progs/tests/misc-tests/040-subvolume-delete-default`
- `sources/base-system/btrfs-progs/tests/misc-tests/041-subvolume-delete-during-send`
- `sources/base-system/btrfs-progs/tests/misc-tests/042-inspect-internal-logical-resolve`
- `sources/base-system/btrfs-progs/tests/misc-tests/043-subvolume-set-default-toplevel`
- `sources/base-system/btrfs-progs/tests/misc-tests/045-receive-check-mount-type`
- `sources/base-system/btrfs-progs/tests/misc-tests/046-seed-multi-mount`
- `sources/base-system/btrfs-progs/tests/misc-tests/047-raid5-convert`
- `sources/base-system/btrfs-progs/tests/misc-tests/048-image-restore-mount`
- `sources/base-system/btrfs-progs/tests/misc-tests/049-btrfstune-transid-mismatch`
- `sources/base-system/btrfs-progs/tests/misc-tests/050-receive-prop-ro-to-rw`
- `sources/base-system/btrfs-progs/tests/misc-tests/051-warning-rw-subvol-received-uuid`
- `sources/base-system/btrfs-progs/tests/misc-tests/052-seed-dirty-log`
- `sources/base-system/btrfs-progs/tests/misc-tests/053-receive-write-encoded`
- `sources/base-system/btrfs-progs/tests/misc-tests/054-receive-dump-newlines`
- `sources/base-system/btrfs-progs/tests/misc-tests/055-qgroup-clear-stale`
- `sources/base-system/btrfs-progs/tests/misc-tests/056-subvolume-list-uuid`
- `sources/base-system/btrfs-progs/tests/misc-tests/057-btrfstune-free-space-tree`
- `sources/base-system/btrfs-progs/tests/misc-tests/058-replace-start-enqueue`
- `sources/base-system/btrfs-progs/tests/misc-tests/059-qgroup-show-stale-qgroup-crash`
- `sources/base-system/btrfs-progs/tests/misc-tests/060-ino-cache-clean`
- `sources/base-system/btrfs-progs/tests/misc-tests/061-reverse-receive`
- `sources/base-system/btrfs-progs/tests/misc-tests/062-fi-show-raw-dm-all-devices`
- `sources/base-system/btrfs-progs/tests/misc-tests/063-btrfstune-zoned-bgt`
- `sources/base-system/btrfs-progs/tests/misc-tests/064-csum-conversion-basic`
- `sources/base-system/btrfs-progs/tests/misc-tests/065-csum-conversion-inject`
- `sources/base-system/btrfs-progs/tests/misc-tests/066-image-filename`
- `sources/base-system/btrfs-progs/tests/misc-tests/067-btrfstune-simple-quota`
- `sources/base-system/btrfs-progs/tests/misc-tests/068-subvol-delete-recursive-show-child`
- `sources/base-system/btrfs-progs/tests/misc-tests/069-btrfstune-resume-bgt`
- `sources/base-system/btrfs-progs/tests/misc-tests/070-offline-resize`
- `sources/base-system/btrfs-progs/tests/misc-tests/071-btrfstune-enable-remap-tree`

## Direct File Signals

- No direct files in scope.

## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
