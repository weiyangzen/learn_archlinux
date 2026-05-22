# Research: sources/arch-packaging/archiso/configs/releng/syslinux/archiso_sys.cfg

## Purpose
Composes the local BIOS Syslinux menu by combining common header/tail with BIOS-specific Linux entries and setting default/timeout behavior.

## Important Symbols / Config
- `INCLUDE archiso_head.cfg`
- `DEFAULT arch`: default selection aligns with standard BIOS install entry.
- `TIMEOUT 150`: Syslinux timeout ticks before auto-selecting default.
- `INCLUDE archiso_sys-linux.cfg`
- `INCLUDE archiso_tail.cfg`

## Dependencies
- Include fragments must exist and stay path-stable.
- Indirect dependency on everything referenced by includes (kernel/initramfs, COM32 utilities, splash image).

## Integration Role
Entry-point config for local system boot branch (`syslinux.cfg` -> `LABEL sys`). It centralizes boot-flow defaults while delegating menu bodies to split fragments.

## Risks
- Timeout semantics are Syslinux-specific; operator expectations may differ (ticks vs seconds).
- Default label drift (if `arch` removed/renamed upstream) would break auto-boot path.

## Study Notes
- Mirrors `archiso_pxe.cfg` structure, but adds local default and timeout policy.
