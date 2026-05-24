# Research: sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsview/benchapps/scrolltest/CMakeLists.txt

Source group: `group-017028-5f03be658990`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsview/benchapps/scrolltest/CMakeLists.txt`

- **Purpose**: Defines a Qt benchmark executable named `scrolltest` for Graphics View scrolling/clipping performance experiments.
- **Important configuration**:
  - Uses `qt_internal_add_benchmark(scrolltest ...)`, so this is part of Qt’s internal benchmark suite (not a standalone app target style).
  - Declares `GUI` and one source file: `main.cpp`.
  - Links `Qt::Gui`.
- **Dependencies**: Qt internal CMake API + Qt GUI module.
- **Integration role**: Registers this bench app into QtBase benchmark build graph under Graphics View benchmark apps.
- **Risks / caveats**:
  - Uses internal helper (`qt_internal_add_benchmark`), so portability outside Qt’s own build system is limited.
  - No explicit Widgets library listed here; correctness depends on what `qt_internal_add_benchmark` and Qt module linkage imply transitively.
- **Study notes**:
  - Entry point for understanding how this micro-benchmark is built and categorized.
  - Cross-check with nearby benchmark CMake files to confirm consistent module-link conventions.

---

### `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/qgraphicsview/benchapps/scrolltest/main.cpp`

- **Purpose**: GUI benchmark app stressing `QGraphicsView` paint/update behavior with nested clipped items; instrumented for Callgrind around paint events.
- **Important symbols / behavior**:
  - `ItemMover` (`QObject` + `timerEvent`): moves a target item by `(-1, 0)` each timer tick (`startTimer(0)`). Currently disabled by `#if 0`.
  - `ClipItem` (`QGraphicsRectItem` subclass): overrides `shape()` to return its rectangle path; used with child clipping.
  - `CountView` (`QGraphicsView` subclass): overrides `paintEvent`:
    - Starts/stops Callgrind instrumentation for paints after the first frame.
    - Quits app after `500` paint events.
  - Scene setup:
    - `QGraphicsScene::NoIndex` to avoid indexing overhead effects.
    - Root `clipItem` (`100x100`, blue) with `ItemClipsChildrenToShape`.
    - `scrollItem` rect as child of `clipItem`; later resized to `childrenBoundingRect()`.
    - Grid: `25x25` `ClipItem` rectangles (`90x20`, green), each clipping children, each with one yellow ellipse child.
- **Dependencies**:
  - Qt GUI classes (`QApplication`, `QGraphicsScene/View/Items`, painting types).
  - `valgrind/callgrind.h` macros: `CALLGRIND_START_INSTRUMENTATION`, `CALLGRIND_STOP_INSTRUMENTATION`.
  - MOC include (`#include "main.moc"`) due to `Q_OBJECT` in `ItemMover`.
- **Integration role**: Benchmark fixture to profile repaint/clipping cost in Graphics View; likely consumed by Qt benchmark runs and external profiling tools (Valgrind/Callgrind).
- **Risks / caveats**:
  - Callgrind macros require appropriate build/runtime environment; behavior may differ without Valgrind tooling.
  - `startTimer(0)` (if enabled) can create maximal event pressure and non-deterministic timing sensitivity.
  - `NoIndex` changes scene behavior/perf profile; results not representative of indexed scene configurations.
  - Static counter in `paintEvent` is process-local/global to class method call sequence; benchmark duration is hard-coded (`500` paints).
- **Study notes**:
  - Good minimal case for analyzing clip propagation and paint cost in deep-ish item hierarchies.
  - Toggle `ItemMover` block to shift from mostly static repaint path to continuous scrolling/movement path.
  - Key perf levers to experiment with: scene index method, clipping flags, item counts/grid size, and view/scene rect sizes.

