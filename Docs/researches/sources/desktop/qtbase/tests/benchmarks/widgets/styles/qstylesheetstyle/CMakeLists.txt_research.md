# Research: sources/desktop/qtbase/tests/benchmarks/widgets/styles/qstylesheetstyle/CMakeLists.txt

Source group: `group-017040-f21949554c0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/widgets/styles/qstylesheetstyle/CMakeLists.txt`

**Purpose**
- Declares a Qt benchmark target `tst_bench_qstylesheetstyle` for measuring QWidget stylesheet performance behavior.

**Important symbols/configuration**
- `qt_internal_add_benchmark(...)`: internal Qt build macro for benchmark binaries.
- Target name: `tst_bench_qstylesheetstyle`.
- `SOURCES`: only `main.cpp`.
- `LIBRARIES`: `Qt::Gui`, `Qt::Test`, `Qt::Widgets`.

**Dependencies**
- Build-time coupling to Qt’s internal test/benchmark infrastructure and widget stack.
- Runtime benchmark behavior depends on QtTest benchmark harness (`QBENCHMARK`) implemented in source.

**Integration role**
- Registers this benchmark in QtBase’s widget/style benchmark suite so it can be built and run with other performance tests.

**Risks**
- Uses internal CMake macro (`qt_internal_add_benchmark`), so external/non-Qt-internal builds may not be portable without adaptation.

**Study notes**
- This file is minimal; most meaningful behavior is in `main.cpp`.
- Library linkage indicates benchmark exercises UI/style code paths, not pure parsing-only logic.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/widgets/styles/qstylesheetstyle/main.cpp`

**Purpose**
- Implements QtTest benchmarks to measure cost of repeatedly applying stylesheets to widget hierarchies under several conditions:
  - trivial CSS,
  - non-trivial selector/property CSS,
  - large grid widget trees with per-object-name rules,
  - with/without event processing and with optional visible window.

**Important symbols/configuration**
- Test class: `tst_qstylesheetstyle : QObject`, `Q_OBJECT`.
- Benchmark slots:
  - `empty()`, `empty_events()`: apply comment-only stylesheet; isolates baseline `setStyleSheet` overhead.
  - `simple()`, `simple_events()`: apply `simple_css` containing multiple selectors/properties.
  - `grid_data()`: data-driven params `{events, show, N}` for `N = 5..25 step 5`.
  - `grid()`: constructs `N x N` labels, per-label object names, large generated stylesheet, benchmarks applying it.
- Helper:
  - `buildSimpleWidgets()`: fixed mixed-widget layout used by `empty/simple` tests.
- Harness macros/APIs:
  - `QBENCHMARK`, `QFETCH`, `QTest::addColumn`, `QTest::newRow`, `QTEST_MAIN`.
- Anti-cache variation:
  - appends incrementing CSS comment (`/*i*/`) each iteration so each `setStyleSheet` gets a distinct string.

**Dependencies**
- Qt Widgets types (`QWidget`, `QGridLayout`, `QLabel`, `QPushButton`, etc.).
- QtTest for benchmark/data-driven test infra and window exposure waits.
- Event loop interaction via `QApplication::processEvents()` / `qApp->processEvents()`.

**Integration role**
- Serves as a micro/macro benchmark source for Qt stylesheet engine cost under realistic widget trees and UI lifecycle states (hidden vs shown, event pumping enabled/disabled).

**Risks**
- Results are sensitive to environment (window system/compositor/CPU load), especially `show` + `qWaitForWindowExposed`.
- `qWait(30)` introduces timing variability and potential nondeterminism across platforms.
- Memory/CPU scale grows with `N^2` widgets and generated CSS rules; upper cases may dominate suite runtime.
- The file comment mentions `QRect/QRectF`, which appears stale/mismatched to actual stylesheet benchmark content.

**Study notes**
- Distinct benchmarks separate parsing/apply cost from full event/render side effects.
- `grid()` is the key stress case: object-name selectors force many targeted rules, approximating heavy style invalidation/repolish paths.
- Data rows (`simple--`, `events--`, `show--`) encode scenario intent and widget count (`n*n`) in row names for report readability.

