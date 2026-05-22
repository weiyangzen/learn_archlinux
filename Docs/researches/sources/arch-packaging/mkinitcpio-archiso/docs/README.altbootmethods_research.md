# Research: sources/arch-packaging/mkinitcpio-archiso/docs/README.altbootmethods

## Purpose
This document explains alternative boot paths for Arch ISO media in `configs/releng`: booting an ISO via GRUB loopback, via SYSLINUX memdisk, and via PXE/network multi-stage boot.

## Important Symbols / Config
- ISO naming convention: `archlinux-<YYYY>.<MM>.<DD>-x86_64.iso`.
- Loopback GRUB entry fields:
  - `isofile`, `loopback loop (hd<D>,<P>)$isofile`
  - kernel args: `img_label=<TARGET-FS-LABEL> img_loop=$isofile`
  - initramfs: `/arch/boot/x86_64/archiso.img`
- Memdisk boot fields:
  - `LINUX memdisk`, `INITRD /<TARGET-PATH>/archlinux-...iso`, `APPEND iso`
- PXE first-stage options shown with `dnsmasq`:
  - TFTP path and boot file (`lpxelinux.0`)
  - DHCP option 209/210 values for config/path handoff
  - HTTP boot URL option for firmware/iPXE that supports it
- PXE second-stage serving options:
  - HTTP (`darkhttpd /run/archiso/bootmnt`)
  - NFS (`/etc/exports` + `nfs-server.service`)
  - NBD (`nbd-server.conf` export from ISO label block device)

## Dependencies
- Bootloaders/firmware: GRUB2, SYSLINUX MEMDISK, PXE NIC firmware (TFTP; optionally HTTP/DNS).
- Services/tools in examples: `dnsmasq`, `darkhttpd`, `nfs-server`, `nbd-server`.
- Archiso runtime layout assumptions: `/run/archiso/bootmnt` and `/arch/...` tree.

## Integration Role
- Serves as operator guidance for non-default live-media boot deployment.
- Bridges first-stage kernel/initramfs delivery and second-stage rootfs artifact delivery.
- Aligns with boot parameters documented separately (`README.bootparams`) through values like `img_label`/`img_loop` and netboot transport choices.

## Risks / Gotchas
- Placeholder values (`<D>`, `<P>`, labels, IPs) must be exact; wrong values yield boot failure.
- DHCP option 209/210 path formatting and slash conventions are strict.
- HTTP PXE method is firmware-dependent; not universally supported.
- NBD example uses a specific label (`ARCH_201703`) and must be updated per ISO build.
- Security posture is minimal in examples (open DHCP/NFS/HTTP exposure), suitable for controlled networks only.

## Study Notes
- Treat PXE flow as two independent contracts: bootloader handoff, then SquashFS/content transport.
- For reproducible ops, template the shown `dnsmasq` and transport server configs per environment.
- Cross-reference this file with kernel parameter docs to validate runtime discovery behavior.
