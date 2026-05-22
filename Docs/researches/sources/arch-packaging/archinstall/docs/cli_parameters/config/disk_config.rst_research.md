# Research: sources/arch-packaging/archinstall/docs/cli_parameters/config/disk_config.rst

## Purpose
Defines the three supported `disk_config` modes and provides JSON examples for default/manual storage layouts, including filesystem-specific partition structures.

## Important Symbols / Config Surface
- `config_type` modes:
1. `pre_mounted_config`
2. `default_layout`
3. `manual_partitioning`
- Core fields across examples:
1. `mountpoint`
2. `device_modifications`
3. `device`
4. `wipe`
5. `partitions`
6. Per-partition: `fs_type`, `flags`, `mountpoint`, `start`, `length`/`size`, `type`, `status`, `obj_id`
- BTRFS-specific surface:
1. `btrfs` subvolume list (`name`, `mountpoint`)
2. `mount_options` (example: `compress=zstd`)

## Dependencies
- Manual mode integrates with `pyparted` and internal Archinstall disk logic.
- Imports schema details from `manual_options.csv` via `csv-table` directive.
- Ties into `disk_encryption` through `obj_id` references.

## Integration Role
- Primary storage contract for unattended installs.
- Determines whether installer reuses existing mounts, generates a default wiped layout, or applies fully custom partition plans.
- Supplies identifiers and layout metadata used later by mount/boot/encryption phases.

## Risks / Caveats
- `default_layout` explicitly wipes data.
- Complex layouts (for example RAID) may be hard to autodetect in `pre_mounted_config` mode.
- Manual examples are user-specific; unit/value mistakes (`sectors`, `MB`, `MiB`, `B`) can make plans invalid or destructive.
- Field naming varies across examples (`length` vs `size`), increasing interpretation risk if copied blindly.

## Study Notes
- `pre_mounted_config` depends on manual mounts under `/mnt/archinstall` and performs no partitioning.
- EFI boot flag handling is documented: `boot` can auto-map to ESP GUID when booted in EFI mode.
- For advanced filesystems, generating a config through interactive Archinstall and then reusing it is the recommended pattern.
