# Research: sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/YCbCr_cmyk.jpg

Source group: `group-016153-9225c9f17ff0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/16bpp.bmp`
- **Purpose:** BMP fixture for 16-bit decode coverage in `QImageReader`.
- **Important format/config:** `BM` bitmap, `BITMAPINFOHEADER`, expected test size `320x240`, `16bpp`, uncompressed (`BI_RGB`), no explicit bit masks.
- **Dependencies:** Qt BMP handler (built-in image I/O path).
- **Integration role:** Used in `tst_QImageReader` rows like `BMP: 16bpp` and size validation.
- **Risks:** 16-bit channel interpretation (`RGB555`/`RGB565`) and scanline alignment/overflow bugs.
- **Study notes:** Good candidate for validating channel mapping consistency against 16-bit PNG fixtures.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/4bpp-rle.bmp`
- **Purpose:** Regression fixture for BMP RLE decoding.
- **Important format/config:** `BM` bitmap, expected `640x480`, `4bpp`, compression `BI_RLE4` (`2`), palette-based data plus RLE command stream.
- **Dependencies:** Qt BMP RLE parser.
- **Integration role:** Used by `tst_QImageReader` (`BMP: 4bpp RLE`) and size checks.
- **Risks:** RLE escape handling (`EOL/EOB/delta`), absolute-mode nibble packing, and row-boundary safety.
- **Study notes:** Key file for decoder robustness and bounds-check auditing.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/REUSE.toml`
- **Purpose:** Licensing metadata for this image fixture directory.
- **Important format/config:** Global annotation (`path="*"`) marks files as `CC0-1.0` with unknown copyright; explicit override for `black.xpm` as `GPL-3.0-only` with TU Braunschweig copyright.
- **Dependencies:** REUSE/SPDX tooling.
- **Integration role:** Governs compliance output for test assets.
- **Risks:** Mixed-license directory; consumers must honor per-file override precedence.
- **Study notes:** Ensure CI license scanners apply `closest` precedence correctly.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/YCbCr_cmyk.jpg`
- **Purpose:** JPEG color-conversion fixture (YCbCr/CMYK edge behavior).
- **Important format/config:** JPEG with Adobe/Photoshop metadata (`APP14`/`8BIM` blocks), size `75x50`.
- **Dependencies:** Qt JPEG handler (libjpeg backend behavior matters).
- **Integration role:** Used in `jpegRgbCmyk()` and format tests expecting `QImage::Format_RGB32`; compared against `YCbCr_cmyk.png` with per-channel tolerance.
- **Risks:** CMYK + Adobe marker interpretation differences across decoder versions.
- **Study notes:** Useful for regression checks around color transform consistency.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/YCbCr_cmyk.png`
- **Purpose:** PNG reference counterpart to `YCbCr_cmyk.jpg`.
- **Important format/config:** PNG `IHDR` indicates `75x50`, 8-bit truecolor.
- **Dependencies:** Qt PNG handler (libpng).
- **Integration role:** Pixel-reference image in `jpegRgbCmyk()`; expected `Format_RGB32` in format tests.
- **Risks:** Minor per-channel rounding differences vs JPEG path (test already allows slack).
- **Study notes:** Serves as deterministic baseline for JPEG conversion validation.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/YCbCr_rgb.jpg`
- **Purpose:** JPEG fixture for standard YCbCr-to-RGB decode path.
- **Important format/config:** JFIF JPEG, size `75x50`.
- **Dependencies:** Qt JPEG handler.
- **Integration role:** Used in format checks (expected `Format_RGB32`) and size tests; also appears in auto-detect format behavior tests.
- **Risks:** Format autodetection and decoder option interactions.
- **Study notes:** Good control sample against the CMYK variant.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/away.png`
- **Purpose:** Small PNG fixture for generic decode/size path.
- **Important format/config:** PNG RGBA icon-sized image (`16x16`), contains `Software=Adobe ImageReady` text chunk.
- **Dependencies:** Qt PNG handler.
- **Integration role:** Included in size/format read tests (`16x16`).
- **Risks:** Low; mostly sanity coverage.
- **Study notes:** Useful as a minimal non-corrupt PNG baseline.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/basn0g16.png`
- **Purpose:** 16-bit grayscale PNG conformance sample (PNG Suite style naming).
- **Important format/config:** `IHDR` `32x32`, bit depth `16`, color type `0` (grayscale).
- **Dependencies:** Qt PNG 16-bit decode path.
- **Integration role:** Format test expects `QImage::Format_Grayscale16`.
- **Risks:** 16-bit sample depth handling and endian-sensitive conversion.
- **Study notes:** Anchor case for grayscale16 output correctness.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/basn2c16.png`
- **Purpose:** 16-bit truecolor PNG conformance sample.
- **Important format/config:** `32x32`, bit depth `16`, color type `2` (RGB).
- **Dependencies:** Qt PNG high-depth RGB path.
- **Integration role:** Format test expects `QImage::Format_RGBX64`.
- **Risks:** High-depth channel expansion and alpha-fill semantics in `RGBX64`.
- **Study notes:** Pair with `basn6a16.png` to compare alpha/no-alpha behavior.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/basn4a16.png`
- **Purpose:** 16-bit grayscale+alpha PNG conformance sample.
- **Important format/config:** `32x32`, bit depth `16`, color type `4` (gray+alpha).
- **Dependencies:** Qt PNG gray+alpha 16-bit path.
- **Integration role:** Format test expects `QImage::Format_RGBA64` (commented as grayscale16+alpha16 handling).
- **Risks:** Gray-to-RGB replication plus alpha precision handling.
- **Study notes:** Valuable for validating conversion policy from GA16 into RGBA64.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/basn6a16.png`
- **Purpose:** 16-bit RGBA PNG conformance sample.
- **Important format/config:** `32x32`, bit depth `16`, color type `6` (RGBA).
- **Dependencies:** Qt PNG full 16-bit RGBA path.
- **Integration role:** Format test expects `QImage::Format_RGBA64`.
- **Risks:** 16-bit alpha/channel correctness and memory stride correctness.
- **Study notes:** Core high-bit-depth alpha regression target.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/bat1.gif`
- **Purpose:** GIF decode fixture (palette-based).
- **Important format/config:** GIF89a, `32x32`, indexed color with local/global palette.
- **Dependencies:** GIF support in Qt image plugins/build configuration.
- **Integration role:** Used in size checks (`32x32`) and extension/format detection tests.
- **Risks:** GIF LZW decode/state handling and palette index correctness.
- **Study notes:** Compare with `bat2.gif` for near-duplicate decode consistency.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/bat2.gif`
- **Purpose:** Second GIF fixture to broaden GIF parser coverage.
- **Important format/config:** GIF89a, `32x32`, indexed palette image.
- **Dependencies:** Same GIF plugin/handler path as `bat1.gif`.
- **Integration role:** Included in size checks and format-detection regression rows.
- **Risks:** Same as above, plus subtle differences between similar assets can expose state bugs.
- **Study notes:** Useful pairwise comparator with `bat1.gif`.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/beavis.jpg`
- **Purpose:** Large JPEG regression fixture.
- **Important format/config:** JFIF JPEG, expected size `350x350`; used in tests with expected key color `Qt::darkBlue` at sample point.
- **Dependencies:** Qt JPEG decode/scaling paths.
- **Integration role:** Appears in can-read/read, scaling variants, color checks, size checks, and extension-detection tests (`jpg` -> `jpeg`).
- **Risks:** Decoder scaling paths and color fidelity under different quality/backends.
- **Study notes:** High-value fixture because it spans many test functions.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/black.png`
- **Purpose:** PNG reference for XPM parity and general PNG option support.
- **Important format/config:** RGBA PNG `48x48`.
- **Dependencies:** Qt PNG handler with options like gamma/description/quality metadata support checks.
- **Integration role:** Used in `blackXPM()` comparison and in size/extension tests (`black` + `.png` expected detected format `png`).
- **Risks:** Option-support regressions in handler interface.
- **Study notes:** Canonical “known-good” PNG in this test set.

## `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/black.xpm`
- **Purpose:** XPM fixture with known pixel values and transparency/color-name semantics.
- **Important format/config:** Inline XPM array (`48x48`, `8` colors, `1` char/pixel), named colors and transparent background entries.
- **Dependencies:** Qt XPM parser.
- **Integration role:** `blackXPM()` compares pixel `(25,25)` to `qRgb(190,190,190)` and to `black.png`; also used in size and extension-detection tests.
- **Risks:** Named-color parsing, transparency interpretation, and XPM token parsing.
- **Study notes:** Also carries distinct GPL licensing override in `REUSE.toml`; treat as special-case asset.

