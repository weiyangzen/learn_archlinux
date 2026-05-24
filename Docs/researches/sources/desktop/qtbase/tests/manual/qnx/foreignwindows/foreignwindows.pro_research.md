# Research: sources/desktop/qtbase/tests/manual/qnx/foreignwindows/foreignwindows.pro

Source group: `group-017245-9278ec7233f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qnx/foreignwindows/collector.cpp`

- **Purpose**
  - Implements a QWidget-based “collector” that listens to QNX native `screen_event_t` events and embeds matching foreign QNX windows into the Qt UI as child containers.
- **Important symbols / behavior**
  - `MANAGER_EVENT_NAME_SUGGESTION = 9999`: custom manager subtype gate.
  - `Collector::nativeEventFilter(...)`: only handles native events where `eventType == "screen_event_t"`.
  - Event routing chain:
    - `filterQnxScreenEvent` checks `SCREEN_PROPERTY_OBJECT_TYPE`.
    - `filterQnxScreenWindowEvent` dispatches by `SCREEN_PROPERTY_TYPE` (`CREATE`, `CLOSE`, `MANAGER`).
  - Create flow:
    - Reads foreign window parent group via `SCREEN_PROPERTY_PARENT`.
    - Reads collector’s own window group via `SCREEN_PROPERTY_GROUP`.
    - Only collects when groups match.
    - Wraps foreign window with `QWindow::fromWinId` + `QWidget::createWindowContainer`, stores in `m_collectibles`, adds to layout.
  - Close flow:
    - Finds matching collectible by `winId`, deletes container widget, erases entry.
  - Manager flow:
    - Checks subtype and optionally reads user data payload (`SCREEN_PROPERTY_USER_DATA`) but currently does not act on it.
- **Dependencies**
  - Qt Widgets (`QApplication`, `QWidget`, layouts), Qt GUI interop (`QWindow::fromWinId`), `QAbstractNativeEventFilter`.
  - QNX Screen API (`screen/screen.h`, property getters).
  - C runtime `strlen`, STL `std::find_if`.
- **Integration role**
  - Core runtime logic for this manual test app; bridges QNX compositor/windowing events into a visible Qt host for foreign windows.
- **Risks / caveats**
  - No return-code checks from `screen_get_*` calls; silent failures possible.
  - Fixed 256-byte buffers for group/parent names may truncate unexpectedly.
  - Assumes `windowHandle()` and `winId()` are valid at create-event time.
  - `filterQnxScreenWindowManagerNameEvent` reads payload but discards it (diagnostic-only behavior).
  - Lifetime coupling relies on `createWindowContainer` deleting wrapped `QWindow`; valid in Qt contract but worth verifying on target.
- **Study notes**
  - This is a platform-specific embedding pattern: native event filter + group matching + `fromWinId` containerization.
  - Group-based filtering is the key rule controlling which foreign windows are adopted.

---

### `sources/desktop/qtbase/tests/manual/qnx/foreignwindows/collector.h`

- **Purpose**
  - Declares `Collector` class interface and internal collectible tracking structure.
- **Important symbols / structure**
  - Inherits `QWidget` and `QAbstractNativeEventFilter`.
  - `Collectible { QWindow *window; QWidget *widget; }`.
  - `QList<Collectible> m_collectibles` holds active embedded foreign windows.
  - Private filter helpers mirror event dispatch stages (`screen` -> `window` -> subtype handlers).
- **Dependencies**
  - Qt core/gui/widgets headers plus QNX `screen/screen.h` type usage (`screen_event_t`, `screen_window_t`).
- **Integration role**
  - Defines the event-driven abstraction used by `main.cpp`; encapsulates all QNX-native handling behind a QWidget.
- **Risks / caveats**
  - Raw pointers in `Collectible` rely on external ownership/lifecycle discipline.
  - No explicit copy/move prevention shown (default QObject semantics usually non-copyable via QWidget, but struct contents are pointer-only).
- **Study notes**
  - Header is intentionally minimal; behavior is in `.cpp`, making this class a focused platform adapter.

---

### `sources/desktop/qtbase/tests/manual/qnx/foreignwindows/foreignwindows.pro`

- **Purpose**
  - qmake project definition for the manual QNX foreign-window test app.
- **Important configuration**
  - `TEMPLATE = app`
  - Sources: `main.cpp`, `collector.cpp`; header: `collector.h`
  - `QT += widgets`
  - `LIBS += -lscreen` (explicit link to QNX Screen library)
  - Install target: `$$[QT_INSTALL_EXAMPLES]/widgets/qnx/foreignwindows`
- **Dependencies**
  - qmake build system, Qt Widgets module, QNX `libscreen`.
- **Integration role**
  - Build/packaging glue connecting Qt test code to platform-native Screen API.
- **Risks / caveats**
  - qmake-based config (legacy in newer Qt workflows) may need translation in CMake-centric environments.
  - Hard dependency on QNX screen library limits portability.
- **Study notes**
  - Install path indicates this is an example/manual test artifact, not production library code.

---

### `sources/desktop/qtbase/tests/manual/qnx/foreignwindows/main.cpp`

- **Purpose**
  - Minimal app entrypoint to run and display `Collector`.
- **Important symbols / behavior**
  - Creates `QApplication`.
  - Instantiates `Collector`, resizes to `640x480`, shows it, enters event loop (`app.exec()`).
- **Dependencies**
  - Qt Widgets runtime and `collector.h`.
- **Integration role**
  - Bootstraps the manual test harness; all functional behavior is delegated to `Collector`.
- **Risks / caveats**
  - No CLI/config controls; fixed size and default behavior only.
- **Study notes**
  - Confirms test is interactive/manual by design, with no automated assertions.

