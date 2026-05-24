# Research: sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicslinearlayout/tst_qgraphicslinearlayout.cpp

Source group: `group-017023-b5b84a92707f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicslinearlayout/CMakeLists.txt`

### Purpose
Builds a Qt benchmark test binary named `tst_bench_qgraphicslinearlayout` for Graphics View linear layout performance testing.

### Important Symbols / Configuration
- `qt_internal_add_benchmark(...)`: Qt-internal CMake helper for benchmark targets.
- Target name: `tst_bench_qgraphicslinearlayout`.
- Source: `tst_qgraphicslinearlayout.cpp`.
- Linked modules:
  - `Qt::Gui`
  - `Qt::Test`
  - `Qt::Widgets`

### Dependencies
Relies on Qt’s internal test/benchmark build infrastructure and Widgets stack; benchmark code depends on Qt Test (`QBENCHMARK`) and Graphics View classes from Widgets/Gui.

### Integration Role
Registers this benchmark into QtBase’s benchmark suite so it can be built/executed with other widget/graphicsview performance tests.

### Risks
- Internal macro usage (`qt_internal_add_benchmark`) ties this file to Qt’s internal build system conventions.
- Missing/disabled Widgets or Test components will break target build.

### Study Notes
- This file is minimal and declarative; most behavior and risk are in the C++ benchmark logic.

---

## FILE: `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicslinearlayout/tst_qgraphicslinearlayout.cpp`

### Purpose
Benchmarks `QGraphicsWidget::effectiveSizeHint()` performance in a `QGraphicsLinearLayout` scenario, varying:
- whether child widgets advertise `heightForWidth`
- whether layouts are deeply nested

### Important Symbols / Configuration
- Test class: `tst_QGraphicsLinearLayout` (`QObject`, `Q_OBJECT`).
- Data-driven test API:
  - `heightForWidth_data()`: adds columns `hfw`, `nested` and 4 rows.
  - `heightForWidth()`: benchmark body consuming those params via `QFETCH`.
- Custom widget:
  - `MySquareWidget : QGraphicsWidget`
  - Overrides `sizeHint()` to return square preferred size (`width -> height`) when preferred size and valid width constraint are provided.
- Benchmark primitive:
  - `QBENCHMARK { form->effectiveSizeHint(Qt::PreferredSize, constraint); }`
- Constraint behavior:
  - `QSizeF constraint(hfw ? 100 : -1, -1)` to trigger width-constrained path only for `hfw=true`.
- Nested layout construction:
  - Optional 8-level vertical layout chain before final tested layout.

### Dependencies
- Qt Test: `QTest`, `QBENCHMARK`, `QTEST_MAIN`, data-table macros.
- Graphics View / Widgets:
  - `QGraphicsScene`, `QGraphicsWidget`, `QGraphicsLinearLayout`, `QGraphicsView` (included but not directly used in logic).

### Integration Role
Acts as a microbenchmark in QtBase’s widget graphicsview benchmark suite, likely tracking regressions in layout/size-hint computation under height-for-width and nesting stress.

### Risks
- Benchmark sensitivity to environment/warmup; comments explicitly note iteration strategy for realistic timing.
- Includes allocation/setup inside test function (outside `QBENCHMARK` block), so measured region is focused but test-level overhead still affects total runtime.
- Uses legacy null style (`= 0`) and raw pointers; acceptable in test code but less modern style.
- `QGraphicsView` include appears unused, may indicate stale include noise.

### Study Notes
- Core performance signal is `effectiveSizeHint()` under constraint propagation.
- `nested=true` path tests deep layout traversal; useful when studying recursion/propagation cost.
- `hfw=false` uses unconstrained width (`-1`), giving a comparison baseline against width-dependent sizing logic.

