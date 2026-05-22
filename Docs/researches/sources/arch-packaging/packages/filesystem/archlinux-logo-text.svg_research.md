# Research: sources/arch-packaging/packages/filesystem/archlinux-logo-text.svg

## Purpose
Light-background/default Arch Linux wordmark + symbol SVG.

## Important symbols/config
- `viewBox="0 0 256 85.085"`.
- Dark gray text (`#4d4d4d`) with blue symbol details (`#1793d1`).

## Dependencies
- Installed as `/usr/share/pixmaps/archlinux-logo-text.svg`.
- Generated from upstream web assets via `mklogos.sh` pipeline.

## Integration role
General branding image used where logo+text is needed on light surfaces.

## Risks
- Asset drift from official logos can introduce branding inconsistency.

## Study notes
- Structurally near-identical to dark variant; differs mainly in text/icon small accent colors.
