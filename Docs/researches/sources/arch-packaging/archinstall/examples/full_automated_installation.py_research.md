# Research: sources/arch-packaging/archinstall/examples/full_automated_installation.py

## Purpose
End-to-end scripted installation example that manually constructs disk model objects, performs filesystem operations, and runs a minimal installation with optional profile/user provisioning.

## Important Symbols / Config
- Disk object acquisition: `device_handler.get_device(Path('/dev/sda'))`.
- Partition models: `PartitionModification` for `/boot`, root, and `/home` with explicit `Size`/`Unit`.
- Layout wrapper: `DiskLayoutConfiguration(config_type=DiskLayoutType.Default, ...)`.
- Optional encryption: `DiskEncryption(..., encryption_type=EncryptionType.LUKS, partitions=[home_partition])`.
- Mutating operation: `FilesystemHandler(disk_config).perform_filesystem_operations()`.
- Installer workflow:
  - `installation.mount_ordered_layout()`
  - `installation.minimal_installation(hostname='minimal-arch')`
  - extra packages and user creation
- Profile integration via `profile_handler.install_profile_config`.

## Dependencies
Heavy use of archinstall internals: disk models, installer API, profiles, user/auth models.

## Integration Role
Programmatic reference for advanced automation where callers need full control over object-level install configuration.

## Risks
- Data-destruction risk from partitioning/formatting operations.
- Potential size arithmetic issue: `start_home = root_partition.length` does not account for root partition start offset.
- Credentials are hard-coded plaintext placeholders.

## Study Notes
Best file in this set for understanding low-level model construction and installer call order.
