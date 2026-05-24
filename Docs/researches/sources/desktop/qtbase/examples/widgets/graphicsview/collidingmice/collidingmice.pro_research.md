# Research: sources/desktop/qtbase/examples/widgets/graphicsview/collidingmice/collidingmice.pro

Source group: `group-013628-95610f7ac466`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/graphicsview/collidingmice/CMakeLists.txt`

**Purpose**
- Defines the Qt 6 CMake build for the `collidingmice` widgets/graphicsview example, including app target, resources, install, and deploy script.

**Important symbols/configuration**
- `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`: hard dependency on these Qt modules.
- `qt_add_executable(collidingmice ...)`: compiles `main.cpp`, `mouse.cpp`, `mouse.h`.
- `set_target_properties(... WIN32_EXECUTABLE TRUE MACOSX_BUNDLE TRUE)`: GUI app behavior on Windows/macOS.
- `qt_add_resources(collidingmice "mice" PREFIX "/" FILES images/cheese.jpg)`: embeds runtime background image at `:/images/cheese.jpg`.
- `qt_generate_deploy_app_script(... NO_UNSUPPORTED_PLATFORM_ERROR)`: deployment convenience with relaxed platform error behavior.

**Dependencies**
- CMake >= 3.16.
- Qt6 Core/Gui/Widgets and Qt CMake API (`qt_*` functions).
- Standard install dir vars (`CMAKE_INSTALL_BINDIR`, `CMAKE_INSTALL_LIBDIR`).

**Integration role**
- Primary modern build path for this example in Qt6 trees.
- Ensures resource packaging aligns with code path used in `main.cpp`.

**Risks**
- If resource path or file list changes without code updates, background loading silently fails.
- Mixed build-system maintenance burden (also has qmake `.pro`).

**Study notes**
- Compare with `.pro` to understand Qt’s dual build-system support transition.
- `NO_UNSUPPORTED_PLATFORM_ERROR` suggests example portability emphasis over strict deploy validation.

---

### FILE: `sources/desktop/qtbase/examples/widgets/graphicsview/collidingmice/collidingmice.pro`

**Purpose**
- Legacy qmake project file for the same example.

**Important symbols/configuration**
- `QT += widgets`: module requirement (implicitly brings core/gui as needed by widgets stack).
- `HEADERS` / `SOURCES`: `mouse.h`, `main.cpp`, `mouse.cpp`.
- `RESOURCES += mice.qrc`: resource inclusion via qrc file.
- Install stanza:
  - `target.path = $$[QT_INSTALL_EXAMPLES]/widgets/graphicsview/collidingmice`
  - `INSTALLS += target`

**Dependencies**
- qmake-based Qt build tooling.
- `mice.qrc` as resource manifest.

**Integration role**
- Backward-compatible build entry for environments still using qmake.
- Mirrors CMake target contents functionally.

**Risks**
- Potential divergence from CMake file over time (files/resources/install paths).
- qmake de-emphasis in newer Qt workflows may reduce maintenance priority.

**Study notes**
- Useful for migration comparison: direct `RESOURCES` in qmake vs `qt_add_resources` in CMake.

---

### FILE: `sources/desktop/qtbase/examples/widgets/graphicsview/collidingmice/main.cpp`

**Purpose**
- Application entry point: initializes scene, populates animated mice, configures view, and drives frame updates.

**Important symbols/configuration**
- `MouseCount = 7`: number of agents.
- `QGraphicsScene scene; scene.setSceneRect(-300,-300,600,600);`
- `scene.setItemIndexMethod(QGraphicsScene::NoIndex)`: disables indexing (tradeoff between insertion/update overhead and query speed).
- Initial placement on circle via `sin/cos`.
- `QGraphicsView` config:
  - `Antialiasing`
  - background brush from `:/images/cheese.jpg`
  - `CacheBackground`
  - `BoundingRectViewportUpdate`
  - `ScrollHandDrag`
- Timer loop:
  - `connect(timer.timeout, scene.advance)`
  - `timer.start(1000 / 33)` (~33 FPS).

**Dependencies**
- QtWidgets, QtMath, `Mouse` class.
- Resource system for background pixmap path.

**Integration role**
- Orchestrates all runtime interactions: scene graph + per-item `advance()` movement + rendering.
- Bridges resource packaging (`mice.qrc`/CMake resources) to visible UI.

**Risks**
- `NoIndex` may scale poorly if item count grows significantly.
- Fixed-timestep timer can jitter under load (UI thread bound).
- Resource lookup failure only impacts visuals, not control flow.

**Study notes**
- Clean example of Qt Graphics View animation pattern using `QGraphicsScene::advance`.

---

### FILE: `sources/desktop/qtbase/examples/widgets/graphicsview/collidingmice/mice.qrc`

**Purpose**
- Declares embedded runtime resources for the example.

**Important symbols/configuration**
- `<qresource prefix="/">`
- `<file>images/cheese.jpg</file>` exposed as `:/images/cheese.jpg`.

**Dependencies**
- Qt resource compiler (rcc) via build system.
- Actual asset file under `images/`.

**Integration role**
- Supplies the background texture used by `main.cpp` view brush.

**Risks**
- Path mismatches between qrc/CMake resource declarations and code string literals.

**Study notes**
- Confirms canonical runtime resource URI expected by the app.

---

### FILE: `sources/desktop/qtbase/examples/widgets/graphicsview/collidingmice/mouse.cpp`

**Purpose**
- Implements custom `QGraphicsItem` behavior: drawing, shape/bounds, and autonomous movement/collision-avoidance logic.

**Important symbols/configuration**
- Constants: `Pi`, `TwoPi`, helper `normalizeAngle()`.
- Constructor:
  - random RGB body color
  - random initial rotation.
- Geometry:
  - `boundingRect()` larger than body (includes ears/tail/stroke safety margin).
  - `shape()` simplified to torso rectangle (collision proxy, not full outline).
- `paint()`:
  - draws body/eyes/nose/pupils/ears/tail.
  - ears switch `Qt::darkYellow` vs `Qt::red` based on `scene()->collidingItems(this).isEmpty()`.
- `advance(int step)`:
  - ignores phase 0 call (`if (!step) return`).
  - steering toward center if too far (`lineToCenter.length() > 150`).
  - forward “danger cone” query via `scene()->items(QPolygonF(...))`.
  - rotates away from nearby mice in forward sector.
  - small random perturbation under crowding.
  - updates `speed`, eye direction, rotation, and forward step (`setPos(mapToParent(...))`).

**Dependencies**
- `QGraphicsScene`, `QPainter`, `QRandomGenerator`, `QStyleOption`, `QtMath`.
- Scene callbacks from `QGraphicsScene::advance`.

**Integration role**
- Core simulation/visual actor used by `main.cpp`; each mouse is self-contained AI + rendering unit.

**Risks**
- `QRandomGenerator::global()->bounded(1)` always yields `0`; branch intended as random +/- appears effectively one-sided (likely logic bug).
- Frequent scene queries (`collidingItems`, polygon `items`) can become expensive at higher entity counts.
- Motion logic is heuristic and non-physical; behavior can oscillate or look erratic by design.

**Study notes**
- Good reference for lightweight agent-like movement in Graphics View without physics engine.
- Compare `shape()` simplification with visual outline to understand collision-performance tradeoff.

---

### FILE: `sources/desktop/qtbase/examples/widgets/graphicsview/collidingmice/mouse.h`

**Purpose**
- Declares `Mouse` item API and internal simulation state.

**Important symbols/configuration**
- `class Mouse : public QGraphicsItem`.
- Overrides:
  - `boundingRect()`
  - `shape()`
  - `paint(...)`
  - protected `advance(int step)`.
- State fields:
  - `angle`, `speed`, `mouseEyeDirection`, `color`.

**Dependencies**
- `QGraphicsItem` base class and Qt painting path types via overrides.

**Integration role**
- Contract between scene framework and item implementation; enables polymorphic update/paint lifecycle.

**Risks**
- No QObject/QGraphicsObject features (signals/slots/properties) by design; limits extensibility if later needed.
- State mutation all in `advance()`; external control hooks are minimal.

**Study notes**
- Minimal, focused example of custom `QGraphicsItem` subclass for educational use.

