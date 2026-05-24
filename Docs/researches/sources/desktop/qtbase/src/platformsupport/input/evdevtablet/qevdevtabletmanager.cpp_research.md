# Research: sources/desktop/qtbase/src/platformsupport/input/evdevtablet/qevdevtabletmanager.cpp

Source group: `group-014506-5a88a0252ce9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/platformsupport/input/evdevtablet/qevdevtablethandler.cpp`
- **Purpose:** Implements low-level evdev tablet ingestion: opens `/dev/input/event*`, reads `input_event` batches, tracks stylus state, and emits Qt tablet/proximity events via `QWindowSystemInterface`.
- **Important symbols/configuration:**
  - `Q_LOGGING_CATEGORY(qLcEvdevTablet, "qt.qpa.input")` for debug/warn logging.
  - `QEvdevTabletData` holds axis limits (`minValues/maxValues`) and live/report state (`x/y/pressure/distance`, `down`, `tool`, last reported values).
  - `processInputEvent()` maps `EV_ABS` (`ABS_X/Y/PRESSURE/DISTANCE`) and `EV_KEY` (`BTN_TOUCH`, `BTN_TOOL_PEN`, `BTN_TOOL_RUBBER`), then triggers `report()` on `EV_SYN/SYN_REPORT`.
  - `queryLimits()` uses `EVIOCGABS` and `EVIOCGNAME`; warns if X/Y limits invalid/unset.
  - `QEvdevTabletHandlerThread` runs each handler in its own `QDaemonThread` event loop.
- **Dependencies:**
  - Linux/FreeBSD evdev headers (`linux/input.h` or `dev/evdev/input.h`), `ioctl`, `QT_OPEN/QT_READ/QT_CLOSE`.
  - Qt GUI/input internals: `QGuiApplication`, `QPointingDevice`, `QWindowSystemInterface`, `QSocketNotifier`.
- **Integration role:** Device-facing backend for the evdev tablet plugin path; translates kernel input stream into Qt’s platform event pipeline and exposes `deviceId()` (fd) as a stable identifier.
- **Risks / edge cases:**
  - Position normalization divides by `(max-min)` for X/Y without zero-range guard; invalid limits can produce undefined values.
  - `SYN_REPORT` suppression via `lastEventType != EV_SYN` avoids repeats but may hide some synchronization semantics from atypical drivers.
  - Mapping uses only primary screen geometry (`primaryScreen()->geometry()`), so multi-screen/tablet mapping is simplistic.
  - On unplug (`ENODEV`) it stops notifier and closes fd; no local reconnection logic (handled at manager/discovery layer).
- **Study notes:** Event emission is gated mostly by contact state (`down || lastReportDown`), with explicit proximity enter/leave handling and a “freeze last pos/tool on lift” safeguard to avoid spurious zeroed values.

## FILE: `sources/desktop/qtbase/src/platformsupport/input/evdevtablet/qevdevtablethandler_p.h`
- **Purpose:** Private declarations for tablet handler and worker thread.
- **Important symbols/configuration:**
  - `QEvdevTabletHandler` API: ctor, dtor, `deviceId()`, `readData()`, private `queryLimits()`.
  - Members: `m_fd`, `m_device`, `m_notifier`, private data pointer `d`.
  - `QEvdevTabletHandlerThread : QDaemonThread` owns lifecycle and exposes `handler()`.
  - `Q_DECLARE_LOGGING_CATEGORY(qLcEvdevTablet)` ties to cpp logging category.
- **Dependencies:** `QObject`, `QString`, `QThread`, `QLoggingCategory`, private `qthread_p.h`.
- **Integration role:** Defines the private ABI contract used by manager and backend internals; not public Qt API.
- **Risks:** `handler()` returns raw pointer owned by thread context; callers must not assume cross-thread safety or long-lived validity.
- **Study notes:** Clear separation between I/O object and thread wrapper keeps event loop/threading concerns localized.

## FILE: `sources/desktop/qtbase/src/platformsupport/input/evdevtablet/qevdevtabletmanager.cpp`
- **Purpose:** High-level tablet device orchestration: parse spec/env config, create/remove per-device handler threads, and maintain tablet device count.
- **Important symbols/configuration:**
  - Env toggles:
    - `QT_QPA_EVDEV_DEBUG` enables debug logging category.
    - `QT_QPA_EVDEV_TABLET_PARAMETERS` overrides constructor specification.
  - `QEvdevUtil::parseSpecification()` provides `spec` + explicit device list.
  - Auto-discovery fallback via `QDeviceDiscovery::create(Device_Tablet)` with `scanConnectedDevices()`, `deviceDetected`, `deviceRemoved`.
  - `updateDeviceCount()` updates `QInputDeviceManager::DeviceTypeTablet`.
- **Dependencies:**
  - `QtInputSupport` (`qevdevutil_p.h`, `DeviceHandlerList`).
  - `QtDeviceDiscoverySupport` (`QDeviceDiscovery`).
  - Qt GUI private device manager internals (`qguiapplication_p.h`, `qinputdevicemanager_p_p.h`).
- **Integration role:** Entry-point coordinator for evdev tablet backend in Qt platform input support; bridges configuration and hotplug into active handler set.
- **Risks / edge cases:**
  - `addDevice()` unconditionally constructs thread object; dedup/replace semantics depend on `DeviceHandlerList` behavior.
  - No explicit error probe of handler fd before adding; failures may only surface through handler logging/state.
- **Study notes:** Design supports both static device lists and dynamic hotplug, with central device-count signaling to Qt input infrastructure.

## FILE: `sources/desktop/qtbase/src/platformsupport/input/evdevtablet/qevdevtabletmanager_p.h`
- **Purpose:** Private manager class declaration for evdev tablet backend.
- **Important symbols/configuration:**
  - `QEvdevTabletManager` methods: ctor/dtor, `addDevice`, `removeDevice`, private `updateDeviceCount`.
  - State: `m_spec` and `m_activeDevices` (`QtInputSupport::DeviceHandlerList<QEvdevTabletHandlerThread>`).
- **Dependencies:** `QObject`, `QHash`, `QSocketNotifier`, input-support private container type.
- **Integration role:** Internal control surface used by platform plugin setup code to manage tablet backend lifecycle.
- **Risks:** Private header with explicit non-API warning; internal changes across Qt versions are expected and can break out-of-tree consumers.
- **Study notes:** Manager keeps ownership centralized in `DeviceHandlerList`, avoiding manual thread pointer bookkeeping in calling code.

