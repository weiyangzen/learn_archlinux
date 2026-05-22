# Research: sources/arch-packaging/aurweb/static/images/pin.svg

## Purpose
Readable pin icon variant used in UI state indicators.

## Important symbols/config
- Simple SVG wrapper with one `<path>` element.
- Size and viewport fixed at 8x8.
- Style token: `fill:#3366aa;fill-opacity:1`.

## Dependencies
- Browser path rendering.
- Pairing dependency with `unpin.svg` for opposite state visualization.

## Integration role
Canonical readable form of pin symbol; likely source for minified derivative.

## Risks
- No metadata/versioning markers; historical source-of-truth can be ambiguous if both variants are edited.
- Hardcoded fill value reduces style system reusability.

## Study notes
This file is effectively pretty-printed compared to `pin.min.svg`; geometry is identical.
