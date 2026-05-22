# Research: sources/arch-packaging/archiso/configs/releng/syslinux/archiso_pxe-linux.cfg

## Purpose
Defines PXE boot menu entries that load the Arch kernel/initramfs and fetch the live medium over three network transport modes: NBD, NFS, and HTTP.

## Important Symbols / Config
- Labels: `arch_nbd`, `arch_nfs`, `arch_http`.
- Kernel/initramfs path template for all entries:
  - `LINUX ::/%INSTALL_DIR%/boot/%ARCH%/vmlinuz-linux`
  - `INITRD ::/%INSTALL_DIR%/boot/%ARCH%/initramfs-linux.img`
- Transport-specific kernel args:
  - NBD: `archiso_nbd_srv=${pxeserver}` plus `archisosearchuuid=%ARCHISO_UUID%`.
  - NFS: `archiso_nfs_srv=${pxeserver}:/run/archiso/bootmnt`.
  - HTTP: `archiso_http_srv=http://${pxeserver}/`.
- Common args: `archisobasedir=%INSTALL_DIR%` and `cms_verify=y`.
- `SYSAPPEND 3`: appends PXE/network info from Syslinux to kernel cmdline.

## Dependencies
- Requires PXE-provided `${pxeserver}` and template substitution for `%INSTALL_DIR%`, `%ARCH%`, `%ARCHISO_UUID%`.
- Depends on kernel/initramfs files in ISO tree.
- Consumed via `INCLUDE` from `archiso_pxe.cfg`.

## Integration Role
Provides the actionable boot entries in the PXE menu branch selected by `syslinux.cfg` (`LABEL pxe` -> `CONFIG archiso_pxe.cfg`).

## Risks
- Network boot reliability depends on server exports/routes matching exact expected paths.
- `cms_verify=y` enforces signature verification; mismatched or unsigned payloads will fail boot.
- Incorrect template expansion (`%...%`) can break all menu targets.

## Study Notes
- NBD entry uniquely keeps `archisosearchuuid`; NFS/HTTP rely on remote transport paths instead.
- Help text identifies these as install/maintenance live medium paths, not installed-system boot.
