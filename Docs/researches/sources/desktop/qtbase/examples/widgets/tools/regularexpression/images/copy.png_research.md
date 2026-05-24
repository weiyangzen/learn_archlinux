# Research: sources/desktop/qtbase/examples/widgets/tools/regularexpression/images/copy.png

Source group: `group-013685-ab9b90d72962`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/tools/regularexpression/images/copy.png`

- **Purpose**
  - Binary PNG asset, likely the “copy” toolbar/menu icon for the Qt Widgets `regularexpression` example (inferred from filename and path).

- **Important symbols / configuration observed**
  - PNG signature present.
  - `IHDR`: `32x32` pixels, `8-bit`, color type `6` (RGBA).
  - `gAMA` chunk present.
  - `tEXt` metadata includes `Software: Adobe ImageReady`.

- **Dependencies**
  - Runtime dependency on PNG decoding support (Qt image plugin stack / PNG handler).
  - Build/runtime linkage is likely via Qt resource packaging or direct filesystem loading (not visible in this chunk).

- **Integration role**
  - Static UI image resource under `examples/widgets/tools/regularexpression/images/`.
  - Expected to be referenced by example UI code/resources for copy-related action affordance.

- **Risks**
  - Raster icon (`32x32`) may scale poorly on HiDPI compared with SVG.
  - Binary asset is not diff-friendly in code review.
  - License/provenance is not visible from file bytes alone.

- **Study notes**
  - Confirm exact call site by checking `.qrc`, `.ui`, or `QIcon`/`QPixmap` references to `images/copy.png`.
  - If modernizing, evaluate replacing with vector icon for DPI robustness.

