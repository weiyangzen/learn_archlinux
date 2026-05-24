# Research: sources/desktop/qtbase/src/platformsupport/input/vxtouch/qvxtouchhandler.cpp

Source group: `group-014514-0e5e46af0912`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/src/platformsupport/input/vxtouch/qvxtouchhandler.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/platformsupport/input/vxtouch/qvxtouchhandler.cpp)

- **Purpose**: Implements the VxWorks touch input pipeline from low-level `evdevLib` events to Qt `QWindowSystemInterface::handleTouchEvent()`, including optional filtering/prediction and per-screen mapping.
- **Important symbols/config**:
  - `QVxTouchScreenData`: core state machine (`m_contacts`, `m_lastContacts`, timestamps, ranges, transform, filtering flags).
  - `QVxTouchScreenHandler`: owns fd + `QSocketNotifier`, parses spec args (`rotate=`, `invertx`, `inverty`, `rangex=`, `rangey=`, `force_window`, `filtered`, `prediction=`), registers/unregisters `QPointingDevice`.
  - `QVxTouchScreenHandlerThread`: runs handler in daemon thread; when filtered, delays dispatch until `QEvent::UpdateRequest` and applies `QTouchFilter` smoothing + prediction.
  - `assignIds()`: fallback ID assignment when drivers omit `ABS_MT_TRACKING_ID`.
- **Dependencies**:
  - Qt internals: `QWindowSystemInterface`, `QPointingDevice(Private)`, `QGuiApplicationPrivate`, `QHighDpi`, `QOutputMapping`, `QTouchFilter`.
  - Platform: `evdevLib.h`, `ioctl` capability/axis queries, Unix fd read via `qt_safe_read`.
- **Integration role**:
  - Converts Type A / Type B / single-touch streams into normalized points, maps into screen/native geometry, sets pressure/area/velocity, then emits to Qt input stack.
  - Handles device hot-unplug (`ENODEV`) and deferred device deletion race with queued touch events.
- **Risks/edge cases**:
  - Normalization divides by `(hw_range_*_max - hw_range_*_min)`; invalid/zero ranges are warned but not hard-failed.
  - In Type B tracking-id handling, `m_contacts.contains(m_currentData.trackingId)` appears inconsistent with slot-keyed map usage; worth verifying intended logic.
  - Manual mutex lock/unlock in filtering path is correct but fragile vs RAII if future edits add early returns.
  - Filtering depends on reliable `requestUpdate()` behavior from platform windowing backend.
- **Study notes**:
  - Event-state transitions are centered in `processInputEvent()` at `SYN_REPORT`; read this first.
  - Screen routing behavior (`force_window` vs output mapping) is in `screenGeometry()`.
  - Filtered path is split across threads; compare unfiltered `reportPoints()` vs `filterAndSendTouchPoints()`.

### [sources/desktop/qtbase/src/platformsupport/input/vxtouch/qvxtouchhandler_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/platformsupport/input/vxtouch/qvxtouchhandler_p.h)

- **Purpose**: Private declarations for Vx touch handler and its worker thread.
- **Important symbols/config**:
  - `QVxTouchScreenHandler`: fd reader + device registrar; signal `touchPointsUpdated()`.
  - `QVxTouchScreenHandlerThread`: daemon-thread wrapper with event filter and smoothing dispatch.
  - `FilteredTouchPoint`: per-id filter state (`QTouchFilter x/y` + last touchpoint snapshot).
- **Dependencies**:
  - Private Qt headers (`qthread_p.h`, `qwindowsysteminterface.h`, `qtouchfilter_p.h`), so ABI/API stability is intentionally not guaranteed.
- **Integration role**:
  - Defines the boundary used by manager/device-discovery layer (`QVxTouchManager`) to create and track per-device handlers.
- **Risks/edge cases**:
  - Private-header coupling means upstream Qt internal refactors can break this component.
  - Thread/event-filter behavior is central; misuse of lifecycle order would risk stale pointers.
- **Study notes**:
  - Use this header to map responsibilities before reading cpp implementations; friends indicate tight coupling with `QVxTouchScreenData`.

### [sources/desktop/qtbase/src/platformsupport/input/vxtouch/qvxtouchmanager.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/platformsupport/input/vxtouch/qvxtouchmanager.cpp)

- **Purpose**: Manages discovery/lifecycle of multiple touch devices and updates global touch-device count.
- **Important symbols/config**:
  - Reads `QT_QPA_VXEVDEV_TOUCHSCREEN_PARAMETERS` (overrides passed specification).
  - Enables debug via `QT_QPA_VXEVDEV_DEBUG`.
  - Uses `QEvdevUtil::parseSpecification()` for `spec` + explicit device list.
- **Dependencies**:
  - `QDeviceDiscovery` for dynamic detect/remove.
  - `QInputDeviceManagerPrivate` + `QGuiApplicationPrivate` to publish active registered touch-device count.
  - `DeviceHandlerList<QVxTouchScreenHandlerThread>` for per-node handler ownership.
- **Integration role**:
  - Entry point for plugin-side orchestration: creates per-device handler threads, listens for registration completion, and keeps Qt’s device manager synchronized.
- **Risks/edge cases**:
  - `addDevice()` checks `if (handler)` after `make_unique` (effectively always true unless exception); real failures are deferred inside handler init.
  - Device-count accuracy depends on asynchronous `touchDeviceRegistered` signal timing.
- **Study notes**:
  - Follow `addDevice()`/`removeDevice()` with `updateInputDeviceCount()` to understand hotplug behavior and count semantics.

### [sources/desktop/qtbase/src/platformsupport/input/vxtouch/qvxtouchmanager_p.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/platformsupport/input/vxtouch/qvxtouchmanager_p.h)

- **Purpose**: Private interface for the touch manager that coordinates multiple device-handler threads.
- **Important symbols/config**:
  - `QVxTouchManager` API: constructor + `addDevice`, `removeDevice`, `updateInputDeviceCount`.
  - State: `m_spec` and `DeviceHandlerList<QVxTouchScreenHandlerThread> m_activeDevices`.
- **Dependencies**:
  - `QtInputSupport/private/devicehandlerlist_p.h` and QObject infrastructure.
- **Integration role**:
  - Thin orchestration layer above handler threads; connects discovery and Qt input-device accounting.
- **Risks/edge cases**:
  - As a private header, subject to internal Qt changes.
  - Correctness hinges on `DeviceHandlerList` remove/add semantics and async thread lifecycle.
- **Study notes**:
  - Minimal by design; behavior detail lives in `qvxtouchmanager.cpp` and handler thread implementation.

