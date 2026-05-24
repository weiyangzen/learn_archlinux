# Research: sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsview/tst_qgraphicsview.cpp

Source group: `group-017025-02cb2e467e03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsview/CMakeLists.txt`

**Purpose**
- Defines the `tst_bench_qgraphicsview` benchmark executable for Qt Graphics View performance tests.
- Registers required source files and embeds runtime resources used by benchmark cases.

**Important symbols/configuration**
- `qt_internal_add_benchmark(tst_bench_qgraphicsview ...)`: creates benchmark target.
- Linked libs: `Qt::Gui`, `Qt::Test`, `Qt::Widgets`.
- Resource sets:
  - `qgraphicsview`: `images/designer.png`, `images/wine-big.jpeg`, `images/wine.jpeg`, `random.data`.
  - `images`: `chiptester/qt4logo.png` with `BASE "chiptester"` so it is exposed as `:/images/qt4logo.png`-style pathing.
- Conditional extension:
  - `qt_internal_extend_target(... CONDITION TARGET Qt::OpenGL ...)` links `Qt::OpenGL` only when available.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_benchmark`, `qt_internal_add_resource`, `qt_internal_extend_target`).
- Runtime dependency on bundled resources via Qt resource system (`:/...` paths in tests).

**Integration role**
- Build-system entry point wiring benchmark code + assets so `tst_qgraphicsview.cpp` can run data-driven rendering/mapping/cache benchmarks.

**Risks**
- Resource path mismatches will fail `QVERIFY(!pix.isNull())` / file-open checks at runtime.
- OpenGL-dependent behavior is optional; results may differ across environments depending on `Qt::OpenGL` availability.

**Study notes**
- If adding new benchmark scenarios that load files, include them via `qt_internal_add_resource` here to keep tests hermetic.

---

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsview/random.data`

**Purpose**
- Binary/random payload consumed by benchmarks to generate pseudo-random initial item positions.

**Important symbols/configuration**
- No code symbols; opaque binary content read through `QDataStream` as integer pairs.

**Dependencies**
- Used by `QFile(":/random.data")` in `imageRiver`, `textRiver`, `moveItemCache`, and `paintItemCache` setup paths.

**Integration role**
- Prevents trivial/static placement patterns and gives repeatable seeded-like input embedded as Qt resource.

**Risks**
- Data format is implicit (streamed ints) and undocumented; corruption or size mismatch could degrade determinism.
- Stream status is not checked after reads, so malformed/short data can silently skew benchmark setup.

**Study notes**
- Treat as fixture, not user-editable text. If regenerating, keep compatible with expected `QDataStream >> int` consumption count.

---

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsview/tst_qgraphicsview.cpp`

**Purpose**
- Implements a broad benchmark suite for `QGraphicsView` covering construction, painting, coordinate mapping, deep nesting, animation-like scene updates, and item caching behavior.

**Important symbols/configuration**
- `processEvents()`: clears `QPixmapCache` and pumps event loop twice to reduce stale-cache effects.
- `TestView`:
  - `waitForPaintEvent()` blocks on paint or timeout using local `QEventLoop`.
  - `tryResize()` clamps to primary screen size to avoid oversized window failures.
- `DEEP_STACKING_COUNT = 85`: depth stress for parent-child stacking.
- Data-driven benchmark slots (`*_data` + `*_`) use `QTest` tables for transform types, movement modes, cache modes, rotation/scale toggles.
- Custom items:
  - `AnimatedPixmapItem`, `AnimatedTextItem`: per-frame motion + optional transform mutation.
  - `AnimatedPixmapCacheItem`: injects `qSleep(3)` in `paint()` to make cache/move cost observable.
  - `UpdatedPixmapCacheItem`: triggers partial/full `update()` to compare cache invalidation cost.
- Optional instrumentation gates with `CALLGRIND_DEBUG` macros.

**Dependencies**
- Qt modules: `QtTest`, `QtWidgets`, `QtGui`, `QtCore`.
- External local helper: `chiptester/chiptester.h`.
- Resources: `:/images/designer.png`, `:/images/wine.jpeg`, `:/images/wine-big.jpeg`, `:/random.data`.

**Integration role**
- Main executable test body run by Qt benchmark harness (`QBENCHMARK`, `QTEST_MAIN`), supplying performance baselines for Graphics View codepaths.

**Risks**
- Timing sensitivity/flakiness from `qWait`, window exposure waits, and event-loop scheduling.
- Environment variability: screen size, compositor, backend, and optional OpenGL can materially shift results.
- Determinism caveat: random fixture stream read status is not validated; broken fixture could silently alter setup.
- Benchmarks include rendering side effects (event processing, cache clearing), so micro-results may mix target cost with harness overhead.

**Study notes**
- For extending benchmarks, keep setup work outside `QBENCHMARK` blocks and use existing wait/paint synchronization to avoid measuring async lag instead of target operation.
- Compare results by scenario class (mapping vs paint vs cache invalidation) rather than absolute numbers across different machines/backends.

