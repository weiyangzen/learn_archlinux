# Research: sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsscene/tst_qgraphicsscene.cpp

Source group: `group-017024-d47e60deac1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsscene/CMakeLists.txt`

- **Purpose**
  - Declares a Qt benchmark target `tst_bench_qgraphicsscene` for Graphics View scene performance tests.

- **Important symbols/configuration**
  - `qt_internal_add_benchmark(...)`: internal Qt build macro for benchmark-style test executables.
  - `SOURCES`: only `tst_qgraphicsscene.cpp`.
  - `LIBRARIES`: links `Qt::Gui`, `Qt::Test`, `Qt::Widgets` (required for `QGraphicsScene`, items, and `QBENCHMARK` harness).

- **Dependencies**
  - Qt internal CMake APIs and benchmark test infrastructure.
  - Widgets module availability (not a pure core/gui test).

- **Integration role**
  - Registers this benchmark in QtBase’s benchmark suite under widgets/graphicsview, so it is discoverable/executable with other perf tests.

- **Risks**
  - Uses internal macro (`qt_internal_add_benchmark`), so behavior/build wiring depends on Qt’s internal build system conventions.

- **Study notes**
  - Useful entry point for understanding how Qt distinguishes benchmark binaries from functional tests in CMake.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsscene/tst_qgraphicsscene.cpp`

- **Purpose**
  - Micro/macro benchmarks for `QGraphicsScene` lifecycle and query operations:
  - scene construction, bulk `addItem`, point query `items(QPointF)`, and large initial population/show-like workload.

- **Important symbols/configuration**
  - Test class: `tst_QGraphicsScene : QObject`.
  - Benchmark slots: `construct`, `addItem`, `itemAt`, `initialShow`.
  - Data-driven setup via `addItem_data()` and `itemAt_data()` with `QTest::addColumn/newRow`.
  - `QBENCHMARK { ... }` defines timed region.
  - Indexing variants:
    - `QGraphicsScene::NoIndex`
    - `QGraphicsScene::BspTreeIndex`
    - optional fixed `setBspTreeDepth(16)` vs auto depth.
  - `processEvents()` helper calls `QApplication::processEvents()` twice; post-benchmark `qApp->processEvents()` flushes polish/unpolished-item work.
  - `QTEST_MAIN(...)` provides executable entry point.

- **Dependencies**
  - `QtTest` for benchmark/test macros and data tables.
  - `QtWidgets`/`QtGui` classes: `QGraphicsScene`, `QGraphicsView` (included, not directly used), `QGraphicsItem`, `QGraphicsRectItem`, `QGraphicsEllipseItem`, app event loop.

- **Integration role**
  - Quantifies performance tradeoffs in Graphics View scene indexing and item population patterns; acts as regression signal for scene insertion/query/indexing behavior in Qt widgets stack.

- **Risks / benchmark caveats**
  - Heavy dynamic allocation inside timed loops may dominate results (allocator effects vs scene algorithm effects).
  - Event-loop/polish processing is partly outside and partly inside timed sections (not uniform across tests), which can affect comparability.
  - Potential typo in one row label/data (`"(0,0,10,0)"` text but rectangle passed as `10x10`) can confuse interpretation.
  - Very large cases (up to `250x250`, plus `30000` items in `initialShow`) may be sensitive to machine memory/cache characteristics.
  - Includes `QGraphicsView` but does not instantiate a view; “initialShow” is scene-side approximation, not full view render benchmark.

- **Study notes**
  - Compare `addItem` vs `itemAt` to separate insertion/index-build cost from lookup cost.
  - Focus on how `sceneRect` and BSP depth settings interact with lookup timings.
  - The explicit `scene.items(QPointF(0,0))` warm-up/trigger call is key to understanding when indexing work is paid.

