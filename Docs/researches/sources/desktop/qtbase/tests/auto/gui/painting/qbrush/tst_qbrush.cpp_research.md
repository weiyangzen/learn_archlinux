# Research: sources/desktop/qtbase/tests/auto/gui/painting/qbrush/tst_qbrush.cpp

Source group: `group-016230-130dd887cb73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/painting/qbrush/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qbrush` in this test directory.
- **Important symbols/config**: Single ignore entry `tst_qbrush`.
- **Dependencies**: Indirectly tied to local build outputs from CMake/Qt test tooling.
- **Integration role**: Keeps source tree clean during local/in-tree test builds.
- **Risks**: Minimal; if executable naming changes, stale artifacts may stop being ignored.
- **Study notes**: Confirms this directory is meant to build a standalone test binary.

### `sources/desktop/qtbase/tests/auto/gui/painting/qbrush/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qbrush` auto test target.
- **Important symbols/config**:
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
  - Test target:
    - `qt_internal_add_test(tst_qbrush ...)`
    - Source: `tst_qbrush.cpp`
    - Link libs: `Qt::Gui`, `Qt::GuiPrivate`
- **Dependencies**:
  - Public GUI APIs (`Qt::Gui`)
  - Private GUI internals (`Qt::GuiPrivate`) for internal behavior checks.
- **Integration role**: Registers this suite in QtBase’s auto-test infrastructure; supports both in-tree and standalone test builds.
- **Risks**:
  - Reliance on `Qt::GuiPrivate` increases fragility across internal refactors.
  - Build behavior depends on global Qt build flags; mis-set flags can break standalone execution.
- **Study notes**: The private linkage signals intentional coverage of behavior not fully exposed by public API contracts.

### `sources/desktop/qtbase/tests/auto/gui/painting/qbrush/tst_qbrush.cpp`
- **Purpose**: Regression/behavior test suite for `QBrush` and related gradient/texture semantics (equality, serialization, setters, opacity, debug streaming).
- **Important symbols/config**:
  - Test class: `tst_QBrush` with QtTest slots.
  - Data-driven tests:
    - `operator_eq_eq_data()/operator_eq_eq()`
    - `stream_data()/stream()`
  - Gradient-focused checks:
    - `testQLinearGradientSetters`, `testQRadialGradientSetters`, `testQConicalGradientSetters`
    - `testQGradientCopyConstructor`
    - `gradientStops`, `gradientPresets`
  - Texture-focused checks:
    - `textures`, `textureBrushStream`, `textureBrushComparison`
  - Misc checks: `badStyles`, `swap`, `nullBrush`, `isOpaque`, `debug`.
  - Helper: free function `fill(QPaintDevice*)`.
  - Entry: `QTEST_MAIN(tst_QBrush)`.
- **Dependencies**:
  - QtTest (`QTest`, `QCOMPARE`, `QVERIFY`, data tables).
  - Qt GUI painting classes (`QBrush`, `QGradient` variants, `QPainter`, `QPixmap`, `QImage`, `QBitmap`).
  - Private header `private/qpixmap_raster_p.h` and `QRasterPlatformPixmap` for low-level pixmap/image comparison behavior.
- **Integration role**:
  - Guards API and behavioral contracts for brush handling inside Qt’s painting stack.
  - Verifies serialization compatibility and equality semantics across brush construction paths.
  - Covers edge-case assumptions used by other modules (explicit NaN stop behavior comment references SVG parsing dependency).
- **Risks**:
  - Use of C-style casts in `testQGradientCopyConstructor` (`(QLinearGradient*)&g`, etc.) depends on internal object layout assumptions.
  - Private API usage (`QRasterPlatformPixmap`) makes test sensitive to backend/internal implementation changes.
  - Texture comparisons account for format conversion differences; still potentially platform-sensitive if conversion semantics shift.
  - `badStyles` expectations encode current fallback behavior (`NoBrush`/`SolidPattern`) that may change with API evolution.
- **Study notes**:
  - Key behavioral contracts:
    - Brush equality includes transform state and texture/image equivalence.
    - Invalid gradient/texture brush styles are sanitized by constructors/setters.
    - Texture brush stream round-trip preserves `TexturePattern` and effective pixel content.
  - The NaN gradient stop test is a deliberate compatibility lock for SVG handling (`parseStopNode` dependency).

