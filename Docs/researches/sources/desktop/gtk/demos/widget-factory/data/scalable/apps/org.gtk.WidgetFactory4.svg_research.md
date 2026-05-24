# Research: sources/desktop/gtk/demos/widget-factory/data/scalable/apps/org.gtk.WidgetFactory4.svg

Source group: `group-010406-5dd5fb0e733f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/demos/widget-factory/data/scalable/apps/org.gtk.WidgetFactory4.svg`

**Purpose**
- Scalable SVG app icon asset for `org.gtk.WidgetFactory4` (based on filename/path).
- Visually represents a GTK-style UI panel/list with header and controls.

**Important symbols / configuration**
- Root `<svg>`: `width="128"`, `height="128"`, `version="1.0"`.
- `<defs>` gradient IDs:
  - `a`: red-toned linear gradient (appears unused in this file body).
  - `b`: neutral gray gradient.
  - `c`: gradient used for background, references `b` via `xlink:href`, with `gradientUnits="userSpaceOnUse"` and transform `matrix(.25 0 0 .25 0 225)`.
- Main composition is a translated group: `<g transform="translate(0 -172)">`.
- Shape layers include rounded rectangles, separator lines, plus/check-like glyph strokes, and highlight/shadow overlays (`opacity=".3"`), with GNOME-like palette (`#3584e4`, `#1a5fb4`, `#f6f5f4`, `#deddda`).

**Dependencies**
- No external assets; fully self-contained vector.
- Depends on SVG renderer support for gradients, transforms, stroke properties, and `xlink:href` handling.

**Integration role**
- Located under `.../data/scalable/apps/`, so it likely serves as a theme/icon resource for the widget-factory demo app in icon lookup/install pipelines.

**Risks / maintenance concerns**
- `xlink:href` is legacy in newer SVG specs; some toolchains prefer plain `href`.
- Unused gradient definition (`id="a"`) may indicate dead data or leftover design artifact.
- Fine stroke details may lose clarity at very small rasterized sizes despite vector source.

**Study notes**
- Asset is built by layered primitives rather than complex paths, making manual edits feasible.
- Visual depth comes from subtle top/bottom shadow bands and stroke contrast rather than filters.
- Coordinate offset (`translate(0 -172)`) suggests exported artwork aligned from a larger absolute canvas space.

