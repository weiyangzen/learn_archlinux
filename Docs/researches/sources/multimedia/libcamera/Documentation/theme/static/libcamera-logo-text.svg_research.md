# Research: sources/multimedia/libcamera/Documentation/theme/static/libcamera-logo-text.svg

Source group: `group-025349-cdf32c32e149`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/Documentation/theme/static/libcamera-logo-text.svg`

- **Purpose**
  - Static branding asset for libcamera documentation theme: a rectangular gradient background plus a logo composition combining symbolic “ASCII-like” glyph art and the `libcamera` wordmark.

- **Important symbols / configuration**
  - `linearGradient` defs:
    - `libcamera-gradient` (`#4a9cd8` → `#4da5ce`)
    - `linearGradient843` references `#libcamera-gradient` via `xlink:href`, with `gradientTransform` and `gradientUnits="userSpaceOnUse"`.
  - Layer structure:
    - `layer2` (`background`) contains `rect824` filled by `url(#linearGradient843)` and thin dark stroke.
    - `layer1` (`LogoLayer`) contains two text groups converted to path outlines.
  - Logo text groups:
    - `text1432`: monospace-style symbolic glyphs (`aria-label` shows symbolic string), white fill.
    - `text1442`: `aria-label="libcamera"` wordmark, path outlines with mostly white fill; first glyph paths use partial opacity.

- **Dependencies**
  - Consumed as plain SVG by docs frontend (browser/SVG renderer).
  - Authored in Inkscape (namespaces and metadata present), but runtime does not require Inkscape.
  - Font families (`monospace`, `Nunito Sans`) appear in style metadata, but visible geometry is path-based, so rendering is effectively font-independent.

- **Integration role**
  - Lives under docs theme static assets, so it is part of documentation UI branding rather than libcamera runtime code.
  - Likely referenced by theme templates/CSS as a fixed-size logo image.

- **Risks**
  - Manual editing is error-prone due to dense path data and many editor-specific attributes.
  - Accessibility is minimal (`aria-label` exists on groups, but no explicit `<title>`/`<desc>` for richer assistive context).
  - Potential scaling/visual drift if gradient transform, viewBox, or stroke widths are modified without visual regression checks.

- **Study notes**
  - Prefer editing in Inkscape to preserve layer semantics and geometry consistency.
  - If optimizing/minifying SVG, verify IDs used by `url(#...)` / `xlink:href` are preserved.
  - Keep `viewBox` and outer dimensions aligned to avoid layout shifts where the logo is embedded.

