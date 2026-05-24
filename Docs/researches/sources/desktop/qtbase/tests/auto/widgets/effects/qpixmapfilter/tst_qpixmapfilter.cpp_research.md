# Research: sources/desktop/qtbase/tests/auto/widgets/effects/qpixmapfilter/tst_qpixmapfilter.cpp

Source group: `group-016714-eea8c01b5a24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/effects/qpixmapfilter/CMakeLists.txt`
- **Purpose**: Defines the `tst_qpixmapfilter` auto-test target for Qt Widgets pixmap filter behavior.
- **Important symbols/config**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` bootstraps a standalone test project.
  - `find_package(Qt6BuildInternals ... STANDALONE_TEST)` enables Qt internal test infra when built outside full Qt tree.
  - `qt_internal_add_test(tst_qpixmapfilter ...)` registers the test with source `tst_qpixmapfilter.cpp`.
  - Linked libs include both public and private modules: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**: CMake >= 3.16 (standalone path), Qt build internals, Qt private APIs.
- **Integration role**: Connects this test into Qt’s internal auto-test pipeline; private link targets indicate coverage of non-public filter internals.
- **Risks**:
  - Reliance on private Qt modules can break with internal refactors.
  - Standalone-vs-in-tree branching may hide config issues until CI matrix coverage.
- **Study notes**: This file is purely wiring; behavior assertions live entirely in `tst_qpixmapfilter.cpp`.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/effects/qpixmapfilter/noise.png`
- **Purpose**: Test fixture image used as non-trivial source input for filter draw/process tests.
- **Important symbols/config**:
  - PNG header indicates **64x64** image (`IHDR ... 0x40 x 0x40`), 8-bit truecolor (`color type 2`).
- **Dependencies**: Loaded by filename `"noise.png"` in test code, so runtime working directory/resource layout must make it discoverable.
- **Integration role**: Provides varied per-pixel content so filter transforms can be validated meaningfully (instead of flat-color edge cases).
- **Risks**:
  - External-file fixture dependence can fail if test data path setup changes.
  - Exact expected behavior implicitly tied to this specific image content.
- **Study notes**: Binary blob only; pixel semantics are inferred from usage, not directly human-reviewable here.

---

### FILE: `sources/desktop/qtbase/tests/auto/widgets/effects/qpixmapfilter/tst_qpixmapfilter.cpp`
- **Purpose**: Verifies correctness of `QPixmapFilter` family behavior (colorize, convolution, drop shadow, blur handling) including geometry expansion and pixel output.
- **Important symbols/config**:
  - Test class: `tst_QPixmapFilter : QObject` with QtTest slots.
  - Custom extension check: `CustomFilter : QPixmapFilter` with `Type = UserFilter + 1`, validates default `type()`, `boundingRectFor()`, and `draw()`.
  - Core filter classes under test:
    - `QPixmapColorizeFilter`
    - `QPixmapConvolutionFilter`
    - `QPixmapDropShadowFilter`
  - Internal function under test via forward declaration:
    - `qt_blurImage(QImage&, qreal, bool, int)` in `QT_BEGIN_NAMESPACE`.
  - Entry: `QTEST_MAIN(tst_QPixmapFilter)`.
- **Dependencies**:
  - QtTest (`<QTest>`), painting/image stack (`QPixmap`, `QImage`, `QPainter`).
  - Private header: `<private/qpixmapfilter_p.h>` (non-public API dependency).
  - Fixture file: `"noise.png"`.
- **Integration role**:
  - Regression suite for widget effect rendering math and pixel transformation invariants.
  - Guards behavior of both API-level filters and private blur helper handling of `Format_Indexed8` and `devicePixelRatio`.
- **Risks**:
  - Many exact per-channel `QCOMPARE` assertions are strict; potential fragility across backend/platform changes.
  - File-path dependency on `noise.png`.
  - Private API usage (`qpixmapfilter_p.h`, `qt_blurImage`) increases churn risk from internal refactors.
  - Some loops intentionally avoid border pixels (`height()-1`, start index offsets), so boundary behavior is only partially covered.
- **Study notes**:
  - Key behavioral contracts encoded:
    - Colorize with grayscale target color enforces `R==G==B`.
    - Strength blending (`0.3` with red source + blue target) expects fixed channel outputs `(206,26,75)`.
    - Convolution `boundingRectFor()` expands by kernel size-dependent deltas.
    - Drop shadow bounding rectangle depends on blur radius + signed offset.
    - `qt_blurImage` must preserve DPR and handle transpose size swap correctly.
  - For deeper understanding, next file to inspect is the implementation behind `qpixmapfilter_p.h` and blur internals used by `qt_blurImage`.

