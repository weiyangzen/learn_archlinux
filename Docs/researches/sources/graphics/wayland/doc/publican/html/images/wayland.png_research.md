# Research: sources/graphics/wayland/doc/publican/html/images/wayland.png

Source group: `group-022257-c7afbef116f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland/doc/publican/html/images/icon.svg`
- **Purpose**: Vector icon asset used in generated Publican HTML docs.
- **Important symbols/config**:
  - Root `<svg>` is `32x32`.
  - `<defs>` defines `linearGradient2381` and `linearGradient2371` (second references first via `xlink:href`).
  - Main artwork is a transformed `<g id="g5089">` containing multiple `path`/`rect` elements with hardcoded fills/strokes.
- **Dependencies**:
  - SVG/XML namespaces (`xmlns`, `xmlns:svg`, `xmlns:xlink`).
  - Internal gradient ID references (`fill:url(#linearGradient2371)`).
- **Integration role**: Installed alongside other image assets into `.../html/images` by Meson, then referenced by generated HTML pages/theme.
- **Risks**:
  - Legacy-style SVG IDs/transforms and fixed size may be harder to theme/scale.
  - Internal ID coupling means refactors can break gradient fills.
- **Study notes**:
  - Check where this icon is referenced in templates/CSS.
  - Validate rendering in modern browsers and at HiDPI scales.

### `sources/graphics/wayland/doc/publican/html/images/meson.build`
- **Purpose**: Build/install rule for documentation image assets.
- **Important symbols/config**:
  - Iterates `files(['icon.svg', 'wayland.png'])`.
  - Uses `fs.name(src)` and `fs.copyfile(...)`.
  - Appends copied outputs to `publican_inputs`.
  - Installs to `publican_install_prefix + '/html/images'`.
- **Dependencies**:
  - Meson `fs` module (`name`, `copyfile`).
  - External variables: `publican_inputs`, `publican_install_prefix`.
- **Integration role**: Bridges source assets into the doc build/install pipeline so Publican HTML output has required images.
- **Risks**:
  - Missing/renamed assets break install step.
  - Relies on upstream definition/type of `publican_inputs` and install prefix.
- **Study notes**:
  - Confirm `publican_inputs` is consumed by higher-level doc targets.
  - Check whether additional images are referenced but not listed here.

### `sources/graphics/wayland/doc/publican/html/images/wayland.png`
- **Purpose**: Raster image asset for Publican HTML docs.
- **Important symbols/config** (from binary header text):
  - PNG format, `IHDR` present.
  - Appears to be RGBA (`bit depth 8`, `color type 6`).
  - `Software` text chunk indicates Inkscape origin.
- **Dependencies**:
  - Binary asset only; depends on browser PNG support.
- **Integration role**: Installed with `icon.svg` via Meson and used by generated documentation pages.
- **Risks**:
  - Raster-only asset can look soft when scaled.
  - Binary blobs are hard to diff/review in code history.
- **Study notes**:
  - Identify exact usage points (HTML/CSS) and displayed dimensions.
  - Consider keeping/editing a source vector (if available) for maintainability.

