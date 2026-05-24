# Research: sources/desktop/qtbase/tests/auto/gui/painting/qcolorspace/resources/CGATS001Compat-v2-micro.icc

Source group: `group-016233-7708fb83d19f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qcolorspace/resources/CGATS001Compat-v2-micro.icc`
- **Purpose**: Minimal/compact ICC v2-style CMYK profile fixture, likely for parser compatibility and transform-path regression in `qcolorspace` tests.
- **Important symbols/config**: Header indicates `scnr`, data space `CMYK`, PCS `Lab`; key tags include `desc`, `cprt`, `wtpt`, `A2B0`; transform appears LUT-based (`mft2`).
- **Dependencies**: ICC v2 parsing, CMYK→PCS conversion, LUT decoding.
- **Integration role**: Exercises non-RGB and LUT-heavy code paths in Qt color profile loading/conversion.
- **Risks**: Dense binary LUT payload and minimal metadata can expose bounds/offset bugs and strict-validation differences between ICC readers.
- **Study notes**: Good candidate for validating tag-table walking, `A2B0` decoding, and CMYK channel-order assumptions.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qcolorspace/resources/HP_ZR30w.icc`
- **Purpose**: Real monitor ICC profile (HP Z30i) used as a realistic display-profile fixture.
- **Important symbols/config**: `mntr` class, RGB/XYZ profile with `rXYZ/gXYZ/bXYZ`, `rTRC/gTRC/bTRC`, `chrm`, `wtpt`, `chad`; includes `meta`/`dict` sections and EDID-derived strings.
- **Dependencies**: ICC v4-ish display profile parsing, multi-localized text (`mluc`), metadata/dictionary tag handling.
- **Integration role**: Tests Qt behavior with real-world monitor profiles, including non-essential metadata presence.
- **Risks**: Long metadata blocks and vendor/private keys can break parsers that assume only core tags.
- **Study notes**: Useful for checking whether Qt ignores unknown/vendor metadata safely while preserving core transform tags.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qcolorspace/resources/ProPhoto.jpg`
- **Purpose**: JPEG fixture with embedded ProPhoto/ROMM ICC profile for image+ICC extraction tests.
- **Important symbols/config**: JPEG APP segments include `ICC_PROFILE`; embedded profile identifies `ProPhoto RGB` / Kodak ROMM; file also carries large EXIF/XMP/Photoshop metadata blocks.
- **Dependencies**: JPEG metadata parsing, ICC extraction from APP segments, RGB profile conversion path.
- **Integration role**: Verifies Qt image loading keeps/uses embedded ICC in presence of heavy metadata.
- **Risks**: Large auxiliary metadata can mask ICC parsing bugs or trigger performance/pathological parsing behavior.
- **Study notes**: Good for testing “metadata-noise + valid ICC” scenarios and end-to-end color-managed decode.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qcolorspace/resources/Rec. ITU-R BT.2100 PQ.icc`
- **Purpose**: HDR profile fixture for Rec.2100 PQ workflows.
- **Important symbols/config**: Display-class RGB profile with `A2B0/B2A0`, `lumi`, `chad`, and `cicp`; `desc` is “Rec. ITU-R BT.2100 PQ”; Apple copyright.
- **Dependencies**: HDR transfer handling (PQ), ICC LUT/curve decoding, CICP-tag awareness, luminance metadata use.
- **Integration role**: Covers HDR-oriented profile ingestion and conversion behavior in Qt.
- **Risks**: HDR tags (`cicp`, `lumi`) and large curve tables can expose legacy assumptions tuned for SDR-only profiles.
- **Study notes**: Important for validating HDR signaling consistency vs transform content (CICP vs actual tables).

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qcolorspace/resources/VideoHD.icc`
- **Purpose**: Rec.709 HDTV profile fixture, likely Qt-generated, for video-oriented SDR transforms.
- **Important symbols/config**: `desc` = “HDTV (Rec. 709)”; includes both forward/inverse transforms (`A2B0`, `B2A0`) via `mAB`/`mBA`; minimal copyright text (`N/A`).
- **Dependencies**: Matrix/LUT hybrid transform parsing, Rec.709 transfer assumptions.
- **Integration role**: Tests video HD color conversions distinct from standard desktop sRGB.
- **Risks**: Minimal metadata plus custom-generated structure can uncover strict-profile-validation mismatches.
- **Study notes**: Compare conversion output against sRGB fixtures to ensure Rec.709-specific behavior is preserved.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qcolorspace/resources/sGrey-v4.icc`
- **Purpose**: Grayscale ICC v4 fixture for single-channel color management paths.
- **Important symbols/config**: `mntr` class, data space `GRAY`, PCS `XYZ`; tags include `kTRC`, `wtpt`, `chad`, `mluc` description (`sGrey`).
- **Dependencies**: Gray-profile parsing, 1-channel TRC evaluation, gray↔PCS conversion.
- **Integration role**: Ensures Qt handles grayscale ICC profiles correctly (often under-tested vs RGB).
- **Risks**: Channel-count assumptions in generic RGB code paths can fail on GRAY profiles.
- **Study notes**: Use to verify that gray TRC and white-point adaptation are applied without RGB-only shortcuts.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qcolorspace/resources/sRGB2014.icc`
- **Purpose**: Canonical sRGB fixture (ICC/IEC reference-style) for baseline regression.
- **Important symbols/config**: `desc` references IEC 61966-2-1 sRGB; standard tags `rXYZ/gXYZ/bXYZ`, `rTRC/gTRC/bTRC`, `wtpt`, `chad`, `meas`, `bkpt`, `tech`, `vued`.
- **Dependencies**: Standard ICC RGB parsing, TRC table decoding, chromatic adaptation use.
- **Integration role**: Ground-truth SDR profile for expected behavior and comparisons with non-sRGB profiles.
- **Risks**: Large TRC tables and extra reference/viewing tags may reveal parser implementations that only handle minimal tag sets.
- **Study notes**: Treat as baseline fixture for validating numeric stability and no-regression in common desktop color workflows.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qcolorspace/resources/sRGB_ICC_v4_Appearance.icc`
- **Purpose**: Complex ICC v4 appearance profile (Fuji Xerox) to stress advanced transform and rendering-intent handling.
- **Important symbols/config**: RGB→Lab profile with multiple transforms (`A2B0`, `A2B1`, `B2A0`, `B2A1`), `mAB`/`mBA` blocks, many `curv`/`para` tables, and private/extra signatures (e.g., `rig0`, `prmg`).
- **Dependencies**: Robust ICC v4 tag dispatch, multi-intent transform selection, large LUT/curve memory handling.
- **Integration role**: High-complexity fixture for parser resilience and intent-dependent conversion behavior.
- **Risks**: Very large/heterogeneous tag graph can trigger offset/size bugs, unknown-tag handling failures, and performance spikes.
- **Study notes**: Key file for testing “ignore unknown tags but keep valid transforms” and verifying intent mapping (`A2B0` vs `A2B1`, etc.).

