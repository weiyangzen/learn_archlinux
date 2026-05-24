# Research: sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsanchorlayout/tst_qgraphicsanchorlayout.cpp

Source group: `group-017020-8d6b743c1639`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsanchorlayout/CMakeLists.txt`

- **Purpose**: Declares a Qt benchmark target `tst_bench_qgraphicsanchorlayout` for Graphics View layout performance tests.
- **Important symbols/config**:
  - `qt_internal_add_benchmark(...)`: internal Qt build macro for benchmark test executables.
  - `SOURCES`: only `tst_qgraphicsanchorlayout.cpp`.
  - `LIBRARIES`: links `Qt::Gui`, `Qt::Test`, `Qt::Widgets`.
- **Dependencies**: Requires Qt test framework plus GUI/widgets modules; build-system integration depends on Qt’s internal CMake API (not public consumer CMake patterns).
- **Integration role**: Hooks this benchmark into QtBase’s benchmark suite so it can run in CI/perf tracking alongside other widget/graphicsview tests.
- **Risks**:
  - Uses internal macro (`qt_internal_add_benchmark`), so portability outside Qt’s own superbuild is limited.
  - Benchmark scope is entirely determined by one source file; missing variants would not be caught here.
- **Study notes**:
  - This file is minimal wiring; all meaningful behavior and performance scenarios live in the `.cpp`.

---

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsanchorlayout/tst_qgraphicsanchorlayout.cpp`

- **Purpose**: Microbenchmark suite comparing `QGraphicsAnchorLayout` behavior/cost against `QGraphicsLinearLayout` across size-hint computation and geometry updates, including complex and nested anchor graphs.
- **Important symbols/configuration**:
  - Test class: `tst_QGraphicsAnchorLayout` with benchmark slots:
    - `hard_complex` (+ `_data`)
    - `linearVsAnchorSizeHints` (+ `_data`)
    - `linearVsAnchorSetGeometry` (+ `_data`)
    - `linearVsAnchorNested` (+ `_data`)
  - Helper types/functions:
    - `RectWidget`: custom `QGraphicsWidget` paint impl (rounded rect + diagonals).
    - `createItem(...)`: standardized min/pref/max sizes + optional name in item data.
    - `setAnchor(...)`: convenience wrapper adding anchor and spacing.
    - `createLayouts(int whichLayout)`: constructs linear vs anchor equivalent topology.
  - Benchmark pattern: warm-up (`invalidate()` + one `effectiveSizeHint`) before `QBENCHMARK` blocks.
  - Data-driven rows include explicit `-1` `"noSizeHint"` baseline to estimate non-sizeHint overhead.
- **Dependencies**:
  - `QTest` / `QBENCHMARK`.
  - `QGraphicsAnchorLayout`, `QGraphicsLinearLayout`, `QGraphicsWidget`, Graphics View layout APIs.
  - Qt meta-object/test macros: `Q_OBJECT`, `QTEST_MAIN`, generated moc include.
- **Integration role**:
  - Provides performance regression signal for anchor layout solver complexity, cache invalidation behavior, and nested layout patterns in Qt Widgets/Graphics View subsystem.
  - Acts as comparative benchmark (anchor vs linear) rather than absolute performance only.
- **Risks / caveats**:
  - No assertions on correctness, only timing; semantic regressions could pass if performance remains stable.
  - Manual memory ownership is implicit in Qt object graph; benchmark setup assumes layout/item ownership semantics are intact.
  - `whichSizeHint = -1` is intentionally cast to `Qt::SizeHint`; useful as baseline but relies on implementation behavior and may be fragile if enum handling changes.
  - Measurements may be sensitive to cache behavior and environment; warm-up helps but does not remove all noise.
- **Study notes**:
  - `hard_complex` encodes a historically “hard” anchor graph (from old Nokia wiki reference), useful for solver-path analysis.
  - `linearVsAnchorNested` includes two anchor variants: one “null-anchors knot” vs one “easy to simplificate”, indicating interest in simplification/constraint-reduction effects.
  - The explicit `updateGeometry()` calls in nested benchmark are critical to invalidate child caches for fair linear-layout comparison.

