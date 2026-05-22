# Research: `sources/arch-packaging/archinstall/archinstall/scripts/only_hd.py`

## Purpose
Implements a disk-only preparation workflow: collect minimal disk-related choices, apply filesystem operations, mount layout, and prepare `/etc/fstab` path without performing base package installation.

## Important symbols / config
- `show_menu(...)`: starts `GlobalMenu`, disables everything, then enables only:
- `archinstall_language`
- `disk_config`
- `swap`
- `__config__`
- `perform_installation(...)`: mounts ordered layout and ensures `'<mountpoint>/etc/fstab'` parent directory exists.
- `main(...)`: standard config save/confirm/dry-run flow, then `FilesystemHandler.perform_filesystem_operations()` and disk-only installation phase.

## Dependencies
- UI/config: `GlobalMenu`, `tui`, `ConfigurationOutput`, translation/delayed warning.
- Disk/install plumbing: `FilesystemHandler`, `Installer`, `disk_layouts` debugging helper.

## Integration role
- Specialized script for storage provisioning workflows (partition/format/mount scaffolding) separate from full OS deployment.
- Useful as preparatory stage for custom/manual installations.

## Risks
- Because it performs filesystem operations, misuse can still destroy data even though OS install steps are skipped.
- Recursive `main(...)` re-entry on cancelled confirmation/warning can loop if repeatedly declined.
- No bootloader/base install means users may assume completion when system is intentionally non-bootable/incomplete.

## Study notes
- Intentional minimalism: no mirror, network, package, user, or bootloader configuration paths.
- Debug log captures post-operation disk layout state for support triage.
