# Research: sources/desktop/qtbase/tests/manual/qtabletevent/device_information/device_information.pro

Source group: `group-017260-53e7df6e64f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/qtabletevent/device_information/CMakeLists.txt`
- **Purpose**: CMake build definition for a manual Qt test app named `tablet_device_info`.
- **Important configuration/symbols**:
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)` declares required Qt modules.
  - `qt_add_executable(tablet_device_info ...)` builds from `main.cpp`, `tabletwidget.h/.cpp`.
  - `AUTOMOC TRUE` enables Qt meta-object code generation.
  - `target_link_libraries(... Qt::Widgets)` links widget stack (and transitively required Qt pieces).
- **Dependencies**: CMake `>=3.19`, Qt6 Core/Gui/Widgets.
- **Integration role**: Modern Qt6 build path for this manual test under `qtabletevent/device_information`.
- **Risks/notes**:
  - Links only `Qt::Widgets`; usually fine due to transitive deps, but explicit `Qt::Gui` link could be clearer.
  - Coexists with qmake `.pro`; dual build systems can drift if one file list changes.

### FILE: `sources/desktop/qtbase/tests/manual/qtabletevent/device_information/device_information.pro`
- **Purpose**: qmake project file for the same manual test application.
- **Important configuration/symbols**:
  - `QT += widgets`
  - `SOURCES += main.cpp tabletwidget.cpp`
  - `HEADERS += tabletwidget.h`
- **Dependencies**: Qt Widgets module via qmake.
- **Integration role**: Legacy/alternate build path (qmake) for environments not using CMake.
- **Risks/notes**:
  - Must stay in sync with `CMakeLists.txt`.
  - Minimal module declaration relies on `widgets` pulling needed GUI pieces.

### FILE: `sources/desktop/qtbase/tests/manual/qtabletevent/device_information/main.cpp`
- **Purpose**: App entry point; configures whether tablet-originated mouse events are also displayed.
- **Important symbols/logic**:
  - Parses args: `--mouse/-mouse` enables mouse-event display; `--nomouse/-nomouse` disables.
  - Logs chosen mode with `qDebug()`.
  - Constructs `TabletWidget(mouseToo)`, then `showMaximized()`, then `app.exec()`.
- **Dependencies**: `QApplication`, `QDebug`, local `TabletWidget`.
- **Integration role**: Runtime wiring between command-line mode and event-visualization widget.
- **Risks/notes**:
  - `mouseToo` defaults to `false`; explicit nomouse checks are redundant but harmless.
  - No CLI help/usage text; behavior is discoverable only via debug output.

### FILE: `sources/desktop/qtbase/tests/manual/qtabletevent/device_information/tabletwidget.cpp`
- **Purpose**: Core event-inspection implementation; captures tablet/mouse/wheel events and renders live device/event diagnostics.
- **Important symbols/logic**:
  - `TabletWidget::TabletWidget(bool)`:
    - Sets white/black palette for readability.
    - Installs global event filter via `qApp->installEventFilter(this)`.
    - Binds quit shortcut `QKeySequence::Quit` to `qApp->quit()`.
  - `eventFilter(...)`:
    - Handles `TabletEnterProximity/Leave/Move/Press/Release`, extracts `QTabletEvent` fields (device pointer, pos/global pos, tilt, pressure, rotation, buttons, modifiers, timestamp).
    - Optionally handles `MouseMove` if `mMouseToo`.
    - Counts `QEvent::Wheel` in `mWheelEventCount`.
    - Calls `update()` when visible.
  - `paintEvent(...)`:
    - Builds formatted text summary of latest event and device metadata (`seatName`, `name`, `type`, `pointerType`, `capabilities`, `uniqueId`).
    - Includes button/modifier and pressure/tilt/rotation metrics; draws with `QPainter::drawText`.
  - Enum/string helpers:
    - `deviceTypeToString`, `pointerTypeToString`, `pointerCapabilitiesToString`, `buttonToString`, `buttonsToString`, `modifiersToString`.
    - Use Qt meta-object enumerators for readable names.
  - `tabletEvent(QTabletEvent*)` just accepts event.
- **Dependencies**: Qt event system (`QEvent`, `QTabletEvent`, `QMouseEvent`, `QWheelEvent`), input-device APIs (`QInputDevice`, `QPointingDevice`), paint stack (`QPainter`), Qt meta-object reflection.
- **Integration role**: Primary manual-debug surface for tablet device reporting and event semantics in Qt input stack.
- **Risks/notes**:
  - Global event filter observes app-wide events; useful for diagnostics but can include noise from unrelated widgets.
  - C-style casts from `QEvent*` to specific event types rely on prior `type()` checks (safe in current flow, but brittle if cases change).
  - `buttonToString()` queries `"MouseButtons"` from `QObject::staticMetaObject`; if enum lookup fails, string conversion may return null/empty.
  - `tabletEvent()` accepts but does not update state; actual capture happens in event filter path.

### FILE: `sources/desktop/qtbase/tests/manual/qtabletevent/device_information/tabletwidget.h`
- **Purpose**: Declares `TabletWidget`, a QWidget subclass for displaying last tablet/mouse event attributes.
- **Important symbols/state**:
  - Event handlers: `eventFilter`, `tabletEvent`, `paintEvent`.
  - Conversion helpers for device/button/modifier/capability stringification.
  - `resetAttributes()` clears captured state.
  - Key members:
    - `mDev` (`QPointer<const QPointingDevice>`)
    - event data (`mType`, positions, tilt/pressure/rotation, buttons/modifiers, timestamp)
    - mode/count (`mMouseToo`, `mWheelEventCount`)
    - `mQuitShortcut`
- **Dependencies**: `QWidget`, `QTabletEvent`, `QPointingDevice`, `QShortcut`, `QPointer`.
- **Integration role**: State model and interface for the visualization implementation in `tabletwidget.cpp`.
- **Risks/notes**:
  - No `Q_OBJECT` macro needed here (no signals/slots declared), consistent with implementation.
  - `mType` initialized via `resetAttributes()` to `0`; paint output assumes known event types, so non-event initial state yields partial info until first event.

