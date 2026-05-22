# Research: sources/arch-packaging/archiso/configs/releng/efiboot/loader/entries/01-archiso-linux.conf

## Purpose
Systemd-boot entry for the default Arch ISO UEFI boot path. It defines the standard installer kernel/initramfs and core Archiso discovery parameters.

## Important Symbols / Config
- `title`: Human-facing boot menu label for the regular install medium.
- `sort-key 01`: Controls menu ordering so this entry appears first.
- `linux /%INSTALL_DIR%/boot/%ARCH%/vmlinuz-linux`: Kernel path using Archiso template placeholders.
- `initrd /%INSTALL_DIR%/boot/%ARCH%/initramfs-linux.img`: Initramfs path matching the kernel.
- `options archisobasedir=%INSTALL_DIR% archisosearchuuid=%ARCHISO_UUID%`: Critical runtime arguments telling Archiso where to locate the live filesystem by install dir and ISO UUID.

## Dependencies
- Systemd-boot loader entry parsing.
- Build-time substitution or runtime convention for `%ARCH%`, `%INSTALL_DIR%`, `%ARCHISO_UUID%`.
- Presence of kernel/initramfs artifacts at the referenced paths.

## Integration Role
Part of `archiso/configs/releng/efiboot/loader/entries`, contributing the baseline UEFI boot option used by official-style releng ISO images.

## Risks
- Placeholder mismatch or missing substitution breaks boot.
- Wrong `archisosearchuuid` prevents finding the ISO root.
- Path drift in boot artifacts causes immediate boot failure.

## Study Notes
- This is the control entry that other variants (such as accessibility mode) extend by adjusting `options`.
- `sort-key` sequencing is coordinated with sibling entry files.
