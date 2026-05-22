# Research: sources/arch-packaging/archinstall/archinstall/lib/installer.py

- Purpose: Primary installation execution engine. Handles mount/import flow, base package bootstrap, locale/network/service setup, encryption hooks, user management, initramfs, UKI, and bootloader installation.
- Important symbols/config: `Installer` class and major methods: `mount_ordered_layout`, `minimal_installation`, `mkinitcpio`, `set_mirrors`, `genfstab`, `add_bootloader` (Systemd/Grub/Limine/Efistub/Refind), `create_users`, `set_locale`, `set_keyboard_language`, `run_custom_user_commands`. Helper state: `_hooks`, `_kernel_params`, `_helper_flags`, `_disk_encryption`.
- Dependencies: Nearly every subsystem: disk/luks/lvm utilities, boot container (`Boot`), pacman wrapper, mirror config, hardware inspection, plugin hooks, command runner.
- Integration role: Converts validated `ArchConfig` intent into concrete on-disk target system state. This is the highest-impact module for runtime correctness.
- Risks: Very high operational risk surface (partition mounting, encryption mapping, bootloader writes, service enabling). Many code paths are environment-sensitive (UEFI/BIOS, encrypted LVM variants, UKI mode).
- Study notes: Plugin hook points (`on_install`, `on_add_bootloader`, `on_mkinitcpio`, etc.) make behavior extensible and are key for downstream customization.
