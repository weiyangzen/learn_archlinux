# Research: sources/arch-packaging/archiso/configs/releng/syslinux/archiso_head.cfg

## Purpose
Defines the shared Syslinux/vesamenu header used by Arch ISO menus (both PXE and local BIOS variants): serial console, UI module, title/background, menu geometry, color scheme, and immediate menu behavior.

## Important Symbols / Config
- `SERIAL 0 115200`: enables serial console output on COM1 at 115200 baud.
- `UI vesamenu.c32`: uses graphical Syslinux menu module.
- `MENU TITLE Arch Linux`, `MENU BACKGROUND splash.png`: top-level branding and background asset.
- Layout controls: `MENU WIDTH`, `MENU MARGIN`, `MENU ROWS`, `MENU VSHIFT`, `MENU *ROW` values tune menu placement/help line placement.
- Color controls: `MENU COLOR ...` entries define foreground/background and alpha blending for menu states.
- `MENU CLEAR`, `MENU IMMEDIATE`: clear prior state and enter menu immediately.

## Dependencies
- Runtime module: `vesamenu.c32`.
- Asset: `splash.png` in same syslinux config bundle.
- Included by: `archiso_pxe.cfg` and `archiso_sys.cfg`.

## Integration Role
Acts as common prelude so both boot entry collections (`archiso_pxe-linux.cfg`, `archiso_sys-linux.cfg`) share a consistent visual/menu environment.

## Risks
- Hard dependency on `vesamenu.c32` and background image presence.
- Serial setting may not match all firmware/serial environments.
- Aggressive `MENU IMMEDIATE` behavior can reduce time for auto-detection prompts in custom derivatives.

## Study Notes
- This file contains no boot entries; it is pure menu scaffolding.
- The wiki comment links Syslinux Comboot menu behavior and is likely upstream reference for tuning UI fields.
