## CHUNK Research Notes — `sources/desktop/sddm/data/themes/elarun/images/background.png` (chunk 1/6)

### Purpose
This is a PNG raster asset, very likely the **desktop theme background image** for the SDDM `elarun` theme.

### Important symbols / configuration visible in this chunk
- `PNG` signature present and valid.
- `IHDR` indicates:
  - Width: `0x00000A00` → **2560 px**
  - Height: `0x00000640` → **1600 px**
  - Bit depth: `8`
  - Color type: `6` (RGBA)
- `sBIT`: `8,8,8,8` (significant bits for RGBA channels).
- `pHYs` present (pixel density metadata).
- `tEXt` chunk: `Software=www.inkscape.org` (asset likely exported via Inkscape).
- `IDAT` begins; this chunk is mostly compressed pixel stream data.

### Dependencies / integration role
- Runtime dependency is the PNG decoder in the display stack (Qt/SDDM theme rendering path).
- Integration is asset-level: this file is expected to be referenced by theme UI/QML/config as a background.

### Risks
- Large RGBA image can increase login screen memory/IO cost.
- If scaling behavior is theme-driven, mismatched aspect ratios may crop/stretch on non-16:10 displays.
- Metadata indicates authoring tool, but **license/copyright is not visible here**.
- This is only chunk 1/6, so full chunk/CRC consistency cannot be validated from this slice alone.

### Study notes
- Verify full file integrity and chunk table (`pngcheck -v` or equivalent).
- Locate actual usage reference in theme files (`theme.conf`, QML) to confirm scaling mode and fallback behavior.
- If optimization is needed, compare visually-lossless compression passes and ensure alpha channel is truly required.
