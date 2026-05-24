# Research: sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicslayout/tst_qgraphicslayout.cpp

Source group: `group-017022-577e7a4b3cb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicslayout/CMakeLists.txt`
**Purpose**
Defines the benchmark target `tst_bench_qgraphicslayout` for Qt’s Graphics View layout invalidation performance test.

**Important symbols/configuration**
- `qt_internal_add_benchmark(tst_bench_qgraphicslayout ...)`
- Source: `tst_qgraphicslayout.cpp`
- Linked modules: `Qt::Gui`, `Qt::Test`, `Qt::Widgets`
- Commented legacy qmake hint: `# TEMPLATE = "app"`

**Dependencies**
- Qt internal CMake API (`qt_internal_add_benchmark`)
- GUI-capable Qt test/benchmark runtime

**Integration role**
- Build-system entrypoint wiring this benchmark into QtBase benchmark suite.

**Risks**
- Uses internal Qt CMake macro; portability outside Qt’s build system is limited.
- GUI benchmark may require display/exposure support in CI.

**Study notes**
- Cross-check other benchmark CMake files for consistent module linkage and naming conventions.

---

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicslayout/tst_qgraphicslayout.cpp`
**Purpose**
Benchmarks propagation cost of layout invalidation/resizing through a deep `QGraphicsWidget` + `QGraphicsLinearLayout` hierarchy after leaf size-hint changes.

**Important symbols/configuration**
- Test class: `tst_QGraphicsLayout` with slot `invalidate()`
- Helper widget: `RectWidget : QGraphicsWidget`
  - Overrides `paint(...)` for visible geometry
  - Overrides `setGeometry(...)` to record resize calls into shared `QMap<RectWidget*, QRectF>`
- Global behavior toggle:
  - `QGraphicsLayout::setInstantInvalidatePropagation(true/false)`
- Benchmark loop:
  - `QBENCHMARK { ... }`
  - Mutates leaf min/max size
  - Drains posted events until all depth nodes observed (`setGeometryCalls->size() < depth`)
- Depth configured as `const int depth = 100`

**Dependencies**
- Qt Test (`QTest`, `QBENCHMARK`, `QVERIFY`, `QTEST_MAIN`)
- Graphics View stack (`QGraphicsLayout`, `QGraphicsLinearLayout`, `QGraphicsWidget`, `QGraphicsScene`, `QGraphicsView`)
- Event loop machinery (`QApplication::sendPostedEvents`)

**Integration role**
- Performance regression sentinel for layout invalidation behavior in Widgets/GraphicsView.
- Exercises async propagation path rather than pure local method timing.

**Risks**
- Busy-wait loop on posted events can hang if propagation semantics change or events stop arriving.
- Requires window exposure (`qWaitForWindowExposed`), fragile in headless/virtualized environments.
- Uses global/static layout propagation mode; if test exits abnormally, cleanup/reset could be skipped.
- Comment drift: note says “50 widgets” but `depth` is 100.
- Raw pointers/manual lifetime; mostly safe via Qt parent ownership + explicit deletes, but harder to maintain.

**Study notes**
- Compare timing impact with `setInstantInvalidatePropagation(false)` to understand propagation strategy costs.
- Validate whether `sendPostedEvents()` should be scoped/type-filtered for determinism.
- Inspect neighboring benchmarks for modern patterns (RAII cleanup, headless-safe setup, timeout guards).

