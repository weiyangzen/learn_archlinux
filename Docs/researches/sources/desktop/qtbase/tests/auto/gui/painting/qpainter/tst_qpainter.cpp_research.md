# Research: sources/desktop/qtbase/tests/auto/gui/painting/qpainter/tst_qpainter.cpp

Source group: `group-016239-9f3096d6984f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/.gitignore`
- **Purpose**: Keeps local/generated artifacts from this test out of VCS.
- **Important entries**:
  - `tst_qpainter` (built test executable)
  - `foo.png` (debug/output image produced by a test like `stateResetBetweenQPainters()`).
- **Dependencies / integration**: Works with test runtime side effects in `tst_qpainter.cpp`.
- **Risks**: If additional generated files (for example `dest.png`, `expected.png`) are not ignored globally, local runs may dirty working tree.
- **Study notes**: Confirms this suite intentionally writes image files during some checks/debugging.

## `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/CMakeLists.txt`
- **Purpose**: Defines and wires the `tst_qpainter` auto-test target and packages required test data.
- **Important configuration**:
  - Standalone-test bootstrap:
    - guarded by `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
    - uses `Qt6BuildInternals` with `STANDALONE_TEST`.
  - Test data collection via `file(GLOB_RECURSE ...)` for:
    - `drawEllipse/*`
    - `drawLine_rop_bitmap/*`
    - `drawPixmap_rop/*`
    - `drawPixmap_rop_bitmap/*`
    - explicit `task217400.png`
  - Target:
    - `qt_internal_add_test(tst_qpainter ...)`
    - source: `tst_qpainter.cpp`
    - libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`
  - Conditional extension when `Qt::Widgets` exists:
    - links `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies**: Qt test infrastructure + private Qt modules; optional Widgets backend.
- **Integration role**: Entry point that makes this suite runnable both in full Qt builds and standalone CI contexts.
- **Risks**:
  - `GLOB_RECURSE` can hide missing/renamed files until configure time.
  - Private module linkage increases sensitivity to internal API changes.
- **Study notes**: `task217400.png` is explicitly tracked as golden input for a regression test.

## `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/task217400.png`
- **Purpose**: Golden source image used by `drawImage_task217400()` regression test.
- **Integration role**:
  - Loaded through `QFINDTESTDATA("task217400.png")`.
  - Converted across several pixel formats and drawn with x-offsets to verify deterministic copy behavior.
- **Dependencies**: Runtime test-data lookup and successful deploy of this binary asset by CMake `TESTDATA`.
- **Risks**:
  - Corruption/missing packaging causes test to fail early (`QVERIFY(!src.isNull())`).
  - Any unintended re-encoding changes expected pixel values and can invalidate regression intent.
- **Study notes**: This file anchors a format-conversion + offset drawing correctness check, not visual quality.

## `sources/desktop/qtbase/tests/auto/gui/painting/qpainter/tst_qpainter.cpp`
- **Purpose**: Large QPainter regression/behavior suite covering rasterization, clipping, composition, gradients, transforms, formats, threading, and crash/fuzz regressions.
- **Important symbols/configuration**:
  - Test class: `tst_QPainter : QObject` with extensive `private slots`.
  - Metatype registration: `QGradientStops`, `QPainterPath`, `QImage::Format`, `QPainter::CompositionMode`.
  - Helper utilities:
    - `getPaintedPixels`, `getPaintedSize`, `verifyImage`, `diffColor`, `verifyOutlineFillConsistency`.
    - `qt_compose_alpha` expected-alpha model.
  - Platform/feature guards:
    - `#ifndef QT_NO_WIDGETS` for widget/graphics-view tests.
    - `TEST_FPE_EXCEPTIONS` + `FpExceptionChecker` for FP exception safety.
    - `QT_CONFIG(raster_64bit)` and `QT_CONFIG(raster_fp)` for HDR/RGB30 paths.
  - Custom engine harness:
    - `DummyPaintEngine` + message handler in `porterDuff_warning()` to validate warnings/feature gating.
- **Dependencies**:
  - Core Qt paint stack (`QPainter`, `QImage`, `QPixmap`, `QPainterPath`, gradients, transforms).
  - Qt Test framework (`QTest`, data-driven rows, `QCOMPARE`/`QVERIFY`).
  - Private headers (`qdrawhelper_p.h`) and private libs from CMake.
  - Optional GUI/widgets (`QGraphicsView`, `QWidget`) and font systems.
- **Integration role**:
  - Acts as a high-volume guardrail for `QtGui` painting behavior and many historically reported bugs (`task*`, `QTBUG*`, oss-fuzz references).
  - Exercises both correctness and “no crash/assert/FPE” stability under edge coordinates and transforms.
- **Risks / fragility points**:
  - Environment-sensitive checks (display depth, platform-specific raster differences) can require skips and may still be flaky.
  - Heavy use of exact pixel equality across many formats can break with backend rounding changes.
  - Private API use ties tests to internal implementation details.
  - Some tests rely on side-effect files (`foo.png`, `dest.png`, `expected.png`) and runtime data lookup.
- **Study notes**:
  - Read by thematic clusters: clipping, composition modes, format conversion, gradients, transforms, concurrency.
  - Bug-tagged tests are especially valuable for understanding historical failure modes and invariants.
  - Pay attention to tests that assert absence of crash/assert/FPE: they encode safety properties more than rendering aesthetics.

