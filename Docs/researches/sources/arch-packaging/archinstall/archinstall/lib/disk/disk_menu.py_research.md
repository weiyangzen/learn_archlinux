# Research: sources/arch-packaging/archinstall/archinstall/lib/disk/disk_menu.py

## Purpose
Top-level TUI workflow for disk layout selection. Builds `DiskLayoutConfiguration`, optional LVM plan, optional encryption settings, and optional Btrfs snapshot config.

## Important Symbols / Config
- `DiskMenuConfig` dataclass: temporary state bundle (`disk_config`, `lvm_config`, snapshot config, encryption config).
- `DiskLayoutConfigurationMenu(AbstractSubMenu)`: orchestrates interactive sequence and dependency gating.
- Core selectors: `select_disk_config()`, `select_lvm_config()`, `select_devices()`.
- Layout generators: `suggest_single_disk_layout()`, `suggest_multi_disk_layout()`, `suggest_lvm_layout()`.
- Defaults:
  - Boot partition: `_boot_partition()` creates 1 GiB FAT32 at 1 MiB offset.
  - Root sizing heuristic: `process_root_partition_size()` (32 GiB min, 50 GiB cap, else ~10%).
  - Default Btrfs subvolumes: `@`, `@home`, `@log`, `@pkg` via `get_default_btrfs_subvols()`.

## Dependencies
- Depends on `device_handler` for device inventory and pre-mounted detection.
- Delegates partition editing to `manual_partitioning()` (`partitioning_menu.py`).
- Delegates encryption flow to `DiskEncryptionMenu` (`encryption_menu.py`).
- Uses TUI framework primitives (`Selection`, `Table`, `Confirmation`, `MenuItemGroup`).

## Integration Role
- Primary UX entry point that composes disk-related model objects for later execution in `filesystem.py`.
- Enforces feature coupling and resets incompatible state when upstream choices change (e.g., disk config changes reset LVM/encryption).
- Converts user intent into machine-actionable `DeviceModification`, `LvmConfiguration`, and `DiskEncryption` objects.

## Risks
- Heuristic defaults may not match specialized storage needs (RAID, unusual boot requirements, constrained disks).
- Multi-disk chooser depends on simplistic capacity rules and may choose non-optimal root/home placement.
- Reliance on translated display strings in some comparisons can be brittle if localization semantics change.

## Study Notes
- Dependency checks (`_check_dep_lvm`, `_check_dep_btrfs`) intentionally hide unsupported menu branches.
- Pre-mount mode bypasses destructive setup and trusts user-provided mounted layout.
- LVM suggestion logic intentionally disables separate home volume when Btrfs subvolumes are selected.
