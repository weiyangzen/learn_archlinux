# Research: sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsview/benchapps/moveItems/CMakeLists.txt

Source group: `group-017027-7add8a1f04f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsview/benchapps/moveItems/CMakeLists.txt`

- **Purpose**: Declares a Qt benchmark executable named `moveItems` for Graphics View performance testing.
- **Important symbols/configuration**:
  - `qt_internal_add_benchmark(moveItems ...)`: registers this target in Qt’s internal benchmark infrastructure.
  - `GUI`: marks it as a GUI benchmark app.
  - `SOURCES main.cpp`: single translation unit.
  - `LIBRARIES Qt::Gui`: links against Qt GUI module.
- **Dependencies**:
  - Qt build system macros (`qt_internal_add_benchmark`).
  - Qt GUI target (`Qt::Gui`).
- **Integration role**:
  - Build entry for a benchmark app under `tests/benchmarks/.../benchapps`.
  - Keeps benchmark wiring minimal and isolated to `main.cpp`.
- **Risks / caveats**:
  - Uses internal Qt CMake API; portability outside Qt’s own build tree is limited.
  - No explicit `Widgets` link listed here (may rely on transitive/internal setup).
- **Study notes**:
  - If investigating benchmark behavior, this file mainly confirms target composition and linkage intent; logic lives entirely in `main.cpp`.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsview/benchapps/moveItems/main.cpp`

- **Purpose**: Runs a GUI benchmark that repeatedly repaints a `QGraphicsView` and moves a parent graphics item containing many child items, likely to stress scene/item movement + repaint costs.
- **Important symbols/configuration**:
  - `class View : public QGraphicsView` overrides `paintEvent`.
  - `CALLGRIND_START_INSTRUMENTATION` / `CALLGRIND_STOP_INSTRUMENTATION`: gate profiling around paint+move path (after first frame).
  - Static counter `n` in `paintEvent`:
    - skips instrumentation on first iteration,
    - quits app at `n == 200`.
  - `QGraphicsScene scene(-150, -150, 300, 300);`
  - `scene.setItemIndexMethod(QGraphicsScene::NoIndex);` disables spatial indexing.
  - Parent rect item (`item`) with `ItemIsMovable`; many child rect items attached via `setParentItem(item)`.
  - Child positions randomized with `QRandomGenerator::global()->bounded(100)`.
- **Dependencies**:
  - Qt GUI/Widgets classes (`QApplication`, `QGraphicsView`, `QGraphicsScene`, `QGraphicsRectItem`, `QRandomGenerator`).
  - Valgrind Callgrind header (`valgrind/callgrind.h`).
  - Qt MOC via `#include "main.moc"` because of `Q_OBJECT`.
- **Integration role**:
  - Self-contained executable benchmark driven by CLI arg `<numItems>`.
  - Designed for profiling item-move overhead during paint loop, with deterministic frame count termination.
- **Risks / caveats**:
  - Requires argument; otherwise exits with usage message.
  - `atoi(argv[1])` has no validation (non-numeric input maps to `0`).
  - `NoIndex` changes performance characteristics substantially vs default indexing; results are scenario-specific.
  - Moving item inside `paintEvent` couples update and rendering paths; useful for stress but not representative of all app patterns.
  - Callgrind macros assume profiling environment support.
- **Study notes**:
  - Benchmark parameter of interest is `numItems` (children count).
  - Parent movement (`moveBy(1,1)`) implicitly moves all child items; this is central to workload scaling.
  - Fixed 200-frame run allows rough comparability across runs if environment is controlled.

