# Research: sources/desktop/qtbase/tests/manual/qgraphicslayout/anchorlayout/anchorlayout.pro

Source group: `group-017233-23b9dbb6c9de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/anchorlayout/CMakeLists.txt`
- **Purpose**: Defines a Qt manual test target `anchorlayout` in the CMake build path.
- **Important symbols/config**:
  - `cmake_minimum_required(VERSION 3.16)`
  - `qt_internal_add_manual_test(anchorlayout ...)`
  - Modules: `GUI`; link libs `Qt::Gui`, `Qt::Widgets`
  - Source list: `main.cpp`
- **Dependencies**: Qt internal CMake API (`qt_internal_add_manual_test`) plus Widgets/Gui modules.
- **Integration role**: Registers this test under QtBase manual graphics layout tests; used by Qt’s CMake-based test/example build flow.
- **Risks**:
  - Uses Qt-internal macro, so not portable outside Qt’s own build system.
  - Manual test only; no automated pass/fail logic.
- **Study notes**: Compare with `.pro` to understand dual build-system support (CMake + qmake compatibility).

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/anchorlayout/anchorlayout.pro`
- **Purpose**: qmake project file for the same manual test.
- **Important symbols/config**:
  - `TARGET = anchorlayout`
  - `QT += widgets`
  - `SOURCES = main.cpp`
  - Install path: `$$[QT_INSTALL_EXAMPLES]/widgets/graphicsview/anchorlayout`
- **Dependencies**: qmake + Qt Widgets module.
- **Integration role**: Legacy/alternate build route for environments still using qmake; installs into Qt examples tree.
- **Risks**:
  - Potential drift from CMake config if one is updated without the other.
  - Install path assumes Qt example-layout conventions.
- **Study notes**: Good reference for how Qt keeps old and new build systems aligned for manual tests.

### `sources/desktop/qtbase/tests/manual/qgraphicslayout/anchorlayout/main.cpp`
- **Purpose**: Interactive/manual visual test of `QGraphicsAnchorLayout` behavior, including constrained and overflow-like cases.
- **Important symbols/config**:
  - `createItem(...)`: helper creating `QGraphicsProxyWidget` wrapping `QPushButton`, setting min/preferred/max sizes and preferred size policy.
  - Items `A`..`G`: test widgets with varied size constraints (`F`/`G` labeled overflow).
  - `QGraphicsAnchorLayout *l`: main anchor layout; `setSpacing(0)`.
  - Dense `addAnchor(...)` calls:
    - Vertical relationships among `A`..`G` and layout edges.
    - Horizontal chains and edge anchoring.
  - `QGraphicsWidget` as top-level layout host (`Qt::Window`), inserted into `QGraphicsScene`; shown via `QGraphicsView`.
- **Dependencies**: Qt Widgets stack (`QApplication`, `QGraphicsScene/View/Widget`, `QGraphicsAnchorLayout`, `QGraphicsProxyWidget`, `QPushButton`).
- **Integration role**: Manual regression/exploration harness for anchor-layout solver behavior in Graphics View.
- **Risks**:
  - No assertions/logging; verification is visual and human-dependent.
  - Complex constraint graph can be hard to reason about; subtle solver behavior changes may go unnoticed.
  - Overflow semantics are implied by labels, not programmatically checked.
- **Study notes**:
  - Useful for learning anchor-graph construction patterns (`layout↔item`, `item↔item`, multi-anchor constraints).
  - Start by tracing one axis at a time (vertical then horizontal) to understand resulting geometry.

