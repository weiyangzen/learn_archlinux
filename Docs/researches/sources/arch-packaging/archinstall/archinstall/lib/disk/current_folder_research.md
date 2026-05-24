# Folder Research: sources/arch-packaging/archinstall/archinstall/lib/disk

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 11
- Recursive files: 11
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/disk/__init__.py`

- Status: `OK`
- Empty package initializer for `archinstall.lib.disk`.
- - No symbols; file is `0` bytes.

### `sources/arch-packaging/archinstall/archinstall/lib/disk/device_handler.py`

- Status: `OK`
- Core disk orchestration layer. Discovers block devices, builds partition metadata models, applies partition table changes, formats filesystems, manages LUKS lifecycle, and provides Btrfs subvolume helpers.
- - `DeviceHandler`: central class with mutable in-memory device map (`_devices`) and default partition table (`_partition_table`).

### `sources/arch-packaging/archinstall/archinstall/lib/disk/disk_menu.py`

- Status: `OK`
- Top-level TUI workflow for disk layout selection. Builds `DiskLayoutConfiguration`, optional LVM plan, optional encryption settings, and optional Btrfs snapshot config.
- - `DiskMenuConfig` dataclass: temporary state bundle (`disk_config`, `lvm_config`, snapshot config, encryption config).

### `sources/arch-packaging/archinstall/archinstall/lib/disk/encryption_menu.py`

- Status: `OK`
- Interactive encryption configuration menu. Collects encryption type, passphrase, KDF iteration time, selected encryption targets (partitions or LVM volumes), and optional FIDO2 HSM device.
- - `DiskEncryptionMenu(AbstractSubMenu[DiskEncryption])` is the main stateful controller.

### `sources/arch-packaging/archinstall/archinstall/lib/disk/fido.py`

- Status: `OK`
- FIDO2 hardware-token integration utility. Detects compatible devices and supports enrolling a token into LUKS unlock flow via `systemd-cryptenroll`.
- - `Fido2` class with cached discovery state:

### `sources/arch-packaging/archinstall/archinstall/lib/disk/filesystem.py`

- Status: `OK`
- Execution-phase orchestrator that applies disk layout configuration: unmount, partition, format, optional encryption, optional LVM creation, and Btrfs subvolume provisioning.
- - `FilesystemHandler` with entrypoint `perform_filesystem_operations()`.

### `sources/arch-packaging/archinstall/archinstall/lib/disk/luks.py`

- Status: `OK`
- LUKS2 lifecycle abstraction for encrypting devices/volumes, opening/closing mappers, managing keyfiles, and writing `crypttab` entries for boot-time unlock behavior.
- - `Luks2` dataclass fields: `luks_dev_path`, `mapper_name`, `password`, `key_file`, `auto_unmount`.

### `sources/arch-packaging/archinstall/archinstall/lib/disk/lvm.py`

- Status: `OK`
- Thin LVM command utility layer: querying LV/VG/PV metadata and performing create/change/import/export/reduce operations.
- - `_lvm_info()` parses JSON output from `lvs/vgs/pvs` into model objects.

### `sources/arch-packaging/archinstall/archinstall/lib/disk/partitioning_menu.py`

- Status: `OK`
- Interactive manual partition editor. Represents disk as partitions + free-space segments, provides action-driven edits, and returns a `DeviceModification` plan.
- - `FreeSpace`: start/end/length model for unallocated ranges.

### `sources/arch-packaging/archinstall/archinstall/lib/disk/subvolume_menu.py`

- Status: `OK`
- Small list-management menu for CRUD operations on Btrfs subvolume definitions (`name` + `mountpoint`).
- - `SubvolumeMenu(ListManager[SubvolumeModification])`.

### `sources/arch-packaging/archinstall/archinstall/lib/disk/utils.py`

- Status: `OK`
- Low-level disk utility helpers: `lsblk` parsing, mountpoint/device lookup, udev synchronization, mount/umount/swap command wrappers.
- - `LsblkOutput(BaseModel)` with `blockdevices: list[LsblkInfo]`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
