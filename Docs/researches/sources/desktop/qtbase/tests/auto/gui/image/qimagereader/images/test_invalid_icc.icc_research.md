# Research: sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/test_invalid_icc.icc

Source group: `group-016160-710d8bf67355`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/test32v5.bmp`
- **Purpose**: BMP V5 decode regression input (373×156, 24bpp; `BITMAPV5HEADER`-class file per `file` output).
- **Important symbols/config**: Referenced as `"BMP: test32v5"` and expected format `QImage::Format_RGB32`; expected size `(373,156)`; non-animated (`supportsAnimation=false`).
- **Dependencies**: Qt BMP handler (`qimagereader` plugin path), header parsing for newer BMP variants.
- **Integration role**: Core “can read / format / size / resource-path parity” coverage in `tst_qimagereader.cpp` (`readImage_data`, `imageFormat_data`, `supportsAnimation_data`, `readFromResources` rows).
- **Risks**: Large-ish binary fixture can hide accidental bit-rot; only one expected format/value path (limited semantic assertions beyond load+size/format).
- **Study notes**: Keep as canonical BMP V5 sample; good candidate when validating changes to BMP header/mask/profile handling.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/test_invalid_icc.icc`
- **Purpose**: Deliberately invalid ICC payload used to verify byte-preserving round-trip even when `QColorSpace` validity fails.
- **Important symbols/config**: In `invalidColorspaceRoundTrip()`, `QColorSpace::fromIccProfile()` must be invalid, but `iccProfile()` bytes must remain identical after write/read.
- **Dependencies**: `QColorSpace`, image writers/readers for ICC-capable formats (`png/jpeg/tiff`).
- **Integration role**: Negative-profile robustness test (`tst_qimagereader.cpp:2250+`).
- **Risks**: Subtle behavior depends on exact invalid profile bytes; mutations can silently weaken regression intent.
- **Study notes**: This is a correctness+compat fixture, not visual content.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/trans.gif`
- **Purpose**: GIF transparency semantics test.
- **Important symbols/config**: Asserts transparent-color pixels are transparent **without RGB zeroing** (`qRgba(0x3f,0xff,0x7f,0x00)` at two coords).
- **Dependencies**: GIF decoder transparency index handling; ARGB output path.
- **Integration role**: Explicit transparency-behavior check in `tst_qimagereader.cpp` (`gifHandler`, around line 896). Also embedded in `android_testdata.qrc`.
- **Risks**: Decoder “optimization” could preserve alpha but alter RGB of transparent pixels and break expected semantics.
- **Study notes**: High-value fixture for alpha/RGB correctness edge case.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/transparent.xpm`
- **Purpose**: XPM transparency-format test (`8x8`, `777` colors, `2 chars/pixel`, includes `"none"` color).
- **Important symbols/config**: Expected ARGB output for transparent variant vs RGB output for nontransparent counterpart.
- **Dependencies**: XPM parser (large palette table + transparency token handling).
- **Integration role**: Used by `transparentXPM()` and resource read size checks.
- **Risks**: Extremely dense colormap makes fixture hard to manually audit; parser changes around color-table scaling may regress.
- **Study notes**: Good stressor for XPM colormap parsing + transparent color mapping.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/trolltech.gif`
- **Purpose**: Canonical GIF fixture for generic GIF behavior.
- **Important symbols/config**: Referenced for read success, reported size `(128,64)`, `supportsAnimation=true`, background-color option usage.
- **Dependencies**: GIF plugin decode path and animation capability reporting.
- **Integration role**: Multi-test anchor across `readImage`, `imageFormat_data`, `setBackgroundColor_data`, `supportsAnimation_data`, `readFromResources`.
- **Risks**: Broad reuse means any accidental replacement has wide blast radius.
- **Study notes**: Central GIF sanity fixture; keep immutable.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/tst7.bmp`
- **Purpose**: Small 4bpp uncompressed BMP (`31x31`) fixture.
- **Important symbols/config**: Explicit `"BMP: 4bpp uncompressed"` row; compared against PNG oracle in `readCorruptBmp()`.
- **Dependencies**: BMP 4bpp + palette decode correctness.
- **Integration role**: Decoding regression and cross-format pixel-equivalence check.
- **Risks**: Palette/index decode bugs may appear only in low-bpp paths; this file is key coverage for that.
- **Study notes**: Pairs with `tst7.png` as a golden equivalence set.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/tst7.png`
- **Purpose**: Golden PNG reference image for `tst7.bmp`.
- **Important symbols/config**: `31x31 RGBA`; used both in decode/read checks and bmp-vs-png equality.
- **Dependencies**: PNG reader; premultiplied ARGB conversion path.
- **Integration role**: Oracle in `readCorruptBmp()` and direct read tests.
- **Risks**: If altered independently from BMP counterpart, equivalence test meaning changes.
- **Study notes**: Treat as lockstep artifact with `tst7.bmp`.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/txts.jpg`
- **Purpose**: JPEG text-metadata fixture (multiple COM entries).
- **Important symbols/config**: Expected extracted keys/values (`Title`, `Comment`, `Disclaimer`, `Description`) in `readText_data`; also used in text-preservation tests.
- **Dependencies**: JPEG COM parsing and Qt image text API.
- **Integration role**: Metadata extraction and round-trip/preservation coverage.
- **Risks**: Metadata handling is often optional/codec-dependent; behavior can drift across plugin/backend changes.
- **Study notes**: Distinguishes non-compressed JPEG text path from PNG chunk paths.

### `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/txts.png`
- **Purpose**: PNG metadata stress fixture with mixed text chunk types and ordering (before/after image data; includes compressed text).
- **Important symbols/config**: `readText_data` expects `Title`, `Comment` (compressed), `Disclaimer`, `Description`; file also carries extra ancillary chunks (e.g., `pCAL`, `iTXt` warning in blob).
- **Dependencies**: PNG ancillary-chunk parser, zlib path for `zTXt`, Qt text-key mapping.
- **Integration role**: Validates text extraction across chunk type and placement.
- **Risks**: Ancillary chunk parsing regressions can be subtle (ordering, compression, unknown chunk tolerance).
- **Study notes**: High-value metadata fixture; not primarily a visual-image test.

