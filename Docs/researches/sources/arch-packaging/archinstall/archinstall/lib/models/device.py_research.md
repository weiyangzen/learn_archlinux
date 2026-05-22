# Research: `models/device.py`

## Purpose
Primary storage model layer for archinstall: disk layout selection, partition and filesystem modeling, LVM, Btrfs snapshots/subvolumes, encryption metadata, units/sizes, and lsblk-backed device info.

## Important symbols/config
- Layout and table enums: `DiskLayoutType`, `PartitionTable`, `PartitionType`, `PartitionFlag`, `FilesystemType`, `ModificationStatus`.
- Numeric/size primitives: `SectorSize`, `Size`, `Unit`, `Units`, `DeviceGeometry`.
- Core config graph:
  - `DiskLayoutConfiguration` (layout type + `DeviceModification` + optional `LvmConfiguration`, `DiskEncryption`, `BtrfsOptions`, pre-mount path)
  - `DeviceModification` -> list of `PartitionModification`
  - `LvmConfiguration` -> `LvmVolumeGroup` -> `LvmVolume`
  - `DiskEncryption` with `EncryptionType`, target partition/LV references by object IDs, optional `Fido2Device`, optional `iter_time`.
- Parsing/validation behavior:
  - `DiskLayoutConfiguration.parse_arg` reconstructs objects from serialized IDs and validates overlap/alignment/first-start/GPT-end constraints.
  - `PartitionModification.__post_init__` enforces path presence for existing/modify states and FS presence for modify.
  - `LvmConfiguration.__post_init__` enforces PV uniqueness across VGs.
- Discovery/helper models: `_DeviceInfo`, `_PartitionInfo`, `BDevice`, `LsblkInfo` (Pydantic model with custom validators/serializer).

## Dependencies
- Heavy external dependency on `parted` API (`Disk`, `Geometry`, `Partition`, partition constants).
- Uses `SysInfo` for default partition table, `device_handler` for real device resolution/detection, `Password` for encryption secrets, `pydantic` for validated runtime models.
- Translation helper `tr(...)` for user-facing labels.

## Integration role
- Serves as canonical domain model for all partitioning/encryption planner flows.
- Links JSON-like persisted config to runtime objects referencing discovered devices/partitions.
- Feeds UI tables/previews and downstream installation executors.

## Risks
- High complexity and dense cross-object references increase regression risk.
- Object-ID based linkage (`obj_id`) is fragile if serialization/deserialization ordering changes.
- `DiskEncryption.validate_enc` uses a heuristic (`>2 partitions`) that may over-restrict valid layouts.
- One in-code FIXME notes likely dead/incorrect parse path for `'lvm_pvs'` in `LvmConfiguration.parse_arg`.
- `Size` math uses integer operations and `abs` in `__sub__/__add__`; assumptions should be verified for edge cases.

## Study notes
- This file is the storage architecture backbone; read in layers: units/sizes -> partition mods -> device mods -> LVM/encryption.
- Pydantic `LsblkInfo` bridges raw CLI JSON into typed sizes/paths and is key for device discovery interoperability.
