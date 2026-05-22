# Research: sources/arch-packaging/archiso/configs/releng/syslinux/syslinux.cfg

## Purpose
Top-level Syslinux dispatcher that selects between PXE-mode and local-system menu configurations using `whichsys.c32`.

## Important Symbols / Config
- `DEFAULT select`: boots into selector logic label.
- `LABEL select`:
  - `COM32 whichsys.c32`
  - `APPEND -pxe- pxe -sys- sys -iso- sys`
- `LABEL pxe` -> `CONFIG archiso_pxe.cfg`
- `LABEL sys` -> `CONFIG archiso_sys.cfg`

## Dependencies
- Requires `whichsys.c32` module.
- Depends on subordinate configs `archiso_pxe.cfg` and `archiso_sys.cfg`.

## Integration Role
Root control node for boot-flow routing. It chooses the appropriate composed menu tree based on environment/mode and then hands off via `CONFIG`.

## Risks
- If `whichsys.c32` is absent, selector path breaks at first step.
- Mapping `-iso-` to `sys` is intentional but could be surprising for custom media expectations.
- Any rename of target labels/config files must be reflected here.

## Study Notes
- This file contains no kernel boot entries directly; it is purely decision/handoff logic.
