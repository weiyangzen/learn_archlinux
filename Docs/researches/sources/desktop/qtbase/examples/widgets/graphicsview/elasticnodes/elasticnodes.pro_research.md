# Research: sources/desktop/qtbase/examples/widgets/graphicsview/elasticnodes/elasticnodes.pro

Source group: `group-013634-b0a407950eff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/widgets/graphicsview/elasticnodes/CMakeLists.txt`
- **Purpose:** Defines the Qt 6 CMake build for the `elasticnodes` example executable.
- **Important symbols/config:** `find_package(Qt6 ... Core Gui Widgets)`, `qt_add_executable(...)`, bundle/runtime install dirs, `qt_generate_deploy_app_script(...)`.
- **Dependencies:** Qt6 Core/Gui/Widgets and CMake >= 3.16.
- **Integration role:** Entry point for modern Qt build/deploy flow; wires all example source files into one app target.
- **Risks:** Platform packaging behavior depends on deploy script support (`NO_UNSUPPORTED_PLATFORM_ERROR` can mask missing deploy support); dual build systems may drift from `.pro`.
- **Study notes:** Compare with `elasticnodes.pro` to track legacy vs modern build parity.

## `sources/desktop/qtbase/examples/widgets/graphicsview/elasticnodes/edge.cpp`
- **Purpose:** Implements graph edge geometry and rendering (line + arrowheads) between two `Node` items.
- **Important symbols/config:** `Edge::adjust()`, `boundingRect()`, `paint()`, `arrowSize=10`, `prepareGeometryChange()`, `setAcceptedMouseButtons(Qt::NoButton)`.
- **Dependencies:** `Node` API (`addEdge`, position), `QGraphicsItem` mapping, `QPainter`, trig (`atan2`, `sin`, `cos`).
- **Integration role:** Visual and geometric connector updated whenever connected nodes move.
- **Risks:** Raw `Node*` pointers assume node lifetime exceeds edge lifetime; geometry depends on magic constants (20 cutoff, 10 offset) that affect visuals/collision bounds.
- **Study notes:** `adjust()` is central: it recalculates endpoints in local coordinates and must be called after node moves.

## `sources/desktop/qtbase/examples/widgets/graphicsview/elasticnodes/edge.h`
- **Purpose:** Declares `Edge` as a custom `QGraphicsItem` joining two nodes.
- **Important symbols/config:** `Type = UserType + 2`, `source/dest` raw pointers, `sourcePoint/destPoint`, `arrowSize`.
- **Dependencies:** Forward-declared `Node`, Qt Graphics View virtuals (`boundingRect`, `paint`).
- **Integration role:** Shared contract used by `Node` and scene code to update/draw links.
- **Risks:** No ownership semantics in API; misuse possible if nodes are destroyed unexpectedly.
- **Study notes:** Custom `type()` enables `qgraphicsitem_cast`-style runtime item typing patterns.

## `sources/desktop/qtbase/examples/widgets/graphicsview/elasticnodes/elasticnodes.pro`
- **Purpose:** Legacy qmake project definition for the same example.
- **Important symbols/config:** `QT += widgets`, `HEADERS/SOURCES`, install target under Qt examples dir.
- **Dependencies:** qmake + Qt Widgets module.
- **Integration role:** Backward-compatible build path for environments still using qmake.
- **Risks:** File list/config can diverge from CMake target over time.
- **Study notes:** Useful for understanding module minimality (`widgets` only in qmake, while CMake links Core/Gui/Widgets explicitly).

## `sources/desktop/qtbase/examples/widgets/graphicsview/elasticnodes/graphwidget.cpp`
- **Purpose:** Implements the main interactive view: scene creation, node/edge graph setup, simulation ticking, zoom/shuffle/input, and background painting.
- **Important symbols/config:** `QGraphicsScene::NoIndex`, `BoundingRectViewportUpdate`, `itemMoved()` timer at 25 FPS, `timerEvent()` force/advance loop, `scaleView()` clamp `[0.07, 100]`, key bindings and wheel zoom.
- **Dependencies:** `Node`, `Edge`, Qt event system (`QKeyEvent`, `QWheelEvent`, `QTimerEvent`), `QRandomGenerator`.
- **Integration role:** Central orchestrator connecting UI events to physics updates and rendering.
- **Risks:** O(n²) force step (each node scans scene items) can degrade with larger graphs; hardcoded initial graph/topology and scene bounds.
- **Study notes:** `itemMoved()` lazily starts simulation timer; simulation stops automatically when no node advances.

## `sources/desktop/qtbase/examples/widgets/graphicsview/elasticnodes/graphwidget.h`
- **Purpose:** Declares `GraphWidget` (`QGraphicsView` subclass) API and event hooks.
- **Important symbols/config:** `Q_OBJECT`, slots `shuffle/zoomIn/zoomOut`, overrides for key/timer/wheel/background, `QBasicTimer timer`, `Node *centerNode`.
- **Dependencies:** Qt Widgets/Graphics View; forward-declared `Node`.
- **Integration role:** Public surface used by `main.cpp` and by `Node` callbacks (`itemMoved`).
- **Risks:** `centerNode` lifetime assumed valid while view exists; no explicit null guards in input handlers.
- **Study notes:** Header shows clear split: public control methods vs protected event-driven simulation/render hooks.

## `sources/desktop/qtbase/examples/widgets/graphicsview/elasticnodes/main.cpp`
- **Purpose:** Minimal application bootstrap.
- **Important symbols/config:** `QApplication`, heap-allocated `GraphWidget`, `QMainWindow::setCentralWidget`, `app.exec()`.
- **Dependencies:** Qt Widgets app runtime.
- **Integration role:** Connects example widget into a standard top-level window.
- **Risks:** None significant for example scope; ownership is transferred to `QMainWindow` via central widget.
- **Study notes:** Straightforward entry point; all behavior lives in `GraphWidget`/item classes.

## `sources/desktop/qtbase/examples/widgets/graphicsview/elasticnodes/node.cpp`
- **Purpose:** Implements node behavior: graph connectivity, simple force-directed layout physics, painting, and movement propagation.
- **Important symbols/config:** `edgeList`, `calculateForces()`, `advancePosition()`, `itemChange(ItemPositionHasChanged)`, scene-bound clamping with 10px margin, visual state in `paint()`.
- **Dependencies:** `Edge`, `GraphWidget::itemMoved()`, scene/item APIs, style state handling.
- **Integration role:** Active simulation participant; updates incident edges and triggers view timer when moved.
- **Risks:** Physics uses fixed constants (`150.0`, weight scaling, velocity cutoff `0.1`) and scene-wide scans; raw `graph` pointer assumes view outlives nodes.
- **Study notes:** Movement pipeline is two-phase (`calculateForces` then `advancePosition`) to keep updates stable per tick.

## `sources/desktop/qtbase/examples/widgets/graphicsview/elasticnodes/node.h`
- **Purpose:** Declares `Node` custom `QGraphicsItem` with force-layout and edge-tracking API.
- **Important symbols/config:** `Type = UserType + 1`, `addEdge/edges`, `calculateForces/advancePosition`, `itemChange` and mouse press/release overrides.
- **Dependencies:** Forward-declared `Edge`, `GraphWidget`; Qt graphics item interfaces.
- **Integration role:** Core vertex type used by scene setup and edge binding.
- **Risks:** Stores raw pointers (`GraphWidget*`, `Edge*`) without explicit ownership contract.
- **Study notes:** `edges()` exposes adjacency list directly (copy of `QList`), sufficient for example-scale graph introspection.

