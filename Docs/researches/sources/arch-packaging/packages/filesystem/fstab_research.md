# Research: sources/arch-packaging/packages/filesystem/fstab

## Purpose
Minimal default `/etc/fstab` template with usage comments only.

## Important symbols/config
- Contains header and column format hint; no active mount entries.

## Dependencies
- Consulted by mount/systemd-fstab-generator when administrator populates it.
- Marked as pacman backup file.

## Integration role
Provides safe starting point avoiding incorrect hardcoded mounts on fresh systems.

## Risks
- If left unconfigured where static mounts are required, expected filesystems may not auto-mount.

## Study notes
- Included in `/usr/share/factory/etc` and restorable through tmpfiles copy rules.
