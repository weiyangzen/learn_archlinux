# Research: sources/desktop/qtbase/tests/benchmarks/gui/text/qfontmetrics/CMakeLists.txt

Source group: `group-016985-032f4b450dcb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/text/qfontmetrics/CMakeLists.txt`

### Purpose
Defines a Qt benchmark target `tst_bench_QFontMetrics` for measuring `QFontMetrics` behavior/perf.

### Important symbols/configuration
- `qt_internal_add_benchmark(tst_bench_QFontMetrics ...)`
- `SOURCES: main.cpp`
- `LIBRARIES: Qt::Gui, Qt::Test`

### Dependencies
- Build-system macro from Qt’s internal CMake API.
- Runtime/test linkage to GUI/font stack (`Qt::Gui`) and benchmark harness (`Qt::Test`).

### Integration role
- Registers this benchmark into QtBase’s benchmark suite so it runs with other GUI text perf tests.

### Risks / observations
- Minimal config; main risk is indirect: benchmark validity depends entirely on `main.cpp` methodology.
- Uses internal Qt CMake macro, so portability outside Qt’s build system is limited.

### Study notes
- Good entry point for understanding how Qt wires benchmark binaries: compare with sibling benchmark `CMakeLists.txt` files.


## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/text/qfontmetrics/main.cpp`

### Purpose
Implements microbenchmarks for:
1. Cost of constructing `QFontMetrics` for a modified font.
2. Cost of calling `QFontMetrics::height()` on an already-constructed metrics object.

### Important symbols/configuration
- Test class: `tst_QFontMetrics : QObject` with `Q_OBJECT`.
- Benchmark slots:
  - `fontmetrics_create()`
  - `fontmetrics_create_once_loaded()`
  - `fontmetrics_height()`
  - `fontmetrics_height_once_loaded()`
- Utility method: `testQFontMetrics(const QFontMetrics&)` calls `fm.height()`.
- Benchmark harness:
  - `QBENCHMARK { ... }` for timed region.
  - `QTEST_MAIN(tst_QFontMetrics)` test entry point.
- Font setup pattern:
  - `QGuiApplication::font()`
  - `setBold(true)`
  - `setPointSize(pointSize * 1.5)`

### Dependencies
- Qt Core object model (`QObject`).
- Qt GUI text/font APIs (`QFont`, `QFontMetrics`, `QGuiApplication`).
- Qt Test framework (`qtest.h`, `QBENCHMARK`, `QTEST_MAIN`).

### Integration role
- Contributes GUI text performance regression signals to Qt’s benchmark infrastructure.
- Focuses on “once-off per font configuration” costs, as stated in comments.

### Risks / observations
- `fontmetrics_create()` and `fontmetrics_create_once_loaded()` currently have identical bodies; same for `height` pair structure.  
  - If “once_loaded” is intended to model warm-cache/font-engine-loaded behavior, this distinction is not explicit in code.
- `setPointSize(pointSize * 1.5)` mixes int and floating literal; implicit truncation may occur when assigned back to integer point size.
- `Q_UNUSED(fontHeight)` correctly prevents optimizer removing measured call effects in helper.

### Study notes
- To understand benchmark semantics, inspect Qt Test `QBENCHMARK` iteration/warmup behavior.
- Compare with other text benchmarks to see whether “once_loaded” naming usually includes explicit preloading/setup.

