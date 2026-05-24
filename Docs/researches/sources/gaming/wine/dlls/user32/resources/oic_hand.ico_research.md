# Research: sources/gaming/wine/dlls/user32/resources/oic_hand.ico

Source group: `group-019550-993ada9d21b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_wait.cur`
- **Purpose**: Compiled Windows cursor (`.cur`) for the wait/busy pointer used by Wine `user32`.
- **Important symbols/config**: Binary CUR header starts with `00 00 02 00` (cursor type) and `06 00` (6 images). Directory entries encode hotspots and image offsets/sizes.
- **Notable structure**: First entries indicate 64×64, 48×48, 32×32 variants with hotspots matching the SVG (`30,30`, `23,22`, `15,15`), plus additional low-color/monochrome variants for compatibility.
- **Dependencies**: Consumed by Windows cursor-loading APIs/resource loader; logically paired with `ocr_wait.svg` as editable source.
- **Integration role**: Runtime asset in Wine’s stock cursor set; chosen by size/bit-depth depending on DPI/display capabilities.
- **Risks**: Opaque binary blob is hard to diff/review; easy to desync from SVG source; hotspot mistakes cause visibly “off” click point.
- **Study notes**: Treat `.cur` as generated output; validate hotspot coordinates and all size variants after regeneration.

### FILE: `sources/gaming/wine/dlls/user32/resources/ocr_wait.svg`
- **Purpose**: Authoring/source SVG for the wait cursor family.
- **Important symbols/config**:
  - `rect id="hotspot:64|48|32"` defines per-size hotspot pixels.
  - `rect id="cursor:64-32"`, `cursor:48-32`, `cursor:32-32` mark export regions for 32-bit color variants.
  - Embedded `<image id="cursor:64-1|48-1|32-1">` provide 1-bit fallback rasters.
- **Notable structure**: Multiple grouped/scaled copies (`g4614`, `g4634`, etc.) produce size-specific artwork; heavy Inkscape metadata/namespaces.
- **Dependencies**: Inkscape-style ID conventions likely used by build/export scripts that produce `.cur`.
- **Integration role**: Canonical editable design asset feeding compiled cursor resources.
- **Risks**: ID naming is contract-like; changing IDs/bounds can break export tooling. Duplicated geometry can drift across sizes.
- **Study notes**: Keep hotspot IDs and cursor region IDs stable; update both vector and embedded fallback images together.

### FILE: `sources/gaming/wine/dlls/user32/resources/oic_bang.ico`
- **Purpose**: Compiled stock icon (`.ico`) for “bang”/warning-style UI resource in `user32`.
- **Important symbols/config**: ICO header shows `0A 00` (10 images), typically 16/32/48 at 4bpp, 8bpp, 32bpp, plus a 256×256 PNG entry.
- **Notable structure**: Contains both BMP-style icon images and a large embedded PNG chunk; includes AND/XOR masks for legacy formats.
- **Dependencies**: Loaded through Win32 icon APIs and resource tables; paired with `oic_bang.svg` as source.
- **Integration role**: Provides backwards-compatible icon rendering across old and modern bit-depth paths.
- **Risks**: Multi-format packing can regress old color-depth paths if only high-color art is updated.
- **Study notes**: When updating, verify all 10 frames (not just 256 PNG) and check palette-based variants visually.

### FILE: `sources/gaming/wine/dlls/user32/resources/oic_bang.svg`
- **Purpose**: Editable SVG source for `oic_bang.ico`.
- **Important symbols/config**:
  - Raster placeholders: `icon:16-4`, `icon:32-4`, `icon:48-4`, `icon:16-8`, `icon:32-8`, `icon:48-8`, `icon:16-32`, `icon:32-32`.
  - Vector export regions: `icon:48-32`, `icon:256-32`.
  - Core vector art in groups `g3912` and scaled `g866` with gradient defs.
- **Notable structure**: Mixes embedded base64 PNG (legacy depths) and vector geometry (higher-quality 32-bit exports).
- **Dependencies**: Inkscape + resource export tooling expecting the `icon:*` ID scheme.
- **Integration role**: Single source driving all icon depth/size outputs for warning icon resource.
- **Risks**: Large duplicated gradient defs/IDs increase maintenance cost; stale embedded PNGs can mismatch updated vector art.
- **Study notes**: Preserve `icon:*` naming; if art changes, refresh both embedded low-depth images and vector exports.

### FILE: `sources/gaming/wine/dlls/user32/resources/oic_hand.ico`
- **Purpose**: Compiled stock icon (`.ico`) for “hand/stop” style resource.
- **Important symbols/config**: Same 10-entry multi-resolution/multi-bit-depth ICO layout pattern as `oic_bang.ico`.
- **Notable structure**: Includes 16/32/48 legacy and modern variants plus large PNG payload for high-resolution rendering.
- **Dependencies**: Resource loader and icon APIs; source counterpart is `oic_hand.svg`.
- **Integration role**: Standard system icon asset used by Wine `user32` across UI contexts requiring this stock icon.
- **Risks**: Binary-only review hides subtle regressions (palette, alpha edges, mask errors).
- **Study notes**: Regression-test low-depth and high-DPI appearance; verify alpha and edge crispness at each size.

### FILE: `sources/gaming/wine/dlls/user32/resources/oic_hand.svg`
- **Purpose**: Editable SVG source for `oic_hand.ico`.
- **Important symbols/config**:
  - Uses `icon:16/32/48` for 4bpp and 8bpp embedded PNG variants.
  - `icon:16-32`, `icon:32-32`, `icon:48-32`, `icon:256-32` identify truecolor/vector export targets.
  - Vector artwork groups: `g3583`, `g3596`, and scaled `g952`; gradient defs (`linearGradient3404/3406`, etc.).
- **Notable structure**: Hybrid authoring model (embedded raster + vector) similar to `oic_bang.svg`.
- **Dependencies**: ID-based export pipeline and Inkscape metadata conventions.
- **Integration role**: Canonical source to regenerate all icon frames packed in `oic_hand.ico`.
- **Risks**: ID edits or region changes can break generated ICO packing; duplicated grouped art can diverge.
- **Study notes**: Maintain stable IDs and export boxes; check that generated 32-bit and palette frames stay visually consistent.  

### FILE: `sources/gaming/wine/dlls/user32/resources/oic_note.ico`
- **Purpose**: Compiled stock icon (`.ico`) for the “note/information” resource family.
- **Important symbols/config**: Header indicates 10 embedded icon images (same packaging strategy as other `oic_*` ICOs).
- **Notable structure**: Binary blob contains multiple size/depth representations plus PNG chunk for the largest frame.
- **Dependencies**: Resource tables + Win32 icon-loading code in `user32`; likely generated from a corresponding SVG source (not included in this work item).
- **Integration role**: Supplies stock informational icon across compatibility and DPI paths.
- **Risks**: Without source SVG in this batch, edits directly in ICO are brittle and non-reproducible.
- **Study notes**: Prefer source-driven regeneration workflow; if source is missing, locate it before modifying this ICO.

