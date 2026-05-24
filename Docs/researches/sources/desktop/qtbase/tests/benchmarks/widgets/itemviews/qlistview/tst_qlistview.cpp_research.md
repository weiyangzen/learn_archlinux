# Research: sources/desktop/qtbase/tests/benchmarks/widgets/itemviews/qlistview/tst_qlistview.cpp

Source group: `group-017034-178ed9fa3195`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/widgets/itemviews/qlistview/CMakeLists.txt`

### Purpose
Defines and registers the `tst_bench_qlistview` benchmark target in Qt’s internal benchmark suite for widget item views.

### Important symbols / configuration
- `qt_internal_add_benchmark(tst_bench_qlistview ...)`
  - Benchmark target name: `tst_bench_qlistview`
  - Source file: `tst_qlistview.cpp`
  - Linked modules:
    - `Qt::Gui`
    - `Qt::Test`
    - `Qt::Widgets`

### Dependencies
- Qt internal CMake API (`qt_internal_add_benchmark`)
- Qt modules required by the test implementation (`Gui`, `Test`, `Widgets`)

### Integration role
This file is the build-system entry point that makes the benchmark discoverable/executable as part of QtBase benchmark runs.

### Risks
- Minimal; mostly build wiring.
- If Qt internal CMake macros change, this target definition can break.
- Missing or changed module linkage would fail build or runtime initialization.

### Study notes
- This target is benchmark-oriented (not a functional unit test target).
- The name prefix `tst_bench_` aligns with Qt benchmark naming conventions.

---

## FILE: `sources/desktop/qtbase/tests/benchmarks/widgets/itemviews/qlistview/tst_qlistview.cpp`

### Purpose
Implements a micro-benchmark for `QListView::setCurrentIndex()` behavior under a large model with hidden rows, measuring index advancement cost in a realistic widget state.

### Important symbols / configuration
- Test class: `tst_QListView : public QObject`
- Benchmark slot: `benchSetCurrentIndex()`
- Dataset/model setup:
  - `QStandardItemModel sm(50000, 1);` (50k rows, 1 column)
- View setup:
  - `QListView lv;`
  - `lv.setModel(&sm);`
  - Hides every 100th row via `lv.setRowHidden(i, true);`
  - Initializes current index at `(0,0)`
  - `lv.show();` + `QVERIFY(QTest::qWaitForWindowExposed(&lv));`
- Benchmark body:
  - `QBENCHMARK_ONCE { ... }`
  - Loop increments current row by `+17` until `< rc - 20`

### Dependencies
- Qt Test framework: `qtest.h`, `QVERIFY`, `QBENCHMARK_ONCE`, `QTEST_MAIN`
- Widgets/model classes: `QListView`, `QStandardItemModel`
- GUI event/exposure dependency: `QTest::qWaitForWindowExposed`

### Integration role
Acts as a performance regression probe in QtBase benchmarks for item-view navigation/update cost, especially with large models and mixed visible/hidden rows.

### Risks
- Environment sensitivity: window exposure and GUI backend can affect benchmark stability/noise.
- `QBENCHMARK_ONCE` means single-pass measurement; less robust against variance.
- Hidden rows and non-unit step (`+17`) create a specific path that may not generalize to all navigation patterns.
- Requires GUI-capable test environment (headless setups may need platform plugins/offscreen handling).

### Study notes
- The test intentionally exercises repeated `setCurrentIndex()` with growing row indices to stress selection/navigation internals.
- Hidden-row setup is important context: benchmark is not raw linear index set on fully visible data.
- Termination condition (`rc - 20`) avoids boundary edge behavior near model end.

