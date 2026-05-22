# Research: sources/arch-packaging/archinstall/archinstall/lib/disk/filesystem.py

## Purpose
Execution-phase orchestrator that applies disk layout configuration: unmount, partition, format, optional encryption, optional LVM creation, and Btrfs subvolume provisioning.

## Important Symbols / Config
- `FilesystemHandler` with entrypoint `perform_filesystem_operations()`.
- `_format_partitions()` performs format+metadata refresh (`partn`, `partuuid`, `uuid`) after each partition operation.
- LVM paths:
  - `perform_lvm_operations()`
  - `_setup_lvm()`, `_format_lvm_vols()`, `_lvm_create_pvs()`
- Encryption/LVM combinations in `_setup_lvm_encrypted()`:
  - `LVM_ON_LUKS`: encrypt partitions first, then LVM.
  - `LUKS_ON_LVM`: create LVM first, then encrypt selected LVs.
- Ext4 e2scrub reservation handler: `_lvm_vol_handle_e2scrub()` reduces largest LV by 256 MiB.

## Dependencies
- Uses `device_handler` for partitioning, formatting, encryption and Btrfs operations.
- Uses LVM command wrappers from `lvm.py`.
- Consumes model layer (`DiskLayoutConfiguration`, `DiskEncryption`, `LvmConfiguration`, `PartitionModification`, sizes/enums).

## Integration Role
- Operational bridge between interactive planning (`disk_menu`, `encryption_menu`) and actual system modifications.
- Central place where chosen config semantics are applied in proper order with udev synchronization.
- Ensures final partition metadata is populated for downstream mount/install phases.

## Risks
- Extremely high-impact if logic errors occur (data loss, unbootable systems).
- Mutable default args (`enc_mods={}`, `enc_vols={}`) appear in multiple methods; although currently not mutated dangerously, pattern is risky.
- `_encrypt_partitions()` resets `enc_mods = {}` inside loop over devices, which can discard mappings from previous device iterations.
- Several timing/synchronization assumptions (poll loops, immediate LV visibility) depend on host behavior.

## Study Notes
- Clear separation between plan validation (`_validate_partitions`) and execution.
- Contains practical mitigations for LVM metadata overhead and ext4 maintenance tooling.
- Pre-mount mode intentionally short-circuits all operations for non-destructive installs.
