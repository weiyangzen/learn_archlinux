# Research: sources/arch-packaging/archiso/configs/releng/syslinux/archiso_pxe.cfg

## Purpose
Composes the full PXE Syslinux menu by including a common header, PXE Linux entries, and a shared tail utility section.

## Important Symbols / Config
- `INCLUDE archiso_head.cfg`
- `INCLUDE archiso_pxe-linux.cfg`
- `INCLUDE archiso_tail.cfg`

## Dependencies
- Inclusion order assumes all three include targets are present in the same directory.
- Indirectly depends on modules/assets referenced by included files (`vesamenu.c32`, kernel/initramfs, utility COM32 modules, `splash.png`).

## Integration Role
Acts as orchestrator config for PXE mode. Reached from top-level selector (`syslinux.cfg` -> `LABEL pxe`).

## Risks
- Minimal wrapper: any include filename drift or missing file causes boot menu failure.
- Behavior is highly coupled to included configs; this file has no local fallback/defaults.

## Study Notes
- This file is intentionally tiny and declarative; real logic is distributed to include fragments.
