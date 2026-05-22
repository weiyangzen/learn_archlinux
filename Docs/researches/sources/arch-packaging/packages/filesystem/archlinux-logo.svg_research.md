# Research: sources/arch-packaging/packages/filesystem/archlinux-logo.svg

## Purpose
Primary icon-only Arch Linux logo in SVG.

## Important symbols/config
- `viewBox="0 0 256 256"`.
- Core paths filled with Arch blue `#1793d1`.

## Dependencies
- Installed to `/usr/share/pixmaps/archlinux-logo.svg`.
- Generated/normalized in `mklogos.sh` workflow.

## Integration role
Canonical scalable icon used by distro identification and UI branding.

## Risks
- Brand or geometry changes ripple into desktops/installers/docs that consume pixmap assets.

## Study notes
- Includes small trademark-like text glyph paths near bottom right.
