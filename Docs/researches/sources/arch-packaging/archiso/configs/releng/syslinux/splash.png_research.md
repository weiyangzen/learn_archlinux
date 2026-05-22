# Research: sources/arch-packaging/archiso/configs/releng/syslinux/splash.png

## Purpose
Binary background image used by Syslinux VESA menu screens for Arch ISO boot UX branding.

## Metadata / Provenance
- Path: `sources/arch-packaging/archiso/configs/releng/syslinux/splash.png`
- Size: `45400` bytes
- Type: `PNG image data, 640 x 480, 8-bit/color RGBA, non-interlaced`
- Discovery method: local `file` inspection in this workspace.

## Surrounding Context
- Referenced directly in `archiso_head.cfg` via `MENU BACKGROUND splash.png`.
- Shared across both PXE and BIOS menu compositions because both include `archiso_head.cfg`.

## Dependencies
- Requires `UI vesamenu.c32`-style menu renderer support for background display.
- Must remain co-located with Syslinux config files unless path references are changed.

## Risks
- Missing or corrupted image degrades UI and can produce fallback/plain menu visuals.
- Resolution/color format assumptions may render differently on older BIOS/VESA implementations.

## Study Notes
- Treated as non-text asset; no pixel/content audit performed here beyond metadata and integration references.
