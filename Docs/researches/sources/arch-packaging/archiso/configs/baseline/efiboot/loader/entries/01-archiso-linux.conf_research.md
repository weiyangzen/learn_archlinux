# Research: sources/arch-packaging/archiso/configs/baseline/efiboot/loader/entries/01-archiso-linux.conf

## Purpose
This file defines a `systemd-boot` UEFI boot menu entry for the ArchISO baseline profile. It provides the kernel path, initramfs path, and kernel command line used to boot the live ISO environment.

## Important Symbols / Config
- `title   Arch Linux (%ARCH%, UEFI)`
  - Boot menu label shown in the UEFI loader menu.
  - `%ARCH%` is a template token substituted during image build.
- `linux   /%INSTALL_DIR%/boot/%ARCH%/vmlinuz-linux`
  - Kernel image path inside the ISO filesystem.
  - Depends on `%INSTALL_DIR%` and `%ARCH%` template substitution.
- `initrd  /%INSTALL_DIR%/boot/%ARCH%/initramfs-linux.img`
  - Initial RAM disk path paired with the above kernel.
- `options archisobasedir=%INSTALL_DIR% archisosearchuuid=%ARCHISO_UUID%`
  - `archisobasedir` tells init hooks where the ISO runtime tree is rooted.
  - `archisosearchuuid` constrains media discovery to the expected ISO UUID.
  - `%ARCHISO_UUID%` must be injected consistently with actual image metadata.

## Dependencies
- Boot loader parser: `systemd-boot`/Boot Loader Specification entry format.
- Build-time token substitution pipeline for `%ARCH%`, `%INSTALL_DIR%`, `%ARCHISO_UUID%`.
- Runtime boot artifacts at the declared paths:
  - `vmlinuz-linux`
  - `initramfs-linux.img`
- ArchISO init logic that consumes `archisobasedir` and `archisosearchuuid` kernel parameters.

## Integration Role
- Lives under `efiboot/loader/entries/`, indicating direct inclusion in the generated EFI System Partition layout.
- Works with sibling boot entries (if present) to form boot menu variants.
- Connects image build outputs (kernel/initramfs placement and UUID assignment) to live boot runtime behavior.

## Risks
- Token substitution failure would leave literal placeholders, causing boot failure.
- Mismatch between `%ARCHISO_UUID%` and actual media UUID can prevent ISO discovery at boot.
- Path drift (changed kernel/initramfs naming or location) will break entry resolution.
- Since this is a baseline profile file, local customizations may be overwritten by upstream profile updates if not tracked.

## Study Notes
- File is small (208 bytes), ASCII text, and fully declarative.
- No fallback initramfs entry is defined here; resiliency depends on other menu entries or build defaults.
- Useful verification path after image build:
  1. Check substituted entry in built EFI tree.
  2. Confirm UUID in boot args matches ISO metadata.
  3. Boot-test in UEFI VM to validate media detection.
