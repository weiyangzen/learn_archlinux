# Research: sources/desktop/qtbase/tests/manual/examples/widgets/touch/pinchzoom/graphicsview.cpp

Source group: `group-017154-8c9a25f7266a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/examples/widgets/touch/pinchzoom/CMakeLists.txt`
- **Purpose**: CMake build script for the `pinchzoom` Qt Widgets manual example.
- **Important symbols/config**:
  - `project(pinchzoom LANGUAGES CXX)`, `cmake_minimum_required(3.16)`.
  - `INSTALL_EXAMPLESDIR` fallback to `"examples"`, then `INSTALL_EXAMPLEDIR` under `widgets/touch/pinchzoom`.
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`.
  - `qt_add_executable(...)` with `graphicsview.*`, `main.cpp`, `mouse.*`.
  - `qt_add_resources(... "mice" ... "images/cheese.jpg")`.
  - Platform app properties: `WIN32_EXECUTABLE`, `MACOSX_BUNDLE`.
- **Dependencies**: Qt6 Core/Gui/Widgets and Qt CMake API (`qt_standard_project_setup`, `qt_add_resources`).
- **Integration role**: Canonical Qt6 build/install path for this example; embeds runtime image resource.
- **Risks**:
  - Duplication risk with `mice.qrc` file (resource is defined in CMake directly; `.qrc` may become stale).
  - Assumes `images/cheese.jpg` exists at configure/build time.
- **Study notes**: Good reference for modern Qt6 CMake example packaging and resource embedding.

### `sources/desktop/qtbase/tests/manual/examples/widgets/touch/pinchzoom/graphicsview.cpp`
- **Purpose**: Custom `QGraphicsView` touch handling for pinch-to-zoom.
- **Important symbols/config**:
  - Constructor enables touch on viewport: `WA_AcceptTouchEvents`; drag mode `ScrollHandDrag`.
  - Overrides `viewportEvent(QEvent*)`; handles `TouchBegin/Update/End`.
  - Zoom computed from two touch points:
    - current distance / initial press distance.
    - accumulated in `totalScaleFactor` when a point is released.
  - Applies scale via `setTransform(QTransform::fromScale(...))`.
- **Dependencies**: `QGraphicsView`, `QTouchEvent`, `QEventPoint`, `QTransform`, `QLineF`.
- **Integration role**: Core gesture layer enabling scene zooming independent of mouse animation logic.
- **Risks**:
  - No guard against zero initial distance (possible divide-by-zero if two press positions coincide).
  - Always returns `true` for touch events, so default gesture/event propagation is suppressed.
  - Uses full transform reset each update; no bounds/clamping on zoom factor.
- **Study notes**: Demonstrates minimal two-finger pinch math and stateful scaling in Qt6 touch API.

### `sources/desktop/qtbase/tests/manual/examples/widgets/touch/pinchzoom/graphicsview.h`
- **Purpose**: Declaration of touch-aware graphics view.
- **Important symbols/config**:
  - `class GraphicsView : public QGraphicsView`.
  - `Q_OBJECT` macro.
  - `viewportEvent` override.
  - `qreal totalScaleFactor = 1;` persistent zoom accumulator.
- **Dependencies**: Qt Widgets (`QGraphicsView`), Qt meta-object system.
- **Integration role**: Exposes a drop-in view class used by `main.cpp`.
- **Risks**: Single mutable scale state has no min/max policy; can drift to unusable zoom levels.
- **Study notes**: Small wrapper class; key behavior is all in overridden event handler.

### `sources/desktop/qtbase/tests/manual/examples/widgets/touch/pinchzoom/main.cpp`
- **Purpose**: Application entrypoint wiring scene, items, background, and custom view.
- **Important symbols/config**:
  - `MouseCount = 7`.
  - `QGraphicsScene` rect `(-300,-300,600,600)`.
  - `scene.setItemIndexMethod(QGraphicsScene::NoIndex)`.
  - Places `Mouse` items on a circle via `sin/cos`.
  - `GraphicsView` render/background tuning:
    - `Antialiasing`
    - `setBackgroundBrush(QPixmap(":/images/cheese.jpg"))`
    - `CacheBackground`
    - `BoundingRectViewportUpdate`
  - Window title `"Colliding Mice"`, `showMaximized()`.
- **Dependencies**: `QApplication`, `QGraphicsScene`, `QPainter`, custom `Mouse`, custom `GraphicsView`, Qt resource path.
- **Integration role**: Orchestrates visual demo combining animated items + pinch zoom view.
- **Risks**:
  - `NoIndex` can hurt performance with many items (acceptable for tiny demo).
  - Hardcoded maximized window behavior may be awkward in some test environments.
- **Study notes**: Reuses classic “colliding mice” example setup with touch-enabled viewport.

### `sources/desktop/qtbase/tests/manual/examples/widgets/touch/pinchzoom/mice.qrc`
- **Purpose**: Qt resource collection listing `images/cheese.jpg`.
- **Important symbols/config**:
  - `<qresource prefix="/">` and `<file>images/cheese.jpg</file>`.
- **Dependencies**: Qt resource system (RCC).
- **Integration role**: Legacy/qmake resource declaration for the same asset used at runtime.
- **Risks**:
  - Potential divergence with CMake-based `qt_add_resources` definition.
- **Study notes**: Useful for comparing qmake (`.qrc`) and CMake resource workflows in same example.

### `sources/desktop/qtbase/tests/manual/examples/widgets/touch/pinchzoom/mouse.cpp`
- **Purpose**: Implements animated `Mouse` graphics item behavior (drawing + movement AI).
- **Important symbols/config**:
  - Constants: `Pi`, `TwoPi`; helper `normalizeAngle`.
  - Constructor randomizes color and initial rotation; starts timer at ~33 FPS (`1000/33`).
  - `boundingRect`, `shape`, `paint` define geometry and appearance.
  - `paint`: ears turn red on collision (`scene()->collidingItems(this)`), otherwise dark yellow.
  - `timerEvent` behavior stack:
    - steer toward center if too far
    - avoid nearby mice using triangular lookahead polygon
    - add random jitter
    - update speed/eye direction/rotation/position.
- **Dependencies**: `QGraphicsObject`, `QPainter`, `QRandomGenerator`, `QGraphicsScene`, math functions.
- **Integration role**: Provides animated scene content that makes zoom/pan interactions visible.
- **Risks**:
  - `QRandomGenerator::global()->bounded(1)` in random branch is always `0` (likely logic bug; always takes `else` path).
  - Per-frame collision queries may scale poorly with many items.
  - Movement/angle logic is heuristic and can produce jittery behavior.
- **Study notes**: Good sample of custom `QGraphicsItem` painting plus timer-driven local steering.

### `sources/desktop/qtbase/tests/manual/examples/widgets/touch/pinchzoom/mouse.h`
- **Purpose**: Declaration for animated `Mouse` graphics object.
- **Important symbols/config**:
  - Inherits `QGraphicsObject` with `Q_OBJECT`.
  - Overrides: `boundingRect`, `shape`, `paint`, `timerEvent`.
  - State fields: `angle`, `speed`, `mouseEyeDirection`, `color`.
- **Dependencies**: Qt graphics/view framework.
- **Integration role**: Item type instantiated in `main.cpp` and managed by `QGraphicsScene`.
- **Risks**: Timer-driven state updates rely on implicit invariants (scene presence, transform assumptions).
- **Study notes**: Minimal interface; behavior intentionally encapsulated in implementation.

### `sources/desktop/qtbase/tests/manual/examples/widgets/touch/pinchzoom/pinchzoom.pro`
- **Purpose**: qmake project file for the same example (legacy/alternate build system).
- **Important symbols/config**:
  - `QT += widgets`.
  - `HEADERS`, `SOURCES`, `RESOURCES` lists include all example files and `mice.qrc`.
  - Install target: `$$[QT_INSTALL_EXAMPLES]/widgets/touch/pinchzoom`.
- **Dependencies**: qmake + Qt Widgets module.
- **Integration role**: Backward-compatible build path alongside CMake in Qt source tree.
- **Risks**:
  - Parallel maintenance burden with CMakeLists (file list/resource drift).
- **Study notes**: Shows dual-build-system support pattern common in transitional Qt examples.

