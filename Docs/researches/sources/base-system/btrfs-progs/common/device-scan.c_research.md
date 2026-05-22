# Research: sources/base-system/btrfs-progs/common/device-scan.c

- Purpose: Device discovery/registration helpers for btrfs filesystems, including fsid tracking and multipath filtering.
- Important symbols/config: `check_arg_type`, `test_uuid_unique`, `btrfs_scan_devices`, `btrfs_scan_argv_devices`, `btrfs_register_one_device`, `btrfs_add_to_fsid`, `is_seen_fsid` hash set (`SEEN_FSID_HASH_SIZE`), `btrfs_scan_done` singleton guard.
- Dependencies: `blkid`, `uuid`, optional `libudev`, btrfs ioctls (`/dev/btrfs-control`, `BTRFS_IOC_SCAN_DEV`), many kernel-shared fs/device primitives.
- Integration role: Entry point for building in-memory `fs_devices` topology and syncing discovered devices with kernel device registry.
- Risks: Scanning is environment-sensitive (blkid cache, permissions, multipath detection path); partial scan errors can lead to incomplete device sets.
- Study notes: Includes dual multipath detection strategy: static builds parse `/run/udev/data/*`, dynamic builds query udev properties.
