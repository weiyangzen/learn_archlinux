# Research: sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/images/YCbCr_cmyk.jpg

Source group: `group-016162-f3086f710788`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/images/App.ico`
- **Purpose:** ICO fixture for `QImageWriter`/ICO handler tests (icon container encoding, palette/mask handling).
- **Important format details:** Signature `00 00 01 00`; contains a single icon entry; data appears to be a small low-bit-depth icon (likely 16×16, 4bpp + mask).
- **Dependencies/integration:** Exercises Qt ICO plugin path (`QImageIOHandler` for ICO) and round-trip behavior for icon transparency/mask semantics.
- **Risks:** ICO mask/alpha interpretation differs across decoders; tiny binary edits can silently break expected pixels.
- **Study notes:** Verify with `icotool -l` or ImageMagick `identify -verbose` to confirm dimensions/bit depth/mask rules.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/images/YCbCr_cmyk.jpg`
- **Purpose:** JPEG fixture for color-space edge cases (filename suggests YCbCr/CMYK interplay).
- **Important format details:** Contains Photoshop `8BIM` metadata and Adobe APP14 markers; data stream shows CMYK-related signaling plus embedded metadata-heavy structure.
- **Dependencies/integration:** Targets Qt JPEG plugin behavior for Adobe/Photoshop-tagged files and color transform handling during write/read.
- **Risks:** CMYK vs YCbCr interpretation can vary by library build (libjpeg flavor/options), causing subtle color regressions.
- **Study notes:** Inspect with `exiftool -v3`/`jpeginfo` for APP14 transform, component count, and embedded thumbnail/resource blocks.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/images/YCbCr_rgb.jpg`
- **Purpose:** JPEG baseline fixture for YCbCr→RGB decode/write expectations.
- **Important format details:** JFIF stream with APP marker from “LEAD Technologies Inc.”; baseline JPEG structure with standard quant/huffman tables.
- **Dependencies/integration:** Exercises common JPEG path in Qt and validates that writer/reader produce stable RGB output from YCbCr-coded JPEG.
- **Risks:** Decoder color conversion differences can produce off-by-1 channel drift and test fragility.
- **Study notes:** Compare pixel output against reference with tolerance-aware checks, not exact metadata byte equality.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/images/beavis.jpg`
- **Purpose:** Real-world photographic JPEG fixture for general writer/reader regression coverage.
- **Important format details:** JFIF JPEG; SOF indicates square image (appears 350×350).
- **Dependencies/integration:** Useful for quality/compression path checks and non-synthetic content coverage in JPEG tests.
- **Risks:** Licensing/provenance may matter for redistribution; recompression during accidental edits will invalidate expected bytes/pixels.
- **Study notes:** Treat as immutable binary test corpus; if replacing, regenerate expected outputs and document source/license.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/images/colorful.bmp`
- **Purpose:** BMP fixture emphasizing indexed-color/palette behavior.
- **Important format details:** BMP header present; indexed format (8bpp) with large palette and dense pixel payload (filename suggests broad color coverage).
- **Dependencies/integration:** Exercises Qt BMP handler for palette serialization, row stride, and indexed-to-RGB conversion.
- **Risks:** Palette index ordering and BMP row padding are common regression points.
- **Study notes:** Validate `biBitCount`, palette size, and stride alignment when debugging write mismatches.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/images/earth.gif`
- **Purpose:** GIF fixture for legacy GIF87a path and palette/LZW behavior.
- **Important format details:** `GIF87a` header; appears to use a global color table and compressed image data (single-image style in dump).
- **Dependencies/integration:** Covers Qt GIF plugin handling for paletted frames and metadata-light legacy GIF variants.
- **Risks:** GIF plugin differences (or missing plugin) can fail tests; palette quantization differences may alter output.
- **Study notes:** Check frame count/disposal and palette entries with `gifsicle --info` if behavior diverges.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/images/font.bmp`
- **Purpose:** Small synthetic BMP for deterministic palette/index tests.
- **Important format details:** BMP, 4bpp indexed; dimensions in header appear 128×8; tiny controlled bitmap content.
- **Dependencies/integration:** Good for verifying nibble packing, palette lookup, and row alignment in BMP write path.
- **Risks:** 4bpp nibble order bugs are easy to introduce and hard to spot visually.
- **Study notes:** Use this file to unit-test exact byte layout expectations (packed pixels + stride).

### `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/images/gnus.xbm`
- **Purpose:** Textual XBM fixture for 1-bit bitmap parsing/writing boundaries.
- **Important symbols/configuration:** `#define noname_width 271`, `#define noname_height 273`, and `static char noname_bits[]`.
- **Dependencies/integration:** Exercises XBM parser logic (C-like token parsing, width/height macros, bit order).
- **Risks:** Non-multiple-of-8 width (`271`) stresses padding logic; signed/unsigned `char` interpretation can be platform-sensitive.
- **Study notes:** Keep this fixture for parser robustness; avoid reformatting that changes tokenization unexpectedly.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagewriter/images/kollada.png`
- **Purpose:** PNG fixture for full-color + metadata path.
- **Important format details:** PNG signature; IHDR indicates 448×224, color type 6 (RGBA, 8-bit); includes `gAMA` chunk.
- **Dependencies/integration:** Exercises Qt PNG plugin behavior for RGBA encoding, gamma chunk handling, and compression output stability.
- **Risks:** Gamma/chunk handling differences can shift rendered brightness or alter chunk ordering on rewrite.
- **Study notes:** Distinguish “pixel-equivalent” vs “byte-identical” expectations when comparing rewritten PNGs.

