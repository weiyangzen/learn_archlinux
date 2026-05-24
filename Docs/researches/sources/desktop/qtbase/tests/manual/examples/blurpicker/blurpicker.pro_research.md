# Research: sources/desktop/qtbase/tests/manual/examples/blurpicker/blurpicker.pro

Source group: `group-017093-dddfcb3eb238`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/examples/blurpicker/CMakeLists.txt`
- **Purpose:** CMake build/install definition for the manual Qt Widgets example `blurpicker`.
- **Important symbols/config:**
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`
  - `qt_add_executable(blurpicker ...)`
  - `qt_add_resources(... PREFIX "/" FILES ...)` embeds image assets into Qt resource system.
  - `WIN32_EXECUTABLE` and `MACOSX_BUNDLE` set platform app packaging behavior.
  - `INSTALL_EXAMPLEDIR` defaults under `examples/widgets/effects/blurpicker`.
- **Dependencies:** Qt6 `Core`, `Gui`, `Widgets`; CMake >= 3.16.
- **Integration role:** Modern Qt6 build path; installs runnable example binary with embedded resources.
- **Risks:** Resource list is duplicated elsewhere (`.qrc`), so drift between build systems is possible.
- **Study notes:** Good reference for migrating qmake example projects to Qt6 CMake (`qt_standard_project_setup`, `qt_add_resources`).

## `sources/desktop/qtbase/tests/manual/examples/blurpicker/blureffect.cpp`
- **Purpose:** Implements a custom blur effect whose radius depends on item Y-position relative to a baseline.
- **Important symbols/config:**
  - `BlurEffect::adjustForItem()` computes `radius = qBound(0.0, (m_baseLine - item->pos().y()) / 32, 16.0)`.
  - Overrides `boundingRect()` and `draw()` to recalculate blur before painting/layout.
- **Dependencies:** `QGraphicsBlurEffect`, `QGraphicsItem`, `QPainter`, `qBound`.
- **Integration role:** Attached per icon in `BlurPicker`; creates depth cue while icons move.
- **Risks:**
  - `boundingRect() const` uses `const_cast` to mutate state; legal but side-effectful in const path.
  - Stores raw non-owning `QGraphicsItem*`; assumes lifetime is managed externally.
- **Study notes:** Illustrates dynamic effect parameters tied to scene geometry.

## `sources/desktop/qtbase/tests/manual/examples/blurpicker/blureffect.h`
- **Purpose:** Declares `BlurEffect` subclass API.
- **Important symbols/config:**
  - `setBaseLine(qreal)` controls blur reference line.
  - Overrides `boundingRect()` and `draw(QPainter*)`.
  - Members: `qreal m_baseLine; QGraphicsItem *item;`.
- **Dependencies:** `QGraphicsBlurEffect` (via `<QGraphicsEffect>`), `QGraphicsItem`.
- **Integration role:** Contract used by `BlurPicker::setIndex()` to update per-item blur baseline.
- **Risks:** No ownership annotations for `item`; pointer validity depends on scene item lifecycle.
- **Study notes:** Minimal extension pattern for Qt graphics effects.

## `sources/desktop/qtbase/tests/manual/examples/blurpicker/blurpicker.cpp`
- **Purpose:** Main interactive view logic: scene setup, icon carousel layout, animation, and input handling.
- **Important symbols/config:**
  - Constructor sets background, scene, animation (`400ms`, `InOutSine`), no frame, antialiasing.
  - `Q_PROPERTY` target `index` is animated via `QPropertyAnimation m_animation(this, "index")`.
  - `setIndex(qreal)` computes circular icon positions (`sin/cos`, rotated `-20°`) and updates blur baselines.
  - `setupScene()` loads icon pixmaps and assigns `BlurEffect` to each.
  - Arrow keys / mouse click left-right trigger index step animation.
- **Dependencies:** Qt Widgets/Graphics View stack, math helpers (`qSin`, `qCos`, `M_PI`), `BlurEffect`.
- **Integration role:** Core example behavior demonstrating Graphics View + effect + property animation.
- **Risks:**
  - `iconAngle = 2 * M_PI / m_icons.count()` would divide by zero if icon list becomes empty.
  - Baseline assignment is iteration-order dependent (uses running `qMax`), which may be subtle to maintainers.
  - `resizeEvent` intentionally empty; view does not adapt content on resize.
  - Redundant includes (`<QtCore/qmath.h>` and `<qmath.h>`).
- **Study notes:** Useful example of animating a custom property to drive full-scene transforms/effects.

## `sources/desktop/qtbase/tests/manual/examples/blurpicker/blurpicker.h`
- **Purpose:** Declares `BlurPicker` view class and animatable `index` property.
- **Important symbols/config:**
  - `Q_OBJECT` and `Q_PROPERTY(qreal index READ index WRITE setIndex)`.
  - Event overrides: keyboard, mouse, resize.
  - State: `m_index`, `m_icons`, `m_animation`.
- **Dependencies:** `QGraphicsView`, `QPropertyAnimation`, Qt meta-object system.
- **Integration role:** Public interface consumed by `main.cpp`; internal backbone for the demo.
- **Risks:** Event behavior is fixed-step and only active when animation is stopped; rapid input is intentionally dropped.
- **Study notes:** Clean pattern for property-driven animation in QWidget-based UI.

## `sources/desktop/qtbase/tests/manual/examples/blurpicker/blurpicker.pro`
- **Purpose:** Legacy qmake project definition for the same example.
- **Important symbols/config:**
  - `QT += widgets`
  - `SOURCES/HEADERS/RESOURCES` lists code + `blurpicker.qrc`.
  - Install path uses `$$[QT_INSTALL_EXAMPLES]/widgets/effects/blurpicker`.
- **Dependencies:** qmake + Qt Widgets module.
- **Integration role:** Backward-compatible build path alongside CMake.
- **Risks:** Dual build systems (`.pro` and `CMakeLists.txt`) can drift (files/resources/install layout).
- **Study notes:** Helpful for understanding older Qt example packaging conventions.

## `sources/desktop/qtbase/tests/manual/examples/blurpicker/blurpicker.qrc`
- **Purpose:** Qt Resource Collection manifest for image assets.
- **Important symbols/config:**
  - Single `<qresource prefix="/">` exposing files as `:/images/...`.
- **Dependencies:** Qt resource compiler (RCC), consumed by qmake build.
- **Integration role:** Enables runtime pixmap loading without filesystem dependency.
- **Risks:** Must stay synchronized with actual image files and CMake resource list.
- **Study notes:** Demonstrates canonical resource pathing used in the code (`QPixmap(":/images/...")`).

## `sources/desktop/qtbase/tests/manual/examples/blurpicker/main.cpp`
- **Purpose:** Application entry point for launching the demo view.
- **Important symbols/config:**
  - `QApplication app(...)`
  - Creates `BlurPicker`, sets title `"Application Picker"`, fixed size `400x300`, calls `show()`, then `app.exec()`.
- **Dependencies:** Qt Widgets runtime/event loop.
- **Integration role:** Wires the example class into an executable.
- **Risks:** Fixed window size limits adaptability for high-DPI/resizable testing scenarios.
- **Study notes:** Minimal Qt Widgets bootstrap for manual examples.

