# Research: sources/arch-packaging/aurweb/static/images/pencil.svg

## Purpose
Readable source SVG for the pencil/edit icon, including authoring metadata.

## Important symbols/config
- 8x8 canvas: `width="8"`, `height="8"`, `viewBox="0 0 8 8"`.
- Includes Inkscape and Sodipodi namespaces plus `sodipodi:namedview` editor state.
- Primary geometry in one path with `style="fill:#3366aa;fill-opacity:1"`.

## Dependencies
- Inkscape-origin metadata suggests design workflow dependency for future edits.
- Runtime only depends on SVG path rendering.

## Integration role
Canonical editable counterpart to `pencil.min.svg`; supports icon maintenance and regeneration.

## Risks
- Embedded editor metadata is noisy for code review and larger than runtime needs.
- If directly served, unnecessary metadata slightly increases transfer size.

## Study notes
Use this file to modify geometry safely; minification step should preserve final path and color.
