# Research: sources/arch-packaging/aurweb/static/images/x.svg

## Purpose
Readable source SVG of the close/delete icon.

## Important symbols/config
- 8x8 canvas with RDF/CC/DC metadata and empty `<defs>`.
- One path (`id="path4"`) with `fill:#3366aa;fill-opacity:1`.
- Geometry draws symmetrical crossed strokes for an "X" symbol.

## Dependencies
- Authoring/export metadata conventions from SVG tooling.
- Runtime browser support for vector path rendering.

## Integration role
Canonical editable variant corresponding to the compressed `x.min.svg` served in lightweight contexts.

## Risks
- Metadata bloat if this version is served directly.
- No explicit version pinning between minified and source variants.

## Study notes
Best reference for maintainers auditing icon shape and color tokens.
