# Research: sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_63px.svg

Source group: `group-018457-ee7b15911f86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_63px.bmp`

- **Purpose**: Raster asset for Aero theme tooltip balloon “stem” (pointer/arrow), likely one strip containing multiple stem orientations/states.
- **Important symbols/configuration**:  
  - BMP signature `BM`.  
  - DIB header appears to be `BITMAPV5HEADER`-style (`124` bytes).  
  - Dimensions decode to `63 x 378` px (matches paired SVG).  
  - `32bpp`, bitfields-style compression (`BI_BITFIELDS`), with `BGRs` color-space marker (sRGB intent).
- **Dependencies**: No code-level symbols; depends on Wine theme/style resource loading for `aero.msstyles` bitmap assets.
- **Integration role**: Shipping/consumed texture in the `dlls/aero.msstyles` resource set; likely used at runtime by themed control rendering when drawing tooltip callout stems.
- **Risks**:  
  - Binary-only editing is brittle and hard to review in diffs.  
  - Any mismatch with the SVG source can cause silent visual regressions.  
  - Pixel-level anti-aliasing/alpha mistakes are easy to introduce and hard to detect without visual regression checks.
- **Study notes**:  
  - Treat as generated/exported artifact; prefer editing the SVG source and re-exporting BMP.  
  - Validate exact size/alpha after export, since UI theming often relies on strict pixel geometry.

## `sources/gaming/wine/dlls/aero.msstyles/blue_tooltip_ballon_stem_63px.svg`

- **Purpose**: Editable vector/pixel-grid source for the same tooltip balloon stem asset; appears to encode multiple stem directions in one 63x378 atlas-equivalent canvas.
- **Important symbols/configuration**:  
  - Root: `id="bitmap:63-32"`, `width="63"`, `height="378"`, `viewBox="0 0 16.67 100.01"`.  
  - Heavy use of `0.26459` increments (pixel-grid quantization at export scale).  
  - Color palette is minimal: white fill/stroke (`#fff`) and gray edge/detail (`#aeaeae`).  
  - Large repeated `<path>` sets plus mirrored groups (`matrix(1 0 0 -1 ...)`) indicate symmetry reuse for opposite directions.
- **Dependencies**: Standard SVG semantics/tools only; operational dependency is the export pipeline that turns this into the BMP used by Wine resources.
- **Integration role**: Authoring source of truth for the bitmap in the same folder; likely not consumed directly at runtime by Wine’s msstyles renderer, but used to regenerate the BMP.
- **Risks**:  
  - Manual edits are error-prone due to thousands of tiny path fragments.  
  - Repetition/mirroring can drift if only one side is edited.  
  - Subpixel/transform changes can break crisp pixel alignment in exported BMP.
- **Study notes**:  
  - Prefer scripted or editor-assisted pixel-grid operations over hand-editing paths.  
  - Keep SVG↔BMP round-trip deterministic (same exporter/version/settings).  
  - Verify all four stem orientations visually after changes (top/bottom/left/right-like variants encoded in the sheet).

