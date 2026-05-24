# Research: sources/desktop/qtbase/tests/auto/gui/image/qicon/styles/commonstyle/images/standardbutton-open-128.png

Source group: `group-016139-8007207b5a13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/styles/commonstyle/images/standardbutton-open-128.png`
- **Purpose:** Golden PNG asset for the **Open** standard button at 128px in Qt GUI icon/style tests.
- **Important data/config:** `IHDR` indicates `128x128`, `8-bit`, `RGBA` (color type 6).
- **Dependencies:** Consumed by Qt test infrastructure via PNG decoding (`QImage`/icon loading path), plus filesystem/resource lookup.
- **Integration role:** High-resolution reference image for style/icon verification in `qicon` commonstyle test set.
- **Risks:** Binary image diffs are opaque in code review; metadata/encoding changes can cause noisy test fixture churn.
- **Study notes:** No obvious textual metadata beyond core PNG chunks in snippet; treat as canonical raster fixture.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/styles/commonstyle/images/standardbutton-open-16.png`
- **Purpose:** 16px **Open** icon fixture for small-size standard button tests.
- **Important data/config:** `16x16`, `8-bit RGBA`; includes `sBIT` and `tEXt Software=www.inkscape.org`.
- **Dependencies:** PNG reader behavior and any pixel-exact comparison harness in Qt autotests.
- **Integration role:** Baseline expected rendering at minimal UI icon size (often most sensitive to aliasing/pixel shifts).
- **Risks:** Tiny icons are brittle under any redraw/re-export; single-pixel differences frequently break snapshot-like checks.
- **Study notes:** Inkscape export provenance suggests designer-tool pipeline consistency matters.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/styles/commonstyle/images/standardbutton-open-32.png`
- **Purpose:** 32px **Open** icon reference for medium-size style tests.
- **Important data/config:** `32x32`, `8-bit RGBA`.
- **Dependencies:** Same Qt image loading and comparison path as other size variants.
- **Integration role:** Bridges small (16) and larger (64/128) expectations; validates scale-specific artwork, not runtime scaling only.
- **Risks:** If tests expect distinct per-size art, replacing with auto-resized derivatives can regress intended appearance.
- **Study notes:** Filename convention (`standardbutton-open-<size>.png`) is a key lookup contract.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/styles/commonstyle/images/standardbutton-open-64.png`
- **Purpose:** 64px **Open** icon fixture.
- **Important data/config:** `64x64`, `8-bit RGBA`; has `sRGB`, `pHYs` (2835 px/m ≈ 72 DPI), and XMP `tiff:Orientation=1`.
- **Dependencies:** PNG gamma/color handling and metadata tolerance in test environment.
- **Integration role:** Higher-resolution baseline where antialiasing and color-profile handling can surface.
- **Risks:** Presence of color/profile/metadata chunks can create cross-tool differences if assets are re-saved.
- **Study notes:** Metadata-rich compared with smaller files; normalize export settings before updating fixtures.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/styles/commonstyle/images/standardbutton-save-128.png`
- **Purpose:** Golden PNG asset for the **Save** standard button at 128px.
- **Important data/config:** `128x128`, `8-bit RGBA`.
- **Dependencies:** Qt PNG decoder and icon/style test harness.
- **Integration role:** Large-size counterpart to `open` set; supports testing of standard button semantic icon mapping.
- **Risks:** Visual regressions may slip in if only one semantic set (`open` vs `save`) is updated.
- **Study notes:** Keep `open`/`save` families synchronized across size matrix when modifying fixtures.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/styles/commonstyle/images/standardbutton-save-16.png`
- **Purpose:** 16px **Save** icon fixture.
- **Important data/config:** `16x16`, `8-bit RGBA`; includes `sBIT` and Inkscape software text chunk.
- **Dependencies:** Pixel-exact comparison sensitivity at smallest icon tier.
- **Integration role:** Validates small-icon standard-button mapping for save action.
- **Risks:** Hand-edited/re-exported tiny assets can introduce blurring or edge shifts that fail tests.
- **Study notes:** Likely exported in same toolchain as other small icons; preserve pipeline for deterministic outputs.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/styles/commonstyle/images/standardbutton-save-32.png`
- **Purpose:** 32px **Save** icon baseline.
- **Important data/config:** `32x32`, `8-bit RGBA`.
- **Dependencies:** Qt image IO + style test loader.
- **Integration role:** Mid-size expected output for save button styling checks.
- **Risks:** Inconsistent updates across sizes can mask whether failures are artwork drift vs lookup/config bugs.
- **Study notes:** Naming and size granularity suggest tests may request exact files rather than runtime-scaled alternatives.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/styles/commonstyle/images/standardbutton-save-64.png`
- **Purpose:** 64px **Save** icon reference fixture.
- **Important data/config:** `64x64`, `8-bit RGBA`; includes `sRGB`, `pHYs` (~72 DPI), XMP orientation metadata.
- **Dependencies:** Metadata-aware/agnostic behavior in PNG processing and test comparison logic.
- **Integration role:** High-detail save-icon baseline complementary to open-icon 64 variant.
- **Risks:** Metadata chunk differences (even with same pixels) can create fixture noise if tooling compares binaries, not decoded pixels.
- **Study notes:** If test failures appear platform-specific, inspect color-management and PNG chunk preservation first.

