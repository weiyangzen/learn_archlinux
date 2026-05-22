# Research: sources/arch-packaging/archinstall/examples/only_hd_installation.py

## Purpose
This manifest entry is a symlink to `../archinstall/scripts/only_hd.py`, a disk-only workflow that configures and applies storage layout without performing package/bootstrap installation.

## Important Symbols / Config
- `show_menu(...)` restricts `GlobalMenu` to limited options (`archinstall_language`, `disk_config`, `swap`, `__config__`).
- `perform_installation(...)` mounts configured layout using `Installer.mount_ordered_layout()`.
- Ensures `${mountpoint}/etc/fstab` parent exists to avoid exit errors.
- `main(...)` writes/saves config, supports dry-run, confirmation prompt, delayed warning, and filesystem operations.

## Dependencies
Relies on archinstall args/config, global menu, filesystem handler, installer, translation, TUI, and disk layout diagnostics.

## Integration Role
Useful utility mode for preparing disks/partitions ahead of another installation process or for testing storage config separately.

## Risks
- Destructive partition/format operations still apply.
- Produces mounted layout but not a bootable/usable installed OS by itself.
- Recursive restart on abort may hide repeated user cancellation patterns in logs.

## Study Notes
Good reference for separating storage orchestration from full operating-system installation logic.
