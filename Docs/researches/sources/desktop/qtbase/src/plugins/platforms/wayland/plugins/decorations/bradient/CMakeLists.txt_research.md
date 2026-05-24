# Research: sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/decorations/bradient/CMakeLists.txt

Source group: `group-014614-3d03de4ece93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/decorations/bradient/CMakeLists.txt`

- **Purpose**: Declares and builds the `QWaylandBradientDecorationPlugin` Wayland client-side decoration plugin (output name `bradient`).
- **Important configuration/symbols**:
  - `qt_internal_add_plugin(...)` with `PLUGIN_TYPE wayland-decoration-client`.
  - `OUTPUT_NAME bradient` controls the runtime plugin name used by Qt plugin loading.
  - `QT_LICENSE_ID QT_COMMERCIAL_OR_LGPL3` marks licensing path for this target.
  - Comment notes ignored qmake key: `OTHER_FILES = "bradient.json"` (still used via C++ metadata).
- **Dependencies**:
  - Qt libs: `Qt::Core`, `Qt::Gui`, `Qt::WaylandClientPrivate`.
  - External Wayland client lib target: `Wayland::Client`.
- **Integration role**: Build-system registration point that makes the decoration available as a loadable Wayland decoration plugin in Qt’s platform plugin ecosystem.
- **Risks/notes**:
  - Depends on private Qt Wayland client APIs, so internal API churn can break compilation across Qt revisions.
  - Plugin discovery relies on matching metadata key/name conventions (`bradient`) with runtime selection logic elsewhere.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/decorations/bradient/bradient.json`

- **Purpose**: Minimal plugin metadata key file for Qt plugin factory matching.
- **Important configuration/symbols**:
  - `"Keys": [ "bradient" ]` is the lookup key exposed by `Q_PLUGIN_METADATA`.
- **Dependencies**:
  - Consumed by Qt plugin metadata system via `FILE "bradient.json"` in `main.cpp`.
- **Integration role**: Connects runtime string-based decoration selection to this plugin implementation.
- **Risks/notes**:
  - Any mismatch between key (`bradient`) and caller expectations prevents plugin selection.
  - Single-key metadata means no alias/fallback names.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/wayland/plugins/decorations/bradient/main.cpp`

- **Purpose**: Implements a custom Wayland client-side window decoration (titlebar, controls, resizing/moving) and exposes it through a Qt decoration plugin class.
- **Important symbols/configuration**:
  - Constants: `BUTTON_SPACING`, `BUTTON_WIDTH`, `BUTTONS_RIGHT_MARGIN`.
  - `enum Button { None, Close, Maximize, Minimize }` and `m_clicking` track click-release button activation.
  - Core class: `QWaylandBradientDecoration : QWaylandAbstractDecoration`.
  - Geometry APIs: `margins()`, `closeButtonRect()`, `maximizeButtonRect()`, `minimizeButtonRect()`.
  - Event handling: `handleMouse`, `handleTouch`, `processPointerTop/Bottom/Left/Right`.
  - Button actions:
    - Close via `QWindowSystemInterface::handleCloseEvent(window())`.
    - Maximize toggle via XOR on `Qt::WindowMaximized`.
    - Minimize via `setWindowState(Qt::WindowMinimized)`.
  - Plugin entry: `QWaylandBradientDecorationPlugin` + `Q_PLUGIN_METADATA(... FILE "bradient.json")`.
- **Dependencies**:
  - Qt GUI painting/input (`QPainter`, `QPalette`, `QCursor`, etc.).
  - Qt Wayland private classes (`qwaylandabstractdecoration_p.h`, `qwaylandwindow_p.h`, input/display/shell internals).
  - Compile-time cursor feature flags (`QT_CONFIG(cursor)` branches).
- **Integration role**:
  - Runtime decoration provider instantiated by Qt Wayland decoration factory.
  - Handles border hit-testing for resize/move and titlebar controls for non-server-side decoration scenarios.
- **Risks**:
  - Uses private Qt Wayland headers; high fragility across internal refactors.
  - Potential logic inconsistency: `processPointerTop` corner check uses `local.y() <= margins().bottom()` while in top-region flow; likely intended top-margin comparison, could affect corner resize hitbox behavior.
  - `handleTouch` only handles `Pressed`; no release/drag semantics for touch button interactions beyond immediate action.
  - Debug logging in `paint()` (`qCDebug`) may be noisy if enabled.
- **Study notes**:
  - Decoration margins are fixed (`QMargins(3, 30, 3, 3)`), with no explicit shadow margins (`ShadowsOnly` returns zero).
  - Title clipping dynamically reserves space for whichever leftmost visible control button is present.
  - Button slot layout is conditional, ensuring stable right alignment as button availability changes with window flags.

