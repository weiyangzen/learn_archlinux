# Research: sources/arch-packaging/packages/filesystem/archlinux-logo-text-dark.svg

## Purpose
Dark-background variant of Arch Linux wordmark + symbol in SVG format.

## Important symbols/config
- SVG vector paths sized to `viewBox="0 0 256 85.085"`.
- Uses white fills for text on dark backgrounds and blue brand elements (`#1793d1`).

## Dependencies
- Installed as `/usr/share/pixmaps/archlinux-logo-text-dark.svg`.
- Source provenance tied to `mklogos.sh` conversion workflow.

## Integration role
Brand asset for splash/login/about UIs needing dark-theme contrast.

## Risks
- Manual edits can desynchronize branding compared with generated upstream assets.

## Study notes
- Minified/scoured path-heavy SVG; intended as generated artifact, not hand-authored.
