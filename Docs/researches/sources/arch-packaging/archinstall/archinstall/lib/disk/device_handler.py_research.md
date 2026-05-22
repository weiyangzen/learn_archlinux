# Research: sources/arch-packaging/archinstall/archinstall/lib/disk/device_handler.py

## Purpose
Core disk orchestration layer. Discovers block devices, builds partition metadata models, applies partition table changes, formats filesystems, manages LUKS lifecycle, and provides Btrfs subvolume helpers.

## Important Symbols / Config
- `DeviceHandler`: central class with mutable in-memory device map (`_devices`) and default partition table (`_partition_table`).
- `device_handler = DeviceHandler()`: module-level singleton used by menus and filesystem pipeline.
- Discovery helpers: `load_devices()`, `get_loop_devices()`, `_determine_fs_type()`, `get_btrfs_info()`.
- Provisioning path: `partition()`, `_setup_partition()`, `format()`, `format_encrypted()`, `encrypt()`.
- Safety/consistency methods: `fetch_part_info()`, `partprobe()`, `umount_all_existing()`, `wipe_dev()`.
- Temporary mountpoint constant: `_TMP_BTRFS_MOUNT = /mnt/arch_btrfs`.

## Dependencies
- `parted` bindings (`Device`, `Disk`, `Partition`, `Geometry`, etc.) for partition-table operations.
- Command execution via `SysCommand`; device sync/mount helpers from `disk.utils`.
- LUKS abstraction from `disk.luks` (`Luks2`, `unlock_luks2_dev`).
- Models from `archinstall.lib.models.device` (partition/filesystem/encryption data classes and enums).

## Integration Role
- Back-end engine used by high-level menus (`disk_menu.py`, `partitioning_menu.py`) and execution pipeline (`filesystem.py`).
- Bridges user-selected model objects (`DeviceModification`, `PartitionModification`) into concrete system commands (`mkfs`, `wipefs`, `cryptsetup`, `btrfs`, `partprobe`).
- Acts as authoritative source for current device/partition metadata used during interactive preview and validation.

## Risks
- High-impact module: bugs can destroy data (wipe/format/partition paths).
- Mutable default argument in `format(..., additional_parted_options: list[str] = [])` can leak state if ever mutated.
- `get_btrfs_info()` line mapping uses `('/' / name)` expression; path arithmetic on string literal appears suspicious and may break mountpoint matching.
- Heavy reliance on command output formats (`lsblk`, `btrfs`) can drift with tool versions.

## Study Notes
- Strong defensive checks for missing `partuuid/uuid/partn` after formatting reduce silent failures.
- GPT-specific flag/GUID logic is embedded (`LINUX_ROOT_X86_64`, `LINUX_HOME`, ESP behaviors).
- Wipe flow is metadata-oriented, not secure erase (`_wipe()` writes only first 1024 bytes).
