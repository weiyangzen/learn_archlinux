# Research: sources/arch-packaging/mkinitcpio/install/lvm2

- Purpose: Enables activation of LVM2 logical volumes during initramfs boot.
- Important symbols/config: Adds many DM/RAID modules; includes `pdata_tools` and all symlinks resolving to it; adds core DM udev rules plus systemd/non-systemd specific `69-dm-lvm.rules`; injects filtered `/etc/lvm/lvm.conf` with `monitoring = 0`.
- Dependencies: LVM/device-mapper stack, thin-provisioning tools, `/etc/lvm/lvm.conf`, udev rule files.
- Integration role: Storage-mapper hook that bridges kernel modules, udev events, and LVM userland metadata.
- Risks: Requires valid host LVM config at build time; custom filtering of `lvm.conf` could drop commented context and unexpected options.
- Study notes: Demonstrates compatibility branching via `declare -F add_systemd_unit`.
