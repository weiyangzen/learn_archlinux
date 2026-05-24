# Research: sources/desktop/qtbase/tests/manual/windowgeometry/controllerwidget.cpp

Source group: `group-017395-99219ca280df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/windowgeometry/CMakeLists.txt`
- **Purpose:** Defines the `windowgeometry` manual test binary in Qt’s CMake build.
- **Important config/symbols:** `qt_internal_add_manual_test(windowgeometry)` with `GUI`; sources include local files plus `../windowflags/controls.cpp`; include dir `../windowflags`; links `Qt::Gui` and `Qt::Widgets`.
- **Dependencies:** Qt GUI/Widgets modules and shared manual-control helpers from `tests/manual/windowflags`.
- **Integration role:** Modern build-system entry for this manual test; mirrors what `.pro` does for qmake.
- **Risks:** Relative cross-test include/source paths can break if test directory layout changes.
- **Study notes:** Compare with `windowgeometry.pro` to understand Qt’s dual build-system support during transition periods.

### `sources/desktop/qtbase/tests/manual/windowgeometry/controllerwidget.cpp`
- **Purpose:** Implements the interactive manual test UI that manipulates and observes geometry/state for one `QWidget` and one `QWindow`.
- **Important symbols/configuration:**
  - `CoordinateControl`, `RectControl`: small editors for point/size/rect values.
  - `BaseWindowControl`: shared controller logic via virtual adapters for `QWidget`/`QWindow`.
  - `WidgetWindowControl`, `WindowControl`: concrete adapters for widget/window APIs.
  - `Window` (`QWindow` + `QBackingStore`): simple rendered target (cross lines) for visual behavior checks.
  - `ControllerWidget`: top-level test harness; parses args like `-offset`, `-layout`, `-widget*`, `-window*`.
  - Uses old `SIGNAL`/`SLOT` connection syntax and `controllerwidget.moc` include.
- **Dependencies:** Qt Widgets/Gui classes; `controls.h` from sibling test (for `TypeControl`, `HintControl`, `WindowStatesControl`, layout constants).
- **Integration role:** Core behavior of the manual test; wires user controls to live geometry/flags/state mutations and displays event counters/positions.
- **Risks:**
  - Manual-test-only quality (not automated assertions).
  - Old string-based signal-slot connections lose compile-time checking.
  - Geometry spinbox limits fixed to `0..2000`, which may clip edge cases on large/negative-coordinate setups.
  - `setWindowFlags()` on `QWidget` hides the widget; code compensates by re-showing, but this is behavior-sensitive across platforms.
- **Study notes:** Key abstraction is `BaseWindowControl` virtual object adapters; this cleanly exposes API differences between `QWidget` and `QWindow` while keeping one control surface.

### `sources/desktop/qtbase/tests/manual/windowgeometry/controllerwidget.h`
- **Purpose:** Declares the UI control classes and abstraction boundary for geometry/state control.
- **Important symbols/configuration:**
  - `CoordinateControl` emits both `pointValueChanged` and `sizeValueChanged` from same spinboxes.
  - `RectControl` composes point+size controls and emits aggregate `changed(QRect)`.
  - `BaseWindowControl` defines virtual object API (`geometry`, frame position, flags, map-to-global) and common event-filter/refresh flow.
  - `ControllerWidget` owns test targets via `QScopedPointer<QWidget>` and `QScopedPointer<QWindow>`.
- **Dependencies:** Qt Widgets core types; forward-declared helper controls from `controls.h` included in `.cpp`.
- **Integration role:** Contract layer that enables polymorphic control of two window abstractions without duplicating core UI/event logic.
- **Risks:** `BaseWindowControl` depends on installed event filter on externally mutable objects; lifecycle assumptions are safe here because `ControllerWidget` owns both targets.
- **Study notes:** Header is useful to map responsibilities before reading implementation; virtual API names mirror exact Qt APIs used in each concrete subclass.

### `sources/desktop/qtbase/tests/manual/windowgeometry/main.cpp`
- **Purpose:** Minimal app entrypoint for the manual test.
- **Important symbols/configuration:** Creates `QApplication`, instantiates `ControllerWidget`, calls `show()`, enters event loop via `exec()`.
- **Dependencies:** Qt Widgets runtime and `ControllerWidget`.
- **Integration role:** Launch glue only.
- **Risks:** None beyond normal GUI startup dependency on platform plugin.
- **Study notes:** All meaningful logic is in `ControllerWidget`.

### `sources/desktop/qtbase/tests/manual/windowgeometry/windowgeometry.pro`
- **Purpose:** qmake project definition for the same manual test.
- **Important config/symbols:** `QT += core gui widgets`; `TEMPLATE = app`; includes shared `../windowflags/controls.cpp/.h`; adds include path for `../windowflags`.
- **Dependencies:** Same functional deps as CMake target, but via qmake syntax.
- **Integration role:** Legacy/parallel build entry for environments still using qmake.
- **Risks:** Build-definition drift risk versus `CMakeLists.txt` if one is edited without the other.
- **Study notes:** Presence of both `.pro` and CMake indicates historical compatibility coverage across Qt build tooling.

