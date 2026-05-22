# Research: sources/arch-packaging/archiso/configs/baseline/syslinux/syslinux-linux.cfg

## Purpose
Defines the `arch` Syslinux boot menu entry for BIOS boot in the Archiso baseline profile, including kernel, initramfs, and kernel command line.

## Important Symbols / Config
- `LABEL arch`: Internal identifier for the boot entry.
- `MENU LABEL Arch Linux (%ARCH%, BIOS)`: User-facing menu text with architecture placeholder expansion.
- `LINUX /%INSTALL_DIR%/boot/%ARCH%/vmlinuz-linux`: Kernel path template resolved during ISO build/runtime.
- `INITRD /%INSTALL_DIR%/boot/%ARCH%/initramfs-linux.img`: Initramfs path template.
- `APPEND archisobasedir=%INSTALL_DIR% archisosearchuuid=%ARCHISO_UUID%`: Critical boot parameters for locating Archiso runtime files by directory and ISO UUID.

## Dependencies
- Syslinux parser/bootloader behavior for `LABEL`, `LINUX`, `INITRD`, `APPEND`.
- Archiso variable substitution for `%ARCH%`, `%INSTALL_DIR%`, `%ARCHISO_UUID%`.
- Presence of matching kernel/initramfs artifacts in the ISO filesystem.

## Integration Role
Included by top-level `syslinux.cfg` and provides the default Arch Linux boot target used when BIOS users boot the baseline Archiso image.

## Risks
- Wrong `%INSTALL_DIR%` or UUID substitution can break root filesystem discovery at boot.
- Kernel/initramfs path drift (renaming packaging outputs) will cause immediate boot failure.
- Entry is single-purpose; no fallback parameters are provided in this file.

## Study Notes
This file is intentionally minimal and focuses only on the standard Linux boot path. Most behavior comes from Archiso parameter semantics rather than Syslinux menu complexity.
