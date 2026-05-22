# Research: sources/arch-packaging/mkinitcpio/install/udev

- Purpose: Adds udev daemon/tooling for dynamic device discovery and module loading in classic initramfs mode.
- Important symbols/config: Installs templated `@UDEVD_PATH@`, `udevadm`, `ata_id`, `scsi_id`, `libkmod.so.2`; optional templated `@TMPFILES_PATH@`; includes core storage rules (`50-udev-default`, `60-persistent-storage`, `64-btrfs`, `80-drivers`); copies `hwdb.bin` from `/usr/lib/udev` or `/etc/udev`; installs runscript.
- Dependencies: udev/systemd-udevd binaries, kmod library, udev rule and hwdb assets.
- Integration role: Device-event backbone for most non-systemd hooks (`block`, `mdadm_udev`, `lvm2`, `encrypt`).
- Risks: Template substitution errors can break daemon path; missing hwdb is tolerable but may reduce device metadata behavior.
- Study notes: Help text marks this as near-essential unless using the `systemd` hook.
