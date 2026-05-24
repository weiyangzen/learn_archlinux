# Research: sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_orientation_value_6_motorola.jpg

Source group: `group-016147-368086dfa55c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/CGATS001Compat-v2-micro.icc`
- **Purpose:** Tiny ICC profile fixture for color-management compatibility paths (name suggests CGATS/ICC v2 compatibility case).
- **Key symbols/config:** `acsp`, device class `scnr`, color spaces `CMYK`/`Lab`, tags like `desc`, `cprt`, `wtpt`, `A2B0`, and `mft2` LUT data.
- **Dependencies:** Qt ICC parser/color transform stack (`QColorSpace`/image color conversion code).
- **Integration role:** Exercises nontrivial ICC parsing (tag table + LUT profile) during image decode tests.
- **Risks:** Binary parser safety (offset bounds, malformed tag sizes), LUT precision/interpretation differences.
- **Study notes:** Verify tag offsets/sizes with `iccdump`/LittleCMS tools to confirm intended structure.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/VideoHD.icc`
- **Purpose:** Display ICC profile for HDTV/Rec.709 behavior checks.
- **Key symbols/config:** `mntr`, `RGB`, profile description string `HDTV (Rec. 709)`, tags `A2B0`/`B2A0`, `wtpt`, parametric curves (`para`).
- **Dependencies:** Same ICC pipeline as above plus matrix/TRC handling.
- **Integration role:** Validates monitor-profile conversion and bidirectional mapping paths.
- **Risks:** Gamma/curve interpretation drift, matrix precision differences, tag parsing robustness.
- **Study notes:** Confirm Rec.709 transfer behavior in expected test outputs.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/image.bmp`
- **Purpose:** Basic BMP decoding fixture.
- **Key symbols/config:** `BM` header, `9x9`, `24bpp` truecolor.
- **Dependencies:** Qt BMP image plugin/handler.
- **Integration role:** Baseline decode/regression check for uncompressed BMP.
- **Risks:** Row padding/stride handling and BGR channel order mistakes.
- **Study notes:** Good for quick pixel-exact assertions due to tiny size.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/image.gif`
- **Purpose:** GIF decode fixture including palette/LZW path.
- **Key symbols/config:** `GIF89a`, logical size `85x85`, global color table, compressed image data.
- **Dependencies:** Qt GIF handler (including LZW decompression).
- **Integration role:** Exercises indexed-color + animated-format parser surface (even if single-frame here).
- **Risks:** Palette index bounds, LZW edge cases, transparency/disposal handling.
- **Study notes:** Useful to check indexed-to-ARGB conversion fidelity.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/image.ico`
- **Purpose:** ICO multi-icon fixture.
- **Key symbols/config:** ICO directory with multiple entries (16/32/48px, 4-bit and 8-bit variants), AND/XOR mask data.
- **Dependencies:** Qt ICO handler.
- **Integration role:** Tests icon entry selection and mask-based alpha behavior.
- **Risks:** Best-match selection bugs, mask inversion issues, palette decode errors.
- **Study notes:** Validate chosen subimage by requested target size/DPR in tests.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/image.jpg`
- **Purpose:** Generic JPEG decode fixture.
- **Key symbols/config:** JFIF marker, comment `Created with The GIMP`, baseline JPEG structure.
- **Dependencies:** Qt JPEG plugin (`libjpeg`/`libjpeg-turbo` backend).
- **Integration role:** Baseline lossy decode and metadata marker handling.
- **Risks:** Marker parsing resilience, color-space conversion differences between JPEG libs.
- **Study notes:** Keep assertions tolerant to JPEG quantization when checking pixels.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/image.pbm`
- **Purpose:** ASCII PBM (1-bit) fixture.
- **Key symbols/config:** `P1`, `16x6`, explicit bitmap values.
- **Dependencies:** Qt PNM reader.
- **Integration role:** Verifies plain-text Netpbm parsing and bit polarity.
- **Risks:** Whitespace/token parsing and 0/1 interpretation mismatches.
- **Study notes:** Easy manual expected-output reconstruction.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/image.pgm`
- **Purpose:** ASCII grayscale PGM fixture.
- **Key symbols/config:** `P2`, `24x7`, max value `15`, patterned grayscale ramps.
- **Dependencies:** Qt PNM reader.
- **Integration role:** Tests grayscale scaling from low maxval.
- **Risks:** Maxval normalization bugs and tokenization issues.
- **Study notes:** Check whether values are rescaled to 0–255 as expected.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/image.png`
- **Purpose:** PNG decode fixture with alpha.
- **Key symbols/config:** PNG signature, `IHDR` `22x22`, color type RGBA (`8,6`), `gAMA`, `tEXt Software`.
- **Dependencies:** Qt PNG handler (`libpng`).
- **Integration role:** Validates chunk parsing, gamma metadata handling, zlib decode.
- **Risks:** Ancillary chunk handling and gamma application differences.
- **Study notes:** Useful for color-management interaction with ICC/gamma tests.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/image.ppm`
- **Purpose:** ASCII RGB PPM fixture.
- **Key symbols/config:** `P3`, `4x4`, max `15`, sparse colored pattern.
- **Dependencies:** Qt PNM reader.
- **Integration role:** Verifies plain-text RGB parsing and channel mapping.
- **Risks:** Triplet alignment/token parsing errors.
- **Study notes:** Good for exact tiny RGB matrix assertions.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/image.xbm`
- **Purpose:** XBM bitmap fixture embedded as C source.
- **Key symbols/config:** `Cloverleaf_width 9`, `Cloverleaf_height 9`, `Cloverleaf_bits[]`.
- **Dependencies:** Qt XBM reader/parser.
- **Integration role:** Tests C-style token parsing and 1-bit unpacking.
- **Risks:** Endianness/bit-order interpretation and trailing comma handling.
- **Study notes:** Compare bit layout against known cloverleaf pattern.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/image.xpm`
- **Purpose:** XPM text image fixture.
- **Key symbols/config:** `256x256`, `2` colors, one transparent (`None`) and one red (`#E22626`), all pixel rows are `.`.
- **Dependencies:** Qt XPM parser.
- **Integration role:** Exercises large text-based image parsing and color-table mapping.
- **Risks:** Memory/parse performance on large textual rows; transparency symbol handling.
- **Study notes:** Since only `.` is used, expected output is solid red.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_QTBUG-45865.jpg`
- **Purpose:** Regression fixture for QTBUG-45865 (complex real-world EXIF).
- **Key symbols/config:** APP1 Exif with `MM` (big-endian), many IFD tags, Motorola device strings (`XT1052`, maker-note-like blocks).
- **Dependencies:** Qt JPEG EXIF metadata parser + orientation/metadata extraction.
- **Integration role:** Guards against crashes/regressions on large, vendor-specific EXIF payloads.
- **Risks:** Deep IFD traversal, offset validation, endian handling.
- **Study notes:** Compare parsed tag set with `exiftool` to detect silent truncation.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_invalid_data_QTBUG-46870.jpg`
- **Purpose:** Regression fixture for malformed metadata path (QTBUG-46870).
- **Key symbols/config:** Large APP1 XMP packet (`x:xmpmeta`, Adobe Fireworks metadata) plus JPEG data; file name indicates invalid EXIF-related handling.
- **Dependencies:** JPEG marker scanner, EXIF/XMP side-data parsing.
- **Integration role:** Ensures parser tolerates malformed/odd metadata segments without crash.
- **Risks:** Length inconsistencies, parser confusion between XMP and EXIF branches.
- **Study notes:** Confirm failure mode is graceful (load succeeds or clean error, no OOB).

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_invalid_data_back_pointers.jpg`
- **Purpose:** Crafted invalid EXIF with back-references/loop-like pointers.
- **Key symbols/config:** Exif `II` TIFF header; pointer values likely cycle backward.
- **Dependencies:** EXIF IFD walker with recursion/visited safeguards.
- **Integration role:** Tests loop detection and safe bailout.
- **Risks:** Infinite loop, repeated traversal, OOB reads.
- **Study notes:** Verify hard limits/visited-set logic in EXIF parser.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_invalid_data_past_end.jpg`
- **Purpose:** Crafted EXIF pointing beyond available data.
- **Key symbols/config:** Exif `II` with suspicious TIFF offset values.
- **Dependencies:** Bounds checking in EXIF offset resolution.
- **Integration role:** Regression for out-of-range pointer handling.
- **Risks:** Past-end reads, undefined behavior/crash.
- **Study notes:** Ensure parser rejects tag/IFD cleanly with no memory violation.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_invalid_data_too_many_ifds.jpg`
- **Purpose:** Crafted EXIF declaring excessive IFD chain length.
- **Key symbols/config:** Repeated next-IFD offsets in APP1.
- **Dependencies:** IFD-count guardrails.
- **Integration role:** Validates maximum-depth/iteration caps.
- **Risks:** DoS via pathological traversal, CPU blowup.
- **Study notes:** Check exact cap behavior and returned metadata completeness.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_invalid_data_too_many_tags.jpg`
- **Purpose:** Crafted EXIF with excessive tag count in an IFD.
- **Key symbols/config:** Inflated entry-count field.
- **Dependencies:** Tag-count sanity checks.
- **Integration role:** Verifies parser rejects/limits oversized IFD tables.
- **Risks:** Allocation overflow, OOB tag table parsing.
- **Study notes:** Confirm integer-overflow-safe size calculations.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_orientation_value_1.jpg`
- **Purpose:** Orientation regression fixture (value `1`).
- **Key symbols/config:** Exif tag `0x0112` set to `1` (`II` endian).
- **Dependencies:** EXIF orientation extraction and transform logic.
- **Integration role:** Baseline “no rotation/mirroring” expectation.
- **Risks:** Default-value handling drift.
- **Study notes:** Use as control image against values 2–8.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_orientation_value_2.jpg`
- **Purpose:** Orientation fixture value `2`.
- **Key symbols/config:** `0x0112 = 2` (mirror horizontal).
- **Dependencies:** Same EXIF orientation pipeline.
- **Integration role:** Tests first mirrored transform branch.
- **Risks:** Mirror axis confusion.
- **Study notes:** Assert pixel mapping, not just dimensions.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_orientation_value_3.jpg`
- **Purpose:** Orientation fixture value `3`.
- **Key symbols/config:** `0x0112 = 3` (rotate 180).
- **Dependencies:** EXIF orientation application.
- **Integration role:** Tests 180-degree rotation path.
- **Risks:** Off-by-one origin or unchanged output bugs.
- **Study notes:** Check corner-pixel permutation.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_orientation_value_4.jpg`
- **Purpose:** Orientation fixture value `4`.
- **Key symbols/config:** `0x0112 = 4` (mirror vertical).
- **Dependencies:** EXIF orientation transforms.
- **Integration role:** Tests vertical mirror branch.
- **Risks:** Vertical/horizontal mirror swapped.
- **Study notes:** Compare against value `2` to catch axis mistakes.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_orientation_value_5.jpg`
- **Purpose:** Orientation fixture value `5`.
- **Key symbols/config:** `0x0112 = 5` (transpose/mirror+rotate variant).
- **Dependencies:** Combined rotate+mirror transform code.
- **Integration role:** Covers less-common compound orientation.
- **Risks:** Incorrect matrix composition/order.
- **Study notes:** Validate both size/orientation and pixel mapping.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_orientation_value_6.jpg`
- **Purpose:** Orientation fixture value `6`.
- **Key symbols/config:** `0x0112 = 6` (rotate 90 CW).
- **Dependencies:** EXIF orientation transform.
- **Integration role:** Common phone-photo orientation case.
- **Risks:** CW/CCW confusion, width-height swap bugs.
- **Study notes:** High-priority regression case for real devices.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_orientation_value_6_motorola.jpg`
- **Purpose:** Same orientation scenario as value `6`, but Motorola/big-endian EXIF variant.
- **Key symbols/config:** Exif `MM` endian, `0x0112 = 6`.
- **Dependencies:** Endianness-aware EXIF parser.
- **Integration role:** Ensures orientation logic is consistent across `II` and `MM`.
- **Risks:** Endian decoding bugs causing wrong orientation.
- **Study notes:** Compare output directly with `...value_6.jpg`.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_orientation_value_7.jpg`
- **Purpose:** Orientation fixture value `7`.
- **Key symbols/config:** `0x0112 = 7` (transverse variant).
- **Dependencies:** Compound orientation transform path.
- **Integration role:** Covers another rare mirror+rotate combination.
- **Risks:** Mis-ordered transform chain.
- **Study notes:** Needed to complete full EXIF orientation matrix coverage.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_orientation_value_8.jpg`
- **Purpose:** Orientation fixture value `8`.
- **Key symbols/config:** `0x0112 = 8` (rotate 270 CW / 90 CCW).
- **Dependencies:** Orientation transform path.
- **Integration role:** Final orientation enum coverage.
- **Risks:** Direction inversion with value `6`.
- **Study notes:** Pairwise check against value `6` helps catch clockwise sign errors.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimage/images/jpeg_exif_utf8_comment.jpg`
- **Purpose:** JPEG comment-encoding regression fixture.
- **Key symbols/config:** COM marker contains UTF-8 text (`ÖÄÜ€`), plus standard JFIF/JPEG structure.
- **Dependencies:** JPEG marker/comment extraction and string decoding path.
- **Integration role:** Ensures non-ASCII comment metadata does not corrupt parse/display.
- **Risks:** Latin-1/UTF-8 mis-decoding, truncation, or invalid-char handling bugs.
- **Study notes:** Validate exact round-trip/comment retrieval bytes, not locale-dependent rendering.

