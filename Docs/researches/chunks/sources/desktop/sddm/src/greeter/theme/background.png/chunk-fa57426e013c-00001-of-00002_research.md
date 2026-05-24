### CHUNK Notes — `sources/desktop/sddm/src/greeter/theme/background.png` (bytes 0–262144)

**Purpose**
- Static raster background asset for the SDDM greeter theme.
- Intended to be decoded/rendered by the greeter UI layer, not executed code.

**Important Symbols / Configuration Observed**
- PNG signature present (`\x89PNG...`).
- Standard PNG chunk structure is visible:
  - `IHDR` (image header): 8-bit depth, color type `6` (RGBA), non-interlaced PNG layout fields present.
  - `bKGD`, `pHYs`, `tIME` metadata chunks appear before image data.
  - Large `IDAT` compressed payload dominates this chunk.
- This is a binary asset; no source-level “symbols” in the code sense.

**Dependencies**
- Runtime dependency on PNG decoding in the graphics stack used by SDDM/Qt.
- Theme logic must reference this file path correctly to load it as the greeter background.

**Integration Role**
- Visual/theming component of login experience.
- Loaded during greeter startup and likely scaled/cropped to display size.

**Risks / Concerns**
- Asset size/performance: large `IDAT` stream suggests non-trivial decode cost and memory footprint on greeter load.
- Resolution/aspect mismatch can cause scaling artifacts or cropping on uncommon displays.
- Binary asset diffs are opaque in reviews; accidental regressions are hard to detect without image checks.
- Metadata (`pHYs`/`tIME`) may produce noisy diffs if regenerated.

**Study Notes**
- This chunk is mostly compressed pixel data; visual content cannot be meaningfully inspected from raw bytes.
- For follow-up verification, inspect full file with tools like `pngcheck`/`identify` for exact dimensions, color model, interlace status, and total byte size.
- Confirm theme QML/config references this exact filename and fallback behavior if missing.
