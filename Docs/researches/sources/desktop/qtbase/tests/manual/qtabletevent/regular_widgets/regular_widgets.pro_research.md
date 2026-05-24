# Research: sources/desktop/qtbase/tests/manual/qtabletevent/regular_widgets/regular_widgets.pro

Source group: `group-017262-2010812082e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qtabletevent/regular_widgets/CMakeLists.txt`
- **Purpose:** Defines the CMake build target for the manual tablet-event test app `regular_widgets`.
- **Important config/symbols:** `qt_internal_add_manual_test(regular_widgets ...)`, `GUI`, `SOURCES main.cpp`.
- **Dependencies:** Links `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets` (notably private Qt APIs are required).
- **Integration role:** Registers this as a Qt **manual** test binary under `qtabletevent`, used for interactive input-device behavior checks rather than automated CI assertions.
- **Risks:** Private-module linkage (`*Private`) increases fragility across Qt internal API changes.
- **Study notes:** Compare with `.pro` to ensure feature parity between CMake/qmake paths.

### `sources/desktop/qtbase/tests/manual/qtabletevent/regular_widgets/main.cpp`
- **Purpose:** Interactive visual/debug harness for tablet, mouse, touch, proximity, and device enumeration behavior in QWidget-based UI.
- **Important symbols/configuration:**
  - `TabletPointType`, `TabletPoint`: event sample model (position, type, button, pointer type, pressure, rotation).
  - `ProximityEventFilter`: global app event filter tracking `TabletEnterProximity` / `TabletLeaveProximity`.
  - `EventReportWidget`: core canvas; handles `tabletEvent`, mouse handlers, generic `event()` for touch, `paintEvent`, and per-second stats via `timerEvent`.
  - `DevicesDialog`: dumps `QInputDevice::devices()` into read-only text view.
  - `MainWindow`: wiring for menus (`Clear`, `Show Devices`, `Quit`) and Windows-only WinTab toggle.
  - Windows-only native integration via `QNativeInterface::Private::QWindowsApplication` and `QGuiApplicationPrivate::platformIntegration()`.
- **Dependencies:** Qt Widgets stack plus private GUI internals on Windows; uses event classes (`QTabletEvent`, `QPointerEvent`, `QMouseEvent`) and painting APIs.
- **Integration role:** Human-operated diagnostics tool to validate event routing, event rates, pressure/rotation rendering, proximity crosshair behavior, and backend switching (WinTab on Windows).
- **Risks / gotchas:**
  - `Q_ASSERT(false)` on unexpected tablet event type is debug-only; release builds won’t hard-fail.
  - Press/release `TabletPoint` construction passes `event->rotation()` into the `pressure` slot (due ctor arg order), so stored pressure for those samples is not meaningful.
  - `outputMouseEvent()` suppresses repeated move logs and never resets `m_lastIsMouseMove`; effectively only first move is logged per run.
  - Uses private Qt APIs and Windows-native interface that can shift across Qt versions/platform backends.
- **Study notes:**
  - Verify whether tablet events are accepted/propagated as intended after calling `QWidget::tabletEvent(event)`.
  - On Windows, test with WinTab enabled/disabled and compare event patterns.
  - Observe stats (`moves/sec`, `frames/sec`) under high-rate stylus input for rendering/event throughput characteristics.

### `sources/desktop/qtbase/tests/manual/qtabletevent/regular_widgets/regular_widgets.pro`
- **Purpose:** qmake build recipe for the same manual app.
- **Important config/symbols:** `TEMPLATE = app`, `QT += widgets gui-private core-private`, `SOURCES += main.cpp`.
- **Dependencies:** Mirrors CMake private/public module usage through qmake module flags.
- **Integration role:** Legacy/alternate build-system support so the manual test can be built in qmake-based workflows.
- **Risks:** Potential drift from CMake target settings over time if one file is updated without the other.
- **Study notes:** Keep `.pro` and `CMakeLists.txt` aligned for modules, source list, and test intent.

