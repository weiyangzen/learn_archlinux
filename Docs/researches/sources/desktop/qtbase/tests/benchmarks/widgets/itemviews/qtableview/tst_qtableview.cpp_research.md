# Research: sources/desktop/qtbase/tests/benchmarks/widgets/itemviews/qtableview/tst_qtableview.cpp

Source group: `group-017035-b78bada3f459`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/widgets/itemviews/qtableview/CMakeLists.txt`

**Purpose**
Defines a Qt benchmark test binary `tst_bench_qtableview` for QTableView performance scenarios.

**Important symbols/configuration**
- `qt_internal_add_benchmark(...)`: Qt-internal CMake helper to register a benchmark target.
- Target name: `tst_bench_qtableview`.
- Source list: `tst_qtableview.cpp`.
- Linked Qt modules:
  - `Qt::Gui`
  - `Qt::Test`
  - `Qt::Widgets`

**Dependencies**
- Qt build system internals (the `qt_internal_*` macro family).
- Qt Test benchmarking support (`QBENCHMARK`, `QBENCHMARK_ONCE`) from `Qt::Test`.
- Widget stack (`QTableView`, headers, model/view classes).

**Integration role**
- Hooks this benchmark into QtBase’s benchmark suite under widgets/itemviews.
- Ensures this test compiles and links with the GUI/widget/test runtime needed to measure rendering and model mutation paths.

**Risks**
- Uses Qt internal CMake macro, so it is not a standalone/public CMake pattern.
- Benchmark signal quality depends on runtime environment; CMake itself does not constrain that.

**Study notes**
- This file is intentionally minimal: almost all behavior is in `tst_qtableview.cpp`.
- For research runs, treat this as target wiring metadata, not logic.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/widgets/itemviews/qtableview/tst_qtableview.cpp`

**Purpose**
Implements microbenchmarks for `QTableView` focusing on:
- Span setup/render/selection cost.
- Model row/column insertion and removal under span/no-span conditions.
- Hidden-view column size-hint/resize behavior with large datasets.

**Important symbols/configuration**
- `QtTestTableModel : QAbstractTableModel`
  - Minimal mutable table model with `row_count`, `column_count`.
  - Overrides `rowCount`, `columnCount`, `data`, `insertRows/removeRows`, `insertColumns/removeColumns`.
  - `data()` returns formatted display/edit string `"[row,col,0]"`.
- `tst_QTableView` benchmark slots:
  - `spanInit`, `spanDraw`, `spanSelectColumn`, `spanSelectAll`
  - `rowInsertion/_data`, `rowRemoval/_data`
  - `columnInsertion/_data`, `columnRemoval/_data`
  - `sizeHintForColumnWhenHidden`
- `spanInit_helper(QTableView*)`
  - Creates deterministic mixed spans (small repeated spans + wide 50-column spans).
- Data-driven span cases:
  - `SpanList` (`QList<QRect>`) via `Q_DECLARE_METATYPE`.
  - `spansData()` defines “Without spans” and “With spans”.
- Benchmark macros:
  - `QBENCHMARK` for repeat timing loops.
  - `QBENCHMARK_ONCE` for one-shot operations (mutation scenarios).

**Dependencies**
- Qt Test: `qtest.h`, benchmark framework, data-driven test APIs (`QFETCH`, `addColumn`, `newRow`).
- Qt Widgets/View classes: `QTableView`, `QHeaderView`.
- Qt GUI paint path: `QImage`, `QPainter`, `render()`.
- Item model classes: `QAbstractTableModel`, `QStandardItemModel`, `QStandardItem`.

**Integration role**
- Exercises QTableView internals that are historically performance-sensitive:
  - span bookkeeping
  - selection across spanned cells
  - geometry recalculation after model structure changes
  - resize-to-contents behavior on hidden views
- Acts as regression/perf guard inside QtBase benchmark CI/labs.

**Risks / caveats**
- GUI timing sensitivity:
  - `show()` + `QTest::qWait(30/50)` introduces event-loop/environment variability.
- Synthetic model:
  - `QtTestTableModel` is simplified; may not reflect heavy real-world role/data access patterns.
- `QBENCHMARK_ONCE` cases:
  - Good for costly structural ops, but noisier than repeated loops.
- Rendering benchmark:
  - `v.render(&painter)` on an image avoids screen output but still depends on style/platform behavior.
- Bounds checks in `removeRows/removeColumns` are basic (`row_count < count`, `column_count < count`) and do not validate `start+count` upper bound explicitly; acceptable for this test’s controlled inputs but not production-grade model logic.

**Study notes**
- Spans are central: compare no-span vs span datasets to isolate overhead.
- Row/column insertion tests intentionally perform multiple insert points in one benchmark block to stress span remapping.
- `sizeHintForColumnWhenHidden` targets a specific expensive path:
  - `ResizeToContents` + hidden view + forced `resizeSection()` on large model (`12500 x 6`).
- `QTEST_MAIN(tst_QTableView)` makes this a standard QtTest executable with auto-generated moc include.

