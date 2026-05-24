# Research: sources/gaming/wine/dlls/shell32/resources/window.svg

Source group: `group-019462-39c56207d3ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shell32/resources/window.ico`

- **Purpose**: Compiled multi-resolution Windows icon resource for the “window/new window” asset used by `shell32` resource loading.
- **Important symbols/configuration**:
  - Standard ICO container (`ICONDIR` + multiple image entries).
  - Contains multiple sizes and bit depths (visible from header/directory patterns), including high-res image data and lower-depth variants.
  - Embedded PNG chunk appears inside one icon image (typical for 256x256 entry in modern `.ico` files).
  - Embedded metadata strings show authoring/export timestamps around **2018-08-17** for at least one embedded raster chunk.
- **Dependencies**:
  - Windows ICO format readers/writers (Wine resource pipeline, Windows-compatible icon decoders).
  - Raster payload formats inside ICO entries (BMP-style DIB and PNG-compressed frames).
- **Integration role**:
  - Runtime-consumed binary asset; likely referenced by resource scripts/build system rather than code symbols directly.
  - Acts as the final distributable icon artifact, not the editable source.
- **Risks**:
  - Binary-only diffs are hard to review and regressions are easy to miss.
  - Variant mismatch risk across sizes/depths (a small-size frame can drift visually from the main design).
  - Corruption risk if edited with non-ICO-aware tools.
- **Study notes**:
  - Treat as generated/output asset; prefer editing upstream SVG/source and regenerating.
  - When auditing changes, verify all icon frames (size + bit depth), not just the largest frame.

### `sources/gaming/wine/dlls/shell32/resources/window.svg`

- **Purpose**: Editable master artwork for the window icon family, including layout for multiple target icon sizes and color-depth variants.
- **Important symbols/configuration**:
  - Root canvas: `width="632" height="272"`.
  - Metadata declares **CC0/public-domain dedication**, source attribution, creator/contributor fields.
  - Reusable paint definitions in `<defs>`: `linearGradient*`, `radialGradient*` (e.g., `linearGradient2267`, `linearGradient2264`).
  - Size target markers via IDs: `icon:256-32`, `icon:48-32`, `icon:32-32`, plus embedded raster alternatives like `icon:48-8`, `icon:48-4`, `icon:32-8`, `icon:32-4`, `icon:16-*`.
  - Several `<image>` nodes embed base64 PNGs for indexed/limited-color variants.
- **Dependencies**:
  - SVG renderer/editor with `xlink:href` support (legacy SVG namespace usage).
  - Asset generation tooling that maps ID-tagged regions to ICO frames.
  - Embedded PNG decoding for in-file raster snippets.
- **Integration role**:
  - Primary maintainable source for icon design and per-size composition.
  - Likely upstream input used to produce `window.ico` (and/or per-size PNG intermediates).
- **Risks**:
  - High duplication of gradient definitions/mini-compositions increases maintenance error risk.
  - Mixed vector + embedded raster can create inconsistent output between sizes.
  - `xlink:href` is legacy in SVG2; future tooling compatibility can vary.
- **Study notes**:
  - The `icon:*` IDs are key anchors for export automation; preserve them when editing.
  - If visual changes are needed, update vector base plus all embedded low-color variants or regenerate those systematically.


