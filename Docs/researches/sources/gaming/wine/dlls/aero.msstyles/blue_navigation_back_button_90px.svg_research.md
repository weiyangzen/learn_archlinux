# Research: sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_90px.svg

Source group: `group-018443-d192111605fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_90px.bmp`

- **Purpose**: Compiled raster sprite asset for the Aero-style “navigation back button” (`90px` variant), intended for runtime theme rendering.
- **Important symbols/configuration**:
  - BMP signature `BM`.
  - File size: `129,738` bytes; pixel data offset: `138`.
  - DIB header size: `124` (`BITMAPV5HEADER`-class layout).
  - Dimensions: `90 x 360`, `32bpp`, compression mode `BI_BITFIELDS` (`3`).
  - Channel masks indicate RGBA ordering via bitfields: `R=0x00FF0000`, `G=0x0000FF00`, `B=0x000000FF`, `A=0xFF000000`.
  - Color space tag includes `BGRs` (sRGB).
  - Bitmap payload size `129,600` (`90*360*4`), matching unpadded 32bpp rows.
- **Dependencies**: Consumed by Wine’s `.msstyles` theme/image loading path; depends on correct BMP V5 + alpha-mask handling.
- **Integration role**: Runtime-ready sprite sheet (likely 4 stacked states at `90x90` each, from total `360` height) used by themed navigation/back UI.
- **Risks**:
  - Binary-only diffs are hard to review.
  - Any dimension/header/mask drift can break alpha blending or frame slicing.
  - Can silently diverge from the paired SVG source.
- **Study notes**:
  - Basename matches SVG peer, suggesting SVG is editable source and BMP is the shipped/rendered artifact.
  - Vertical repetition in payload is consistent with multi-state button sprites.

## FILE: `sources/gaming/wine/dlls/aero.msstyles/blue_navigation_back_button_90px.svg`

- **Purpose**: Editable vector source for the same `90x360` back-button sprite strip.
- **Important symbols/configuration**:
  - Root `id="bitmap:90-32"` (naming convention likely ties to bitmap export/resource mapping).
  - `width="90" height="360"` with `viewBox="0 0 23.812 95.25"` (96dpi-style unit scaling).
  - Four arrow `path` shapes placed at distinct Y bands (`~7.4`, `31.2`, `55.0`, `78.8`) for separate visual states.
  - State colors are hardcoded: gray `#aeaeae`, light blue `#3096fa`, blue `#2979ff`, gray `#aeaeae`.
  - A `<g transform="matrix(1.2581 0 0 1 -1.5021 0)">` rescales/positions three of the paths.
- **Dependencies**:
  - Standard SVG namespaces + metadata only; no external CSS in this file.
  - Likely depends on repository tooling/conventions to rasterize into the BMP counterpart.
- **Integration role**: Human-maintainable source-of-truth for shape/color tweaks before raster export into `.msstyles` bitmap assets.
- **Risks**:
  - Mixed raw coordinates + transform matrix increase edit error risk (alignment/scale drift).
  - Hardcoded colors reduce reuse and can force per-theme duplication.
  - If exported incorrectly, runtime BMP state mapping can desync.
- **Study notes**:
  - Geometry is intentionally repetitive across states; color and Y offset encode state differences.
  - Keeping this SVG and the BMP synchronized is critical for predictable themed rendering.

