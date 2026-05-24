# Research: sources/desktop/qtbase/tests/benchmarks/gui/painting/lancebench/tst_lancebench.cpp

Source group: `group-016976-1b88ae201f33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/painting/lancebench/CMakeLists.txt`

- **Purpose:** Defines the `tst_bench_lancebench` Qt benchmark target and packages painting baseline image assets into the test binary as Qt resources.
- **Important symbols/configuration:**
  - `qt_internal_add_benchmark(tst_bench_lancebench ...)` creates the benchmark executable.
  - Sources include local `tst_lancebench.cpp` plus shared baseline parser/executor code: `baseline/shared/paintcommands.{cpp,h}`.
  - `qt_internal_add_resource(... PREFIX "/" BASE "../../../../baseline/painting" FILES ...)` embeds many image files used by `.qps` painting scripts.
  - `qt_internal_extend_target(... CONDITION QT_FEATURE_opengl LIBRARIES Qt::OpenGL)` adds OpenGL linkage only when enabled.
- **Dependencies:**
  - Core libs: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Test`.
  - Optional: `Qt::OpenGL`.
  - Relies on baseline test assets under `tests/baseline/painting`.
- **Integration role:** Build-system bridge between benchmark harness and shared painting baseline content; ensures scripts/assets are available at runtime across raster/OpenGL runs.
- **Risks:**
  - Heavy use of relative paths (`../../../../...`) is fragile if test directory layout changes.
  - Resource list is manually maintained; missing/renamed files can silently break script-driven workloads.
- **Study notes:** For behavior-level understanding, pair this file with `paintcommands.*` and baseline `painting/scripts/*.qps`; this CMake file mainly wires inputs and feature-gated deps.

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/painting/lancebench/tst_lancebench.cpp`

- **Purpose:** Implements a data-driven Qt benchmark (`QBENCHMARK`) that replays `.qps` painting scripts on raster and optional OpenGL backends across multiple `QImage::Format` targets.
- **Important symbols/configuration:**
  - `tst_LanceBench` test object with `GraphicsEngine { Raster, OpenGL }`.
  - `initTestCase()`:
    - Locates baseline scripts via `QFINDTESTDATA("../../../../baseline/painting/scripts/text.qps")`.
    - Loads all readable `*.qps`, sorts them, stores command lines in `scripts` hash.
  - Per-format raster slots: `testRaster*_{data,run}` call `setupTestSuite()` + `runTestSuite(...)`.
  - OpenGL slots (guarded by `#ifndef QT_NO_OPENGL`):
    - `checkSystemGLSupport()` and `checkSystemCoreGLSupport()` validate context/FBO preconditions.
    - `testOpenGL_data()` / `testCoreOpenGL_data()` skip unsupported systems and blacklist `rasterops.qps`.
  - `runTestSuite(...)` creates either `QImage(800x800)` or GL `QOpenGLFramebufferObject(800x800, samples=4)`.
  - `paint(...)` configures `PaintCommands` (`ImageType` vs `OpenGLBufferType`), then benchmarks painter command replay.
- **Dependencies:**
  - Qt Test framework (`QTest`, `QFETCH`, `QBENCHMARK`, `QSKIP`, `QVERIFY`).
  - Qt GUI painting stack (`QPainter`, `QImage`, `QPaintDevice`).
  - Optional OpenGL classes (`QOpenGLContext`, `QOpenGLFramebufferObject`, `QOpenGLPaintDevice`, `QSurfaceFormat`).
  - Shared `paintcommands.h` command interpreter.
- **Integration role:** Execution harness that turns baseline script corpus into repeatable benchmark rows, enabling backend/format performance comparison in Qt’s benchmark suite.
- **Risks:**
  - Benchmark has no correctness assertions; it measures runtime only, so rendering regressions could pass unnoticed.
  - OpenGL path depends on system/driver support and may be environment-sensitive (context/FBO creation, multisampling).
  - `runTestSuite()` does not `QVERIFY(fbo.bind())` in the main GL run path (unlike precheck helpers), reducing failure visibility.
  - Script parsing uses newline split with `SkipEmptyParts`; empty-line semantics in `.qps` are discarded.
- **Study notes:**
  - Understand `PaintCommands` to interpret what each `.qps` workload stresses.
  - `filePath` is propagated into `PaintCommands`; likely relevant for relative asset/script references.
  - The `rendered` image is produced but not validated/persisted, reinforcing that this file is strictly a timing harness.

