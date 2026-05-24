# Research: sources/desktop/qtbase/tests/manual/iconbrowser/themes/light/svgs/heart.svg

Source group: `group-017201-05af55426866`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/iconbrowser/themes/light/svgs/heart.svg`

**Purpose**
- Vector asset used by Qt `iconbrowser` manual test theme (`light`) to represent a heart icon.
- Serves as sample themed icon content rather than executable logic.

**Important Symbols / Configuration**
- Root `<svg>` uses `viewBox="100 200 550 500"` with point-sized `width/height` (`595.27559pt`, `841.88976pt`), indicating legacy authoring/export settings.
- Main geometry is in two `<path>` elements:
  - `id="path7"`: primary heart shape, green fill `#00e600`, black stroke (`stroke-width:18.700001`).
  - `id="path220"`: highlight overlay, semi-transparent light gray (`fill-opacity:0.64556962`), no stroke.
- Metadata includes Inkscape/Sodipodi namespaces and RDF licensing/attribution block.

**Dependencies**
- No code dependencies; depends on SVG rendering support in Qt/iconbrowser pipeline.
- Includes editor-specific namespaces (`inkscape`, `sodipodi`) that are non-functional for runtime rendering but preserved in source.

**Integration Role**
- Lives under theme asset path: `tests/manual/iconbrowser/themes/light/svgs/`, so it likely maps to an icon name consumed by the manual icon browser when loading the light theme.
- Contributes visual test coverage for SVG parsing, styling (fill/stroke/opacity), and theming behavior.

**Risks**
- Legacy SVG metadata/noise can increase file size and reduce readability.
- Hardcoded green fill may not align with dynamic theme coloring if recoloring is expected.
- Very thick stroke and non-origin viewBox may render unexpectedly at tiny icon sizes.
- If tooling strips namespaces/metadata aggressively, attribution/license info could be lost.

**Study Notes**
- Verify how iconbrowser resolves this file name to logical icon IDs (not shown in this snippet).
- Check whether Qt test expects static colors or supports palette-driven recolor.
- If optimizing assets, test visually after simplifying path/metadata to avoid regression in manual test screenshots.

