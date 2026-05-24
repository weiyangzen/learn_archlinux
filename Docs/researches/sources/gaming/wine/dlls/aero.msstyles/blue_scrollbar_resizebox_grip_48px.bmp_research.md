# Research: sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_resizebox_grip_48px.bmp

Source group: `group-018452-76dfee0951c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_resizebox_grip_40px.bmp`
- **Purpose**: Compiled raster asset for Aero-style scrollbar resize-box grip at the 40px size variant.
- **Important symbols/config**:
  - BMP signature `BM`.
  - DIB header appears to be extended (`124`-byte style) with **32-bit** pixels and `BI_BITFIELDS`-style channel masks.
  - `BGRs` colorspace tag is present (sRGB-style metadata).
  - File content is mostly zeroed/transparent bytes with sparse non-zero regions, consistent with a small grip motif on transparent background.
- **Dependencies**: Consumed by Wine theme/style resource loading for `aero.msstyles`; paired with the SVG source of the same base name.
- **Integration role**: Runtime-ready bitmap used by UI rendering where vector parsing is not used; likely part of a vertical sprite strip for multiple grip states/orientations.
- **Risks**:
  - Binary asset is hard to review/diff in code review.
  - Easy to desync from source SVG if regeneration workflow is inconsistent.
  - Alpha/mask handling regressions are possible if exported with different BMP settings.
- **Study notes**:
  - Verify exact frame slicing rules from the msstyles resource mapping before editing.
  - Treat this as generated/artifact output; prefer editing SVG then regenerating.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_resizebox_grip_40px.svg`
- **Purpose**: Editable vector source for the 40px resize-box grip sprite (`id="bitmap:40-32"`).
- **Important symbols/config**:
  - Root: `width="40" height="320" viewBox="0 0 10.584 84.664"`.
  - Single `<g>` with transform `matrix(2 0 0 2 ...)`, `fill="#bdbdbd"`, `stroke-width="0"`.
  - Built from many tiny `<rect>` elements; transformed via `scale(-1,1)`, `scale(1,-1)`, and `scale(-1)` to produce mirrored/oriented grip variants.
- **Dependencies**: Standard SVG namespaces + metadata; intended to be rasterized into the BMP counterpart.
- **Integration role**: Canonical design source enabling deterministic regeneration of the themed bitmap strip.
- **Risks**:
  - Manual rect-level editing is error-prone.
  - Orientation/state ordering is implicit in y-position blocks; accidental reorder can map wrong art to theme states.
- **Study notes**:
  - Map y-interval groups to runtime states before modification.
  - Keep transform pattern symmetry to avoid directional inconsistencies.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_resizebox_grip_48px.bmp`
- **Purpose**: Compiled raster asset for the 48px resize-box grip variant.
- **Important symbols/config**:
  - BMP `BM` header with extended DIB structure, **32-bit** pixels, and bitfields-style encoding.
  - `BGRs` tag present; structure mirrors the 40px asset format.
  - Data layout suggests sparse visible grip pixels over mostly transparent canvas.
- **Dependencies**: Loaded by Wine’s `aero.msstyles` path; paired with the 48px SVG source.
- **Integration role**: Runtime bitmap for higher-size variant (likely DPI/theme scale bucket).
- **Risks**:
  - Same binary-maintenance limitations as other BMP artifacts.
  - Size-specific mismatch risk if 48px atlas state count/order diverges from resource expectations.
- **Study notes**:
  - Validate per-state offsets after regeneration (especially with different export tools).
  - Keep export parameters identical to preserve channel masks and compatibility.

### `sources/gaming/wine/dlls/aero.msstyles/blue_scrollbar_resizebox_grip_48px.svg`
- **Purpose**: Editable vector source for 48px resize-box grip sprite (`id="bitmap:48-32"`).
- **Important symbols/config**:
  - Root: `width="48" height="384" viewBox="0 0 12.7 101.6"`.
  - Group transform `matrix(1.5 0 0 1.5 ...)`, fill `#bdbdbd`.
  - Repeated `<rect>` clusters define grip dots across multiple mirrored/oriented state blocks.
  - Some exact duplicate `<rect>` lines are present within blocks (redundant but harmless visually).
- **Dependencies**: Standard SVG metadata/namespaces; rasterization toolchain to produce BMP.
- **Integration role**: Source-of-truth artwork for the 48px runtime bitmap strip.
- **Risks**:
  - Duplicate geometry can hide accidental edits and increase maintenance noise.
  - State-grid semantics are positional, so minor coordinate shifts can break specific themed states.
- **Study notes**:
  - Consider de-duplicating redundant rect entries only if output parity is verified pixel-for-pixel.
  - Document state/block mapping to make future edits safer.

