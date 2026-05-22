# Research: sources/arch-packaging/aurweb/static/images/action-undo.min.svg

## Purpose
Minified 8x8 "undo" action icon for compact frontend delivery.

## Important symbols/config
- Root SVG: `viewBox="0 0 8 8"`, `width="8"`, `height="8"`.
- Single `<path>` with `fill="#36a"` and `transform="translate(0 1)"`.
- Path geometry renders curved arrow returning left/up.

## Dependencies
- Browser SVG rendering support.
- Color aligns with `#3366aa` theme used by sibling icons.

## Integration role
Likely used in interactive controls where an undo/revert action is shown; minified variant favors payload size.

## Risks
- Minified and non-minified variants can diverge if manually edited independently.
- Hardcoded fill color limits theme flexibility.

## Study notes
Geometry matches `action-undo.svg` content semantically; this is distribution-optimized form.
