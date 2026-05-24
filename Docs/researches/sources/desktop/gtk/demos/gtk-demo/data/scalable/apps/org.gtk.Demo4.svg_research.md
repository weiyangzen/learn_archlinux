# Research: sources/desktop/gtk/demos/gtk-demo/data/scalable/apps/org.gtk.Demo4.svg

Source group: `group-010385-e9a9e86b0d06`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/demos/gtk-demo/data/scalable/apps/org.gtk.Demo4.svg`

**Purpose**
- Vector icon asset for `org.gtk.Demo4` (from filename/path), intended for scalable app/demo presentation.
- Draws a faceted hexagon-like badge with layered gradients and a white inner border.

**Important Symbols / Configuration**
- Root `<svg>`: `width="128"`, `height="128"`, `version="1.0"`, namespaces for SVG + `xlink`.
- Gradient definitions in `<defs>`:
  - Base gradients: `a`, `b`, `c`, `d`, `e`, `f`.
  - Referencing gradients: `g` (`xlink:href="#d"`), `h` (`#e` radial), `i` (`#f` radial).
- Main geometry:
  - 1 outer transformed path filled by `url(#g)`.
  - 1 white inset path.
  - 1 top-face path (`fill="#98c1f1"`).
  - 2 side/bottom paths using `url(#h)` and `url(#i)` with `translate(0 -172)` transforms.

**Dependencies**
- Any SVG-capable renderer (GTK icon/theme loading path implied by location).
- Correct handling of:
  - `xlink:href` gradient references.
  - `linearGradient`/`radialGradient` with `gradientUnits="userSpaceOnUse"`.
  - Matrix and translate transforms.

**Integration Role**
- Static design-time asset; no runtime logic.
- Likely consumed by icon lookup in GTK demo packaging/install under scalable app icons.

**Risks**
- Uses `xlink:href` (legacy style); some toolchains prefer plain `href`.
- Fixed `128x128` root size may need viewBox-based normalization in stricter pipelines.
- Multiple transforms + user-space gradients can render slightly differently across rasterizers.
- Minified single-line XML is harder to diff/maintain manually.

**Study Notes**
- Visual depth is produced mainly by gradient pairing (`h` warm/yellow-green, `i` orange-red) plus white inset border.
- The shape is symmetric and built from a small number of paths; easy candidate for controlled recoloring by editing gradient stops only.
- For modernization, a low-risk cleanup would be adding/confirming `viewBox` and migrating `xlink:href` usage if required by downstream tooling.

