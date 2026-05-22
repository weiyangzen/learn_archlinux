# Research: sources/arch-packaging/packages/filesystem/archlinux-logo.png

## Purpose
Raster Arch Linux logo icon for software expecting PNG pixmap assets.

## Metadata/provenance
- Path: `sources/arch-packaging/packages/filesystem/archlinux-logo.png`
- Size: `3813` bytes
- Type: `PNG image data, 256 x 256, 8-bit colormap, non-interlaced`
- SHA-256: `3f48779141b68a81e07fee710a42025d4f67b16240295aa4cf148a7ba99cab3c`

## Dependencies
- Installed by `PKGBUILD` to `/usr/share/pixmaps/archlinux-logo.png`.
- Produced by `mklogos.sh` from SVG plus `rsvg-convert` and `optipng`.

## Integration role
Fallback/compatibility logo for environments without SVG rendering.

## Risks
- Binary asset cannot be diff-reviewed as richly as SVG; provenance/scripted regeneration is important.

## Study notes
- Hash matches package manifest in `.SRCINFO`/`PKGBUILD`.
