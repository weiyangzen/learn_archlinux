# Research: sources/arch-packaging/mkinitcpio/install/mdadm_udev

- Purpose: Adds mdraid modules/tools and udev rules for incremental RAID assembly in initramfs.
- Important symbols/config: Adds checked `dm-` and `drivers/md/*` modules; conditionally includes `/etc/mdadm.conf` when `ARRAY` entries exist; ships RAID udev rules; includes `mdmon`; if systemd helper exists, also adds `mdmon@.service` and last-resort degraded-array units.
- Dependencies: mdadm toolchain, md udev rules, optional systemd unit resolver.
- Integration role: RAID discovery/assembly hook that explicitly depends on udev runtime behavior.
- Risks: Help notes it will not work without `udev`; custom mdadm config may lock image behavior to host-specific array metadata.
- Study notes: Clear example of cross-mode compatibility (systemd-aware without being systemd-only).
