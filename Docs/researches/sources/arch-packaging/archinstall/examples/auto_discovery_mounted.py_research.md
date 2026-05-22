# Research: sources/arch-packaging/archinstall/examples/auto_discovery_mounted.py

## Purpose
Tiny example that builds a `DiskLayoutConfiguration` from already-mounted filesystems under `/mnt/archinstall`. It demonstrates pre-mounted install discovery instead of partitioning from scratch.

## Important Symbols / Config
- `root_mount_dir = Path('/mnt/archinstall')`
- `device_handler.detect_pre_mounted_mods(root_mount_dir)` discovers device modifications from mount state.
- `DiskLayoutConfiguration(DiskLayoutType.Pre_mount, device_modifications=mods)` creates the config object consumed by install flows.

## Dependencies
- `archinstall.lib.disk.device_handler`
- `archinstall.lib.models.device` (`DiskLayoutConfiguration`, `DiskLayoutType`)
- Python `pathlib.Path`

## Integration Role
Acts as a minimal building block for scripting installs where disks were prepared externally (manual partitioning, rescue workflows, CI images).

## Risks
- Hard-coded mount root may not match runtime setup.
- No validation/error handling if no mounts are found or discovery is partial.

## Study Notes
Useful as a reference for `Pre_mount` mode object construction; it intentionally omits installer execution and safety checks.
