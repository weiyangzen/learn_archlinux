# Research: sources/desktop/qtbase/tests/auto/gui/image/qimage/CMakeLists.txt

Source group: `group-016146-b3d195fd504e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/image/qimage/.gitignore`
- **Purpose:** Ignore local test binary `tst_qimage` from source control.
- **Important symbols/config:** Single entry `tst_qimage`.
- **Dependencies:** None.
- **Integration role:** Keeps the `qimage` test directory clean when building/running this autotest locally.
- **Risks:** If build artifacts use different names/locations, extra generated files may still appear unignored.
- **Study notes:** Very targeted ignore; assumes standard Qt test target naming.

### `sources/desktop/qtbase/tests/auto/gui/image/qimage/CMakeLists.txt`
- **Purpose:** Defines and wires the `tst_qimage` Qt autotest target.
- **Important symbols/config:**
  - Standalone-test bootstrap guarded by `QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`.
  - `file(GLOB_RECURSE ... images/*)` collects image/ICC fixture data into `TESTDATA`.
  - `qt_internal_add_test(tst_qimage ...)` with `tst_qimage.cpp`.
  - Links `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.
  - Platform extensions: `gdi32,user32` (Windows), `FWCoreGraphics` (Apple).
- **Dependencies:** Qt internal CMake API + private Qt modules and OS graphics libs.
- **Integration role:** Registers the test in QtBase CI and ensures runtime fixtures are deployed.
- **Risks:** Recursive glob can hide fixture drift (new/removed files not explicitly reviewed).
- **Study notes:** Private-module linkage indicates this test validates internal conversion/render paths, not just public API.

### `sources/desktop/qtbase/tests/auto/gui/image/qimage/tst_qimage.cpp`
- **Purpose:** Large regression and behavior suite for `QImage` lifecycle, pixel formats, conversion, scaling, transforms, metadata, and platform interop.
- **Important symbols/config:**
  - Test class `tst_QImage` with extensive `private slots` and Qt Test data-driven `_data()` patterns.
  - Helper symbols: `formatToString`, `rand8`, `count`, `cleanupFunction`, `monoPixmap`.
  - Fixture root `m_prefix(QFINDTESTDATA("images/"))`.
  - Conditional blocks for Darwin (`to/from CGImage`) and Windows (`to/from HBITMAP`), plus feature guards (`QT_NO_*`, raster FP/64-bit, endianness).
  - Uses internal APIs/headers: `qcmyk_p.h`, `qimage_p.h`, `qdrawhelper_p.h`, and external `qt_imageTransform`.
- **Dependencies:**
  - QtTest + QtGui image stack (`QImage`, `QImageReader`, `QPainter`, `QColorSpace`, `QTransform`, etc.).
  - Test data files (multiple image formats, EXIF samples, ICC profiles like `CGATS001Compat-v2-micro.icc`, `VideoHD.icc`).
  - OS-specific graphics subsystems.
- **Integration role:**
  - Core quality gate for `QImage` correctness/performance-sensitive behavior.
  - Covers historical bug regressions (`QTBUG-*`) and edge cases (huge/wide images, stride alignment, premultiplied alpha rules, metadata propagation, in-place move/convert behavior).
  - Exercises both public API expectations and internal conversion paths.
- **Risks:**
  - Heavy/large-image tests may be memory- and architecture-sensitive.
  - Private-header reliance can make tests brittle during internal refactors.
  - Some assertions use tolerance/masking; subtle precision changes can cause platform-specific differences.
  - Platform-conditional coverage means behavior can regress outside the current CI OS mix.
- **Study notes:**
  - Good map of `QImage` invariants: detach/copy semantics, pointer stability in move-based in-place operations, metadata passthrough across transformations.
  - Data-driven conversion matrices (`convertToFormat_data`, `genericRgbConversion_data`, color-space suites) are key references for expected pixel semantics.
  - EXIF and ICC tests document integration between decoding, orientation transforms, and color management paths.

