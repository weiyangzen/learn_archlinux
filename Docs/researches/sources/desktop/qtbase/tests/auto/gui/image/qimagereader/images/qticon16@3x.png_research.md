# Research: sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qticon16@3x.png

Source group: `group-016156-807b4da70c80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qticon16@3x.png`
- **Purpose:** PNG fixture for high-DPI icon loading paths in `QImageReader` tests (`@3x` naming convention).
- **Important symbols/config:** IHDR shows `48x48`, `8-bit`, `RGBA` (`color type 6`); includes embedded `iCCP` profile, `pHYs`, and XMP (`tiff:Orientation=1`).
- **Dependencies:** Qt built-in PNG handler (`libpng`/zlib path in Qt image plugins); optional color-management handling for ICC metadata.
- **Integration role:** Validates PNG decode + metadata tolerance while matching high-DPI asset naming used by Qt icon/image logic.
- **Risks:** ICC/XMP parsing differences across platforms/plugin builds can cause subtle rendering or metadata behavior drift.
- **Study notes:** Cross-check whether tests assert only decode success/dimensions, or also DPR/name-derived behavior.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/rect.svg`
- **Purpose:** Rich SVG fixture for vector decoding/rendering tests.
- **Important symbols/config:** Multiple `linearGradient` definitions, `xlink:href` reuse, Gaussian blur filters (`feGaussianBlur`), transforms, layered paths, opacity, and Inkscape-generated structure.
- **Dependencies:** Qt SVG image handler (`QtSvg`) and SVG feature support (gradients, filters, transforms).
- **Integration role:** Exercises non-trivial SVG parsing/rendering beyond flat shapes.
- **Risks:** Filter/gradient rasterization can vary by renderer/version; fragile for pixel-exact assertions.
- **Study notes:** Useful for checking fallback behavior when QtSvg plugin is unavailable.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/rect.svgz`
- **Purpose:** Compressed SVG counterpart to `rect.svg`.
- **Important symbols/config:** Gzip-wrapped SVG (`.svgz`), expected to contain same logical vector content as `rect.svg`.
- **Dependencies:** zlib decompression + Qt SVG handler.
- **Integration role:** Verifies that `QImageReader` handles compressed SVG input path correctly (format sniffing + decode).
- **Risks:** Failures may come from gzip/container handling rather than SVG parsing, which can mask root cause.
- **Study notes:** Compare behavior/output against `rect.svg` to isolate compression-path regressions.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/rgb32bf.bmp`
- **Purpose:** BMP fixture targeting 32-bit bitfield decoding.
- **Important symbols/config:** BMP header indicates `127x64`, `32 bpp`, compression mode `BI_BITFIELDS` (`0x00000003`), implying explicit channel masks in header.
- **Dependencies:** Qt BMP reader path (built-in), especially mask interpretation and pixel-format mapping.
- **Integration role:** Regression coverage for non-default BMP channel layouts/bitfield parsing.
- **Risks:** Bitfield mask interpretation bugs can produce channel swaps, alpha mistakes, or crashes on malformed edge cases.
- **Study notes:** File name (`rgb32bf`) strongly suggests “RGB32 bitfields”; verify expected `QImage::Format_*` in corresponding test rows.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/rot.jpg`
- **Purpose:** JPEG fixture for EXIF-orientation handling.
- **Important symbols/config:** EXIF block contains Orientation tag (`0x0112`) set to value `6` (rotate 90° CW); baseline JPEG structure present.
- **Dependencies:** Qt JPEG plugin (`libjpeg`) plus EXIF orientation handling in reader/autotransform logic.
- **Integration role:** Confirms metadata-aware orientation behavior versus raw pixel decode.
- **Risks:** Differences between “decode only” and “auto-transform” code paths can cause test confusion if expectations are not explicit.
- **Study notes:** Check whether the paired test calls `setAutoTransform(true)` (or equivalent) before asserting dimensions/pixel positions.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/tbwn0g16.png`
- **Purpose:** 16-bit grayscale PNG fixture with ancillary chunks.
- **Important symbols/config:** IHDR shows `32x32`, `bit depth 16`, grayscale (`color type 0`); includes `gAMA`, `tRNS`, and `bKGD`.
- **Dependencies:** PNG decoder support for 16-bit grayscale and transparency/background ancillary chunk handling.
- **Integration role:** Covers high-bit-depth grayscale decode path and metadata handling in PNG plugin.
- **Risks:** 16-bit downconversion/endianness and `tRNS` handling are common regression points.
- **Study notes:** Good candidate for validating whether tests assert full 16-bit fidelity or normalized 8-bit output.

