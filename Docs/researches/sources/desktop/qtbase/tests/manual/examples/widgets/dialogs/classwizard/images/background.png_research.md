# Research: sources/desktop/qtbase/tests/manual/examples/widgets/dialogs/classwizard/images/background.png

Source group: `group-017110-5d353ca1eaba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/widgets/dialogs/classwizard/images/background.png`
- **Purpose**: Wizard background art asset.
- **Important symbols/config**: PNG `220x380`, `8-bit RGBA`, chunk pattern `IHDR/IDAT/IEND` (truecolor+alpha, no palette chunk).
- **Dependencies**: Registered in `classwizard.qrc`; included in CMake resource list (`CMakeLists.txt`) and qmake resource list (`classwizard.pro`).
- **Integration role**: Loaded as `QWizard::BackgroundPixmap` in `classwizard.cpp` (`setPixmap(..., QPixmap(":/images/background.png"))` at line 20).
- **Risks**: Background slot expects a tall image; changing aspect/alpha handling can hurt legibility of overlaid UI.
- **Study notes**: Since this one is RGBA (unlike most others), it is the likely transparency-heavy asset in this set.

### `sources/desktop/qtbase/tests/manual/examples/widgets/dialogs/classwizard/images/banner.png`
- **Purpose**: Top banner image for wizard UI.
- **Important symbols/config**: PNG `500x75`, `8-bit colormap` (indexed), chunk pattern `IHDR/PLTE/IDAT/IEND`.
- **Dependencies**: Same resource pipeline (`classwizard.qrc`, CMake `qt_add_resources`, qmake `RESOURCES`).
- **Integration role**: Loaded as `QWizard::BannerPixmap` in `classwizard.cpp` line 19.
- **Risks**: Indexed palette can show banding/color shifts if later edited/exported incorrectly; width/height are tuned for banner slot.
- **Study notes**: No `tRNS` chunk detected, so transparency is not palette-alpha based here.

### `sources/desktop/qtbase/tests/manual/examples/widgets/dialogs/classwizard/images/logo1.png`
- **Purpose**: First page/logo variant for wizard flow.
- **Important symbols/config**: PNG `64x64`, `8-bit colormap`, with `tRNS` (`IHDR/PLTE/tRNS/IDAT/IEND`) indicating palette transparency.
- **Dependencies**: Packed via `classwizard.qrc` and build resource lists.
- **Integration role**: Loaded as `QWizard::LogoPixmap` in `classwizard.cpp` line 193.
- **Risks**: Palette+`tRNS` assets are easy to break during re-export (alpha edges can degrade).
- **Study notes**: Small fixed-size icon; replacements should preserve 64x64 and transparency semantics.

### `sources/desktop/qtbase/tests/manual/examples/widgets/dialogs/classwizard/images/logo2.png`
- **Purpose**: Second logo variant used later in wizard pages.
- **Important symbols/config**: PNG `64x64`, `8-bit colormap` + `tRNS` transparency.
- **Dependencies**: Same Qt resource registration chain.
- **Integration role**: Loaded as `QWizard::LogoPixmap` in `classwizard.cpp` line 257.
- **Risks**: Same as `logo1`; indexed palette and transparent index handling can regress visually across toolchains.
- **Study notes**: Structure/chunks match `logo1`/`logo3`, suggesting coordinated variant set.

### `sources/desktop/qtbase/tests/manual/examples/widgets/dialogs/classwizard/images/logo3.png`
- **Purpose**: Third logo variant for another wizard stage/page.
- **Important symbols/config**: PNG `64x64`, indexed color + `tRNS`.
- **Dependencies**: Qt resource system via `.qrc` and build files.
- **Integration role**: Loaded as `QWizard::LogoPixmap` in `classwizard.cpp` line 336.
- **Risks**: If one logo is replaced without matching style/palette assumptions, page-to-page visual consistency breaks.
- **Study notes**: Treat `logo1/2/3` as a linked trio, not independent random icons.

### `sources/desktop/qtbase/tests/manual/examples/widgets/dialogs/classwizard/images/watermark1.png`
- **Purpose**: First watermark/side art for wizard pages.
- **Important symbols/config**: PNG `168x375`, `8-bit colormap`, chunk pattern `IHDR/PLTE/IDAT/IEND` (no `tRNS`).
- **Dependencies**: Bundled through `classwizard.qrc` + CMake/qmake resources.
- **Integration role**: Loaded as `QWizard::WatermarkPixmap` in `classwizard.cpp` line 170.
- **Risks**: Tall narrow dimensions likely tuned to watermark region; resizing/cropping can clip or distort layout.
- **Study notes**: Palette-based format keeps file smaller but limits color fidelity versus RGBA.

### `sources/desktop/qtbase/tests/manual/examples/widgets/dialogs/classwizard/images/watermark2.png`
- **Purpose**: Alternate watermark image for later page(s).
- **Important symbols/config**: PNG `168x375`, `8-bit colormap`, `IHDR/PLTE/IDAT/IEND`.
- **Dependencies**: Same Qt resource pipeline.
- **Integration role**: Loaded as `QWizard::WatermarkPixmap` in `classwizard.cpp` line 378.
- **Risks**: Asset pair (`watermark1/2`) should stay dimensionally aligned to avoid per-page layout shifts.
- **Study notes**: Parallel structure to `watermark1` indicates intended swap/variation, not a generic fallback.

**Cross-file integration summary**
- All seven files are embedded resource assets (`:/images/...`) declared in `classwizard.qrc`, and also listed in both `CMakeLists.txt` and `classwizard.pro`.
- `classwizard.cpp` is the effective integration surface via `QWizard::BannerPixmap`, `BackgroundPixmap`, `LogoPixmap`, and `WatermarkPixmap`.

