# Research: sources/arch-packaging/archiso/configs/releng/packages.x86_64

## Purpose
Declares the full x86_64 package manifest for the releng live ISO, covering installation, rescue, storage, network, firmware, virtualization, and console tooling.

## Important Symbols / Config
- Core install stack: `archinstall`, `arch-install-scripts`, `base`, `linux`, `mkinitcpio`, `mkinitcpio-archiso`.
- Firmware/microcode breadth: `amd-ucode`, `intel-ucode`, `linux-firmware`, `linux-firmware-marvell`, `sof-firmware`, `wireless-regdb`.
- Filesystem and recovery coverage: `btrfs-progs`, `xfsprogs`, `e2fsprogs`, `f2fs-tools`, `ntfs-3g`, `testdisk`, `ddrescue`, `partclone`, `fsarchiver`.
- Network and remote access: `iwd`, `wpa_supplicant`, `openssh`, `openvpn`, `openconnect`, `dnsmasq`, `tcpdump`, `nmap`.
- VM guest support: `open-vm-tools`, `qemu-guest-agent`, `virtualbox-guest-utils-nox`, `hyperv`.

## Dependencies
- Resolved through repos defined by profile pacman config (`core`, `extra` in this profile).
- Strong runtime coupling to kernel/initramfs workflow and boot modes from `profiledef.sh`.
- Broad transitive dependency surface across networking, crypto, storage, TPM, and terminal stacks.

## Integration Role
This is the primary package bill of materials for the live environment; it determines hardware compatibility, available troubleshooting tools, and installation experience.

## Risks
- Large manifest increases exposure to upstream package moves/splits/deprecations.
- Inclusion of many optional subsystems (e.g., niche filesystems/protocols) can increase image size and maintenance overhead.
- Security posture depends on timely updates across many network-facing utilities.

## Study Notes
- Packages are one-per-line with no comments, making diff review straightforward.
- For customization work, treat this file as capability policy: additions/removals directly alter ISO behavior and footprint.
