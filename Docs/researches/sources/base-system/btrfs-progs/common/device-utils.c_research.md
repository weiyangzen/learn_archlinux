# Research: sources/base-system/btrfs-progs/common/device-utils.c

- Purpose: Generic and btrfs-specific block device operations: discard/zeroing, sizing, queue metadata, zoned preparation, aligned direct IO wrappers.
- Important symbols/config: `btrfs_prepare_device` with `PREP_DEVICE_*` flags, `device_discard_blocks`, `device_zero_blocks`, `btrfs_wipe_existing_sb`, `device_get_partition_size*`, `device_get_zone_*`, `btrfs_direct_pread/pwrite`, `cmp_device_id`.
- Dependencies: Linux ioctls (`BLKDISCARD`, `BLKGETSIZE64`, `BLKSSZGET`, `FIGETBSZ`), `blkid`, sysfs helper APIs, zoned helpers (`btrfs_get_zone_info`, reset functions).
- Integration role: Core pre-mkfs and maintenance plumbing ensuring media is sanitized/queried consistently across regular, loop, and zoned devices.
- Risks: Potentially destructive operations (discard/zero/reset zones); any incorrect target path/size can destroy data; direct-IO alignment handling must remain exact.
- Study notes: Zoned flow is stricter than regular flow and treats reset failures as hard errors to preserve sequential-zone correctness.
