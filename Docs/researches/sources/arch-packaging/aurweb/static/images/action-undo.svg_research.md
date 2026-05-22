# Research: sources/arch-packaging/aurweb/static/images/action-undo.svg

## Purpose
Source-form (readable) 8x8 undo icon with metadata retained.

## Important symbols/config
- Namespaces include `dc`, `cc`, `rdf`; contains RDF metadata block.
- `viewBox="0 0 8 8"`, size 8x8 px.
- One path: `style="fill:#3366aa;fill-opacity:1"`, `transform="translate(0 1)"`.

## Dependencies
- SVG metadata conventions from authoring/export tooling.
- Visual consistency dependency with other blue action icons.

## Integration role
Acts as editable canonical version corresponding to `action-undo.min.svg` for development and asset regeneration.

## Risks
- Extra metadata increases size for runtime use if served directly.
- Manual edits can desync from minified file.

## Study notes
Prefer this file for human editing and shape inspection; compare with minified output before release.
