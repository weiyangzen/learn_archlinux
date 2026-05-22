# Research: sources/arch-packaging/packages/filesystem/mklogos.sh

## Purpose
Asset regeneration script for Arch logo SVG/PNG files from pinned upstream web assets.

## Important symbols/config
- `baseurl` pinned to specific `archweb` commit path.
- `mklogo()` downloads, converts with `rsvg-convert`, optimizes via `scour`.
- Runs three logo variants in background, waits, then creates optimized PNG via `optipng`.

## Dependencies
- External tools: `wget`, `rsvg-convert`, `scour`, `optipng`.
- Network access to GitHub raw content when regenerating.

## Integration role
Defines reproducible-ish workflow for maintaining packaged brand assets.

## Risks
- Upstream asset URL/commit changes can break regeneration.
- Tool version differences may alter output bytes and checksums.

## Study notes
- Package ships generated outputs; script is maintainer utility, not runtime component.
