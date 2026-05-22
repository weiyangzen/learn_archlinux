# Research: sources/base-system/btrfs-progs/common/open-utils.c

- Purpose: Mount/device-aware opening and mounted-state detection helpers.
- Important symbols/config: `check_mounted_where`, `check_mounted`, `get_btrfs_mount`, `btrfs_open_path`, `btrfs_open_file_or_dir`, `btrfs_open_dir`, `btrfs_open_mnt`; loop-device match helper `blk_file_in_dev_list`.
- Dependencies: mount table parsing (`/proc/self/mounts`), `statfs` btrfs magic checks, path helpers, device scanning APIs.
- Integration role: Canonical way command code safely resolves whether target paths/devices are mounted btrfs and obtains usable fds.
- Risks: Mount-table race/window and permission issues can mislead checks; callers must handle negative errno returns carefully.
- Study notes: `btrfs_open_path` enforces filesystem type before opening, preventing accidental operations on non-btrfs targets.
