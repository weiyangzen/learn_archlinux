# Research: sources/desktop/qtbase/src/platformsupport/input/evdevtouch/qevdevtouchhandler_p.h

Source group: `group-014507-dc9a3e9b284a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### sources/desktop/qtbase/src/platformsupport/input/evdevtouch/qevdevtouchhandler.cpp
- **Purpose**: Core evdev touchscreen pipeline. Opens `/dev/input/event*`, parses Linux input events (type A/B MT protocols), converts contacts to Qt touch points, and dispatches via `QWindowSystemInterface`.
- **Important symbols/config**
  - `QEvdevTouchScreenData`: mutable event state (contacts, slots, timestamps, ranges, rotation/inversion transform, screen mapping, filtering).
  - `QEvdevTouchScreenHandler`: device FD/notifier lifecycle, event read loop, pointing-device registration/unregistration.
  - `QEvdevTouchScreenHandlerThread`: runs handler in a daemon thread; optional filtering/prediction on GUI update cadence.
  - Spec args: `rotate=90|180|270`, `invertx`, `inverty`, `force_window`, `filtered`, `prediction=<ms>`.
  - Tool-type support for type-B: separate `QPointingDevice`s for `MT_TOOL_FINGER/PEN/PALM`.
- **Dependencies**
  - Kernel input API (`linux/input.h` or FreeBSD equivalent), optional `mtdev`.
  - Qt internals: `QWindowSystemInterface`, `QPointingDevice(Private)`, `QGuiApplicationPrivate`, `QHighDpi`, `QOutputMapping`, `QTouchFilter`.
- **Integration role**
  - Sits between low-level evdev and Qt input stack.
  - Uses output mapping/screen geometry so normalized HW coordinates become correct virtual-desktop positions.
  - Emits `touchPointsUpdated` for filtered mode; otherwise dispatches immediately.
- **Risks / edge cases**
  - Destructor order appears risky: `delete d; unregisterPointingDevice();` but `unregisterPointingDevice()` dereferences `d->m_devices` (possible UAF/crash path).
  - In `reportPoints()`, debug log uses `device->name()` before null check (`device` can be null if lookup fails).
  - ID assignment fallback (`assignIds`) is heuristic nearest-neighbor; can misassociate fast-crossing contacts.
  - Filtering path sends via `m_handler->touchDevice()` only; multi-tool type-B dispatch is bypassed there.
- **Study notes**
  - Trace event state machine around `EV_SYN/SYN_REPORT` (pressed/updated/stationary/released transitions).
  - Compare behavior for type-A vs type-B and single-touch fallback.
  - Review threading/locking boundaries (`m_mutex` only guards filtered shared state).

### sources/desktop/qtbase/src/platformsupport/input/evdevtouch/qevdevtouchhandler_p.h
- **Purpose**: Private declarations for handler + handler thread, including filtering state and signaling.
- **Important symbols/config**
  - `QEvdevTouchScreenHandler`: owns fd/notifier, optional `mtdev`, and registration helpers.
  - `QEvdevTouchScreenHandlerThread : QDaemonThread`: background reader + GUI-thread-coordinated filtering (`eventFilter`, `scheduleTouchPointUpdate`, `filterAndSendTouchPoints`).
  - `FilteredTouchPoint` uses `QTouchFilter` per axis and stores last Qt touch point.
- **Dependencies**
  - Qt private headers (`qthread_p.h`, `qwindowsysteminterface.h`, `qtouchfilter_p.h`), optional `mtdev`.
- **Integration role**
  - Defines the private contract used by manager and implementation; not public API.
- **Risks**
  - Private API volatility is explicit; downstream patching against this header is fragile.
  - Friends (`QEvdevTouchScreenData`, thread class) imply tight coupling and harder independent testing.
- **Study notes**
  - Follow signal flow: `touchPointsUpdated` -> thread scheduling -> `UpdateRequest` event filter -> filtered dispatch.

### sources/desktop/qtbase/src/platformsupport/input/evdevtouch/qevdevtouchmanager.cpp
- **Purpose**: Device orchestration layer. Parses spec, creates/removes per-device handler threads, and updates Qt’s global touch-device count.
- **Important symbols/config**
  - Env/config precedence: `QT_QPA_EVDEV_TOUCHSCREEN_PARAMETERS` overrides plugin specification.
  - Debug toggle: `QT_QPA_EVDEV_DEBUG` enables `qLcEvdevTouch` debug logging.
  - Uses `QEvdevUtil::parseSpecification()` for explicit device list + shared spec args.
  - Discovery fallback: `QDeviceDiscovery::Device_Touchpad | Device_Touchscreen`.
- **Dependencies**
  - `QDeviceDiscovery`, `QInputDeviceManagerPrivate`, `QGuiApplicationPrivate`, `DeviceHandlerList`.
- **Integration role**
  - Entry point used by platform plugin to keep touch device handlers aligned with hotplug events.
  - Synchronizes visible touch-device count for the rest of Qt input subsystems.
- **Risks**
  - Counts depend on async `touchDeviceRegistered`; transient undercount is expected during startup/hotplug.
  - Touchpads are included in discovery flags; behavior relies on lower layers handling non-touchscreen nodes correctly.
- **Study notes**
  - Check `DeviceHandlerList` semantics (ownership/removal timing) when auditing disconnect races.

### sources/desktop/qtbase/src/platformsupport/input/evdevtouch/qevdevtouchmanager_p.h
- **Purpose**: Private manager declaration for evdev touch device lifecycle.
- **Important symbols/config**
  - `QEvdevTouchManager` with `addDevice`, `removeDevice`, `updateInputDeviceCount`.
  - `m_activeDevices`: `QtInputSupport::DeviceHandlerList<QEvdevTouchScreenHandlerThread>`.
- **Dependencies**
  - Qt InputSupport private container, QObject, forward-declared handler thread/discovery classes.
- **Integration role**
  - Minimal interface consumed by plugin initialization and device discovery callbacks.
- **Risks**
  - Private header: no source/binary stability guarantees.
- **Study notes**
  - Pair with `.cpp` to understand ownership model and when handler threads are started/stopped.

