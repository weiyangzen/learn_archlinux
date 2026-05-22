# Research: sources/arch-packaging/archiso/configs/releng/efiboot/loader/entries/03-archiso-memtest86+x64.conf

## Purpose
Systemd-boot UEFI menu entry to launch Memtest86+ as a standalone EFI application (x64), separate from the Linux installer boot path.

## Important Symbols / Config
- `title Memtest86+`: Menu label for memory diagnostics.
- `sort-key 03`: Orders this option after install-medium entries.
- `efi /boot/memtest86+/memtest.efi`: Direct EFI binary target instead of Linux kernel/initramfs.
- `architecture x64`: Restricts entry applicability to x64 UEFI.

## Dependencies
- Memtest86+ EFI binary packaged at `/boot/memtest86+/memtest.efi` inside the ISO image.
- UEFI firmware compatibility with x64 target.
- Systemd-boot support for `efi` chainloading entries.

## Integration Role
Adds hardware-diagnostic capability to the releng boot menu, enabling pre-install RAM testing from the same ISO.

## Risks
- Missing or moved memtest EFI binary makes entry nonfunctional.
- Architecture mismatch can hide or fail this option on non-x64 targets.

## Study Notes
- Unlike entries 01/02, this file does not use Archiso placeholders because it boots an EFI executable directly.
- Sort key design indicates intended user flow: install options first, diagnostics after.
