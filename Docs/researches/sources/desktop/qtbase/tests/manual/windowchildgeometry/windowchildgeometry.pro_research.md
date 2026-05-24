# Research: sources/desktop/qtbase/tests/manual/windowchildgeometry/windowchildgeometry.pro

Source group: `group-017393-733383efed4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/windowchildgeometry/CMakeLists.txt`
- **Purpose**: Defines the manual test target `windowchildgeometry` in Qt’s CMake build.
- **Important symbols/configuration**:
  - `qt_internal_add_manual_test(windowchildgeometry ...)`
  - `GUI` test category.
  - Sources include local files plus shared `../windowflags/controls.cpp/.h`.
  - `INCLUDE_DIRECTORIES ../windowflags`.
  - Links `Qt::Gui` and `Qt::Widgets`.
- **Dependencies**: Qt internal CMake API + Widgets/Gui modules + sibling `windowflags` test utilities.
- **Integration role**: CMake-side equivalent of the `.pro` file; builds the same manual test app in modern Qt build flow.
- **Risks**: Relative path dependency on `../windowflags` can break if test tree layout changes.
- **Study notes**: Compare with `.pro` for migration consistency; this target is intentionally manual (not automated CI behavior test).

### FILE: `sources/desktop/qtbase/tests/manual/windowchildgeometry/controllerwidget.cpp`
- **Purpose**: Implements the full manual UI and behavior for interactively testing geometry/frame-position/state behavior of `QWindow` (and scaffolding for `QWidget`) including child-window attach/detach and movement.
- **Important symbols/configuration**:
  - `CoordinateControl`: two spinboxes (`x`,`y`) emitting `QPoint`/`QSize` changes.
  - `RectControl`: combines position + size controls into a `QRect` editor.
  - `BaseWindowControl`: event-filter-driven sync layer (tracks move/resize/mouse events; pushes UI edits back to target object through virtual adapters).
  - `WidgetWindowControl`: `QWidget` adapter; handles `setWindowFlags()` visibility side effect by re-showing when needed.
  - `Window`: custom `QWindow` with `QBackingStore` rendering, random fill color, diagonal lines, drag-to-move via mouse handlers.
  - `WindowControl`: `QWindow` adapter plus buttons for show/hide/raise/lower, attach toggle, and dynamic child window creation.
  - `ControllerWidget`: main window, menu/exit action, optional `-offset` arg handling, initial test window setup (`Window` flags, frame position, size), and embeds `WindowControl`.
  - Platform hint: `_q_platform_MacUseNSWindow` property set on test `Window`.
- **Dependencies**:
  - Qt Widgets (`QMainWindow`, layouts, controls, labels, buttons, menu/action).
  - Qt Gui/Windowing (`QWindow`, `QBackingStore`, `QPainter`, events, flags/states).
  - Shared `windowflags/controls.h` (`WindowStatesControl`, `ControlLayoutMargin`).
- **Integration role**: Core behavioral test harness for manual debugging of child-window geometry semantics across platforms/window systems.
- **Risks**:
  - Heavy use of old SIGNAL/SLOT string syntax reduces compile-time checking.
  - `toggleAttachWindow()` stores raw parent pointer; assumptions about parent lifetime are manual-test acceptable but fragile in production patterns.
  - Typo-level UI strings (`"Rase Window"`, `"hide Window"`) indicate test-only polish level.
  - Event filter updates UI on frequent events; fine for manual tool but chatty/noisy for large-scale use.
- **Study notes**:
  - Key pattern: abstract geometry operations behind virtual methods in `BaseWindowControl` to reuse identical control UI for `QWidget`/`QWindow`.
  - Good place to study differences between `geometry()`, `framePosition()`, `pos()/position()`, and mapping-to-global semantics.
  - Child creation path (`addChildWindow`) is useful for reproducing reparenting edge cases.

### FILE: `sources/desktop/qtbase/tests/manual/windowchildgeometry/controllerwidget.h`
- **Purpose**: Declares controller/test UI types and abstraction interfaces used by the manual app.
- **Important symbols/configuration**:
  - `CoordinateControl`, `RectControl`, `BaseWindowControl`, `ControllerWidget`.
  - `BaseWindowControl` pure virtual adapter methods:
    - geometry get/set
    - frame-position get/set
    - map-to-global
  - `ControllerWidget` owns test window via `QScopedPointer<QWindow>`.
- **Dependencies**:
  - Qt Widgets core headers (`QMainWindow`, `QGroupBox`) and forward declarations (`QSpinBox`, `QLabel`, `QGridLayout`).
- **Integration role**: Public contract for the `.cpp` implementation; enables polymorphic control across different window object types.
- **Risks**:
  - `BaseWindowControl` works on `QObject*` with downcasts in subclasses; type safety depends on correct subclass pairing.
- **Study notes**:
  - Header exposes the architectural intent clearly: generic controller core + backend-specific adapters.

### FILE: `sources/desktop/qtbase/tests/manual/windowchildgeometry/main.cpp`
- **Purpose**: Minimal Qt Widgets app entry point for launching `ControllerWidget`.
- **Important symbols/configuration**:
  - `QApplication a(argc, argv);`
  - Instantiate/show `ControllerWidget`.
  - `return a.exec();`
- **Dependencies**: Qt Widgets runtime/event loop + `controllerwidget.h`.
- **Integration role**: Bootstrap for manual executable target.
- **Risks**: None beyond normal GUI startup assumptions.
- **Study notes**: Standard manual-test `main`; all interesting behavior is in controller/window classes.

### FILE: `sources/desktop/qtbase/tests/manual/windowchildgeometry/windowchildgeometry.pro`
- **Purpose**: qmake build definition for the same manual test app (legacy/parallel to CMake).
- **Important symbols/configuration**:
  - `QT += core gui widgets`
  - `TARGET = windowchildgeometry`, `TEMPLATE = app`
  - Includes `../windowflags`, sources and headers mirror CMake definition.
- **Dependencies**: qmake toolchain + Qt Core/Gui/Widgets + shared `windowflags` utility files.
- **Integration role**: Supports qmake-based builds and validates parity with CMake target composition.
- **Risks**:
  - Dual build-system files can drift (source list/options mismatch) if not maintained together.
- **Study notes**:
  - Useful migration checkpoint: verify CMake and qmake include exactly the same test sources and shared helpers.

