# Research: sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/testtheme/scalable/actions/svg-only.svg

Source group: `group-016131-3ab24b598acd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/testtheme/scalable/actions/svg-only.svg`

**Purpose**
- Test asset SVG placed under Qt’s `qicon` test theme (`scalable/actions`), intended to represent an icon that exists only as SVG (no raster sibling), so tests can validate scalable-theme/icon loading behavior.

**Important symbols / configuration**
- Root SVG size: `48px x 48px`.
- Large `<defs>` block with many reusable gradients:
  - Key IDs include `radialGradient3822`, `radialGradient5212`, `radialGradient4311`, `linearGradient4307`, etc.
- Drawing content is in `<g id="layer1">` with many `<path>` elements using:
  - `fill:url(#...)` / `stroke:url(#...)`
  - transform matrices and `sodipodi:type="arc"` paths.
- Metadata is preserved from Inkscape/Tango-era source:
  - namespaces (`inkscape`, `sodipodi`, `xlink`, RDF/DC/CC metadata)
  - creator/license/title tags.

**Dependencies**
- Depends on SVG parsing/rendering support in the Qt test runtime (QIcon SVG-capable path, typically via Qt SVG components/plugins in the test environment).
- Internal dependency graph is via `id` + `url(#id)` references between gradients and paths.

**Integration role**
- Functions as static fixture data for GUI/image icon tests, not executable logic.
- Specifically useful for verifying theme lookup and rendering of scalable-only icon entries in a freedesktop-like icon theme layout.

**Risks**
- Legacy editor metadata and verbose defs increase maintenance noise.
- Rendering can vary slightly across SVG engines/backends due to gradients/transforms/legacy attributes, which may cause fragile visual/pixel assertions.
- If tests rely on exact path IDs/styles, “cleanup” edits could unintentionally break expectations.

**Study notes**
- If investigating failures, focus on:
  - whether test environment has SVG support enabled,
  - icon theme resolution path to `scalable/actions/svg-only.svg`,
  - tolerance of image comparisons (if pixel-based).
- Treat this file as a canonical fixture; avoid reformatting/minifying unless all dependent tests are revalidated.

