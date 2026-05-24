# Research: sources/desktop/qtbase/tests/auto/gui/image/qpixmap/tst_qpixmap.cpp

Source group: `group-016169-2d711cd885cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qpixmap` in this test directory.
- **Important symbols/config**: Single ignore pattern: `tst_qpixmap`.
- **Dependencies**: None at runtime; tied to local build artifact naming.
- **Integration role**: Keeps repo clean when building/running `qtbase` auto tests locally.
- **Risks**: If executable naming changes (toolchain/config suffixes), new artifacts may be unignored.
- **Study notes**: Minimal but useful signal that the test target name is expected to be `tst_qpixmap`.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qpixmap` Qt GUI auto-test, including test data/resource packaging and platform-conditional link deps.
- **Important symbols/configuration**:
  - Standalone test bootstrap guard:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` + `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test data collection via `file(GLOB_RECURSE ...)` for:
    - `convertFromImage/*`, `convertFromToHICON/*`, `loadFromData/*`, `images/*`.
  - Test target:
    - `qt_internal_add_test(tst_qpixmap ...)`
    - Links `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.
  - Resource embedding:
    - `qt_internal_add_resource(tst_qpixmap "qpixmap" PREFIX "/" FILES ... )`
    - Explicit list of PNG/GIF/JPG/ICO fixtures.
  - Conditional extensions:
    - If `Qt::Widgets` target exists: add `Qt::Widgets`, `Qt::WidgetsPrivate`.
    - On `WIN32`: add `gdi32`, `user32`.
- **Dependencies**:
  - Qt internal CMake APIs (`qt_internal_add_test`, `qt_internal_add_resource`, `qt_internal_extend_target`).
  - Private Qt modules (`CorePrivate`, `GuiPrivate`, optional `WidgetsPrivate`).
  - Windows GDI/User APIs for Win-specific conversion tests.
- **Integration role**: Build-system contract for making `tst_qpixmap.cpp` executable with deterministic fixture availability both as filesystem testdata and qrc resources.
- **Risks**:
  - `GLOB_RECURSE` may silently include unintended files or miss renamed paths until reconfigure.
  - Heavy dependence on private Qt targets can break with internal refactors.
  - Resource list is manual; drift between list and actual fixtures can cause runtime test failures.
- **Study notes**:
  - This file is key for understanding where runtime fixture paths come from (`QFINDTESTDATA` vs `:/` resources).
  - Platform-conditioned linkage directly maps to `#if defined(Q_OS_WIN)` test blocks in source.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/tst_qpixmap.cpp`
- **Purpose**: Comprehensive regression/behavior test suite for `QPixmap`/`QBitmap` conversion, copy semantics, masks, loading, transforms, DPR handling, threading constraints, and Windows interop.
- **Important symbols/configuration**:
  - Test class: `tst_QPixmap : QObject` with many `private slots` as test cases.
  - Bootstrapping:
    - `m_prefix`, `m_convertFromImage`, `m_loadFromData` initialized with `QFINDTESTDATA(...)`.
    - `initTestCase()` verifies fixture discovery and temp dir validity.
  - Helper comparators:
    - `lenientCompare(QPixmap, QPixmap)` with depth-dependent RGB threshold.
    - `compareImages(QImage, QImage)` (Windows path) with small fuzz tolerance.
  - Major behavior clusters:
    - `fromImage*`, `convertFromImage*`: format conversion and detach/copy-on-write semantics.
    - `scroll_data/scroll`: validates region exposure and cacheKey mutation behavior.
    - `fill*`, `mask*`, `setGetMask*`, `createMaskFromColor`: alpha/bitmap/mask correctness.
    - `cacheKey`, `copy`, `move`, `toImageDeepCopy`: implicit sharing and identity semantics.
    - `dprPassthrough`, `devicePixelRatio`, `deviceIndependentSize`: high-DPI propagation/invariants.
    - `load*`, `fromImageReader*`, `loadAsBitmapOrPixmap`: file/data/stream ingestion and failure modes.
    - `onlyNullPixmapsOutsideGuiThread`: expected warning/null behavior without threaded pixmap capability.
    - `toWinHBITMAP/fromWinHBITMAP/toWinHICON/fromWinHICON`: Win32 conversion roundtrips.
  - Entry point: `QTEST_MAIN(tst_QPixmap)`.
- **Dependencies**:
  - Public Qt GUI stack: `QPixmap`, `QBitmap`, `QImage`, `QImageReader`, `QPainter`, `QTest`.
  - Private/QPA internals: `qplatformpixmap.h`, `qplatformintegration.h`, `qguiapplication_p.h`, `qdrawhelper_p.h`.
  - Optional widgets (`QSplashScreen`) when `QT_NO_WIDGETS` is not defined.
  - Win32 APIs and Qt GUI export shims when `Q_OS_WIN`.
- **Integration role**:
  - Serves as guardrail for Qt GUI backend behavior and historical bug regressions (`QTBUG-*`, task IDs).
  - Exercises both generic API contracts and backend/platform-specific implementation details.
  - Aligns with CMake-provided fixture resources and optional module/platform link conditions.
- **Risks**:
  - Fragility from environment/backend variance:
    - Display depth, raster-vs-nonraster pixmap class, platform capabilities.
  - Relies on warning text exact match in threading test; message changes can break tests.
  - Uses private APIs and internal assumptions (`cacheKey` relationships, detach behavior) that may shift.
  - Tolerance-based pixel comparisons can hide subtle rendering regressions or produce flaky edge failures.
- **Study notes**:
  - Good map of `QPixmap` implicit-sharing semantics and when detach is expected.
  - Distinguishes resource loading paths (`:/...`) from filesystem fixtures (`QFINDTESTDATA`).
  - Win-specific sections are isolated and depend on CMake `WIN32` linkage plus native handles lifecycle discipline.


