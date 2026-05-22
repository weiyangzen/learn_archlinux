# Research: sources/arch-packaging/archiso/configs/releng/syslinux/archiso_tail.cfg

## Purpose
Provides shared utility and exit actions appended to both PXE and BIOS menus: boot existing OS, memory test, hardware info, reboot, and power off.

## Important Symbols / Config
- `LABEL existing`: chainloads existing OS using `COM32 chain.c32` and `APPEND hd0 0`.
- `LABEL memtest`: launches `/boot/memtest86+/memtest`.
- `LABEL hdt`: runs hardware detection via `COM32 hdt.c32` with modalias/pciids data files.
- `LABEL reboot`: `COM32 reboot.c32`.
- `LABEL poweroff`: `COM32 poweroff.c32`.

## Dependencies
- COM32 modules: `chain.c32`, `hdt.c32`, `reboot.c32`, `poweroff.c32`.
- HDT data files: `hdt/modalias.gz`, `hdt/pciids.gz`.
- Memtest binary at `/boot/memtest86+/memtest`.
- Included by both `archiso_pxe.cfg` and `archiso_sys.cfg`.

## Integration Role
Acts as common tail fragment that extends install-medium menus with diagnostics and exit controls, reducing duplication between PXE and BIOS menu trees.

## Risks
- `APPEND hd0 0` assumes target disk/partition mapping; may fail or boot wrong target on complex systems.
- Utility modules and data files are external artifacts; packaging omissions break entries.
- Reboot/poweroff require firmware/APM support per help text.

## Study Notes
- This file is functionally shared infrastructure, not transport-specific.
- Upstream comments point to canonical docs for memtest and Syslinux HDT behavior.
