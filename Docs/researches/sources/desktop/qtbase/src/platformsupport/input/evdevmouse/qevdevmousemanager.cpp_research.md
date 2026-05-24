# Research: sources/desktop/qtbase/src/platformsupport/input/evdevmouse/qevdevmousemanager.cpp

Source group: `group-014505-3771c7cfa41c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/platformsupport/input/evdevmouse/qevdevmousehandler.cpp`
- Purpose: Low-level evdev mouse reader/translator. Opens a Linux/FreeBSD input device, reads `input_event` batches, converts them into Qt mouse/wheel signals.
- Important symbols/config:
  - `QEvdevMouseHandler::create(...)`: parses spec flags and opens device (`QT_OPEN`/`qt_safe_open`), optional kernel grab (`EVIOCGRAB`).
  - Spec flags: `nocompress`, `dejitter=<n>`, `grab=<0|1>`, `abs`.
  - `detectHiResWheelSupport()`: checks `REL_WHEEL_HI_RES` / `REL_HWHEEL_HI_RES` capability to avoid double-processing legacy wheel events.
  - `getHardwareMaximum()`: for absolute devices, queries `ABS_X/ABS_Y` ranges and computes scaler vs primary screen native virtual geometry.
  - `readMouseData()`: core event loop; handles `EV_ABS`, `EV_REL`, button `EV_KEY`, `SYN_REPORT` packetization, and motion compression/jitter filtering.
- Dependencies:
  - Kernel evdev API (`linux/input.h`, ioctl constants), Qt event loop (`QSocketNotifier`), screen scaling (`QHighDpi`), and QPA dispatch path via emitted signals.
- Integration role:
  - Produces normalized mouse/wheel streams for `QEvdevMouseManager`, which then injects into `QWindowSystemInterface`.
- Risks:
  - `QGuiApplication::primaryScreen()` is assumed valid when computing/clamping absolute mapping.
  - Absolute scaler division depends on non-degenerate screen geometry (`right-left`, `bottom-top`).
  - `EVIOCGRAB` return value is ignored (grab failure is silent).
  - Compression can intentionally drop tiny moves under `dejitter` threshold.
- Study notes:
  - `m_abs` means “emit absolute coordinates” after optional hardware capability validation.
  - Touchpad `BTN_TOUCH` intentionally does not become mouse button events; it only resets relative delta baseline.
  - Device disconnect path (`ENODEV`) disables notifier and closes fd to stop log flooding.

### `sources/desktop/qtbase/src/platformsupport/input/evdevmouse/qevdevmousehandler_p.h`
- Purpose: Private class contract/state for evdev mouse handler; not public Qt API.
- Important symbols/config:
  - Signals: `handleMouseEvent(...)`, `handleWheelEvent(QPoint)`.
  - Core methods: `create`, `readMouseData`, `sendMouseEvent`, `getHardwareMaximum` (except VxWorks), `detectHiResWheelSupport`.
  - State includes fd/notifier, current+previous coordinates, compression/jitter control, hi-res wheel capability flags, button state, absolute-scaling fields.
- Dependencies:
  - Qt core/gui event types and logging; `std::unique_ptr` ownership for factory return.
- Integration role:
  - Defines the interface consumed by `QEvdevMouseManager` and encapsulates device-local input state machine.
- Risks:
  - Several members are initialized later by runtime probing (hardware dimensions/scalers), so correctness depends on constructor probe flow.
- Study notes:
  - Header confirms intended ownership model: manager stores handlers in `DeviceHandlerList` and receives events through Qt signals.

### `sources/desktop/qtbase/src/platformsupport/input/evdevmouse/qevdevmousemanager.cpp`
- Purpose: Aggregates multiple evdev mouse handlers, tracks global pointer position, applies offsets/clamping, forwards final events into Qt window system.
- Important symbols/config:
  - Constructor resolves spec from env `QT_QPA_EVDEV_MOUSE_PARAMETERS` or plugin specification.
  - Uses `QEvdevUtil::parseSpecification` for devices/spec args.
  - Manager-only args: `xoffset=<n>`, `yoffset=<n>`.
  - Dynamic discovery path via `QDeviceDiscovery` when no explicit devices are provided.
  - `clampPosition()` constrains pointer to primary screen native virtual geometry.
  - `handleMouseEvent` / `handleWheelEvent` call `QWindowSystemInterface::*` with keyboard modifiers from `QInputDeviceManager`.
- Dependencies:
  - `QEvdevMouseHandler`, `QDeviceDiscovery`, QPA `QWindowSystemInterface`, GUI private device manager APIs, high-DPI utilities.
- Integration role:
  - Bridge between per-device evdev streams and Qt’s platform event injection; maintains shared cursor position across all pointer devices.
- Risks:
  - Uses primary screen geometry only; behavior in complex multi-screen/topology changes depends on `virtualGeometry` semantics.
  - Keyboard modifiers are borrowed from last known key state, not synchronized from mouse device.
- Study notes:
  - Device hotplug/hot-unplug updates pointer device count through `QInputDeviceManagerPrivate::setDeviceCount`.
  - Cursor position can also be externally requested via `cursorPositionChangeRequested` signal and is then clamped.

### `sources/desktop/qtbase/src/platformsupport/input/evdevmouse/qevdevmousemanager_p.h`
- Purpose: Private manager declaration for evdev mouse subsystem.
- Important symbols/config:
  - Public methods for event handling and device add/remove.
  - Internal storage: `QtInputSupport::DeviceHandlerList<QEvdevMouseHandler> m_mice`.
  - Positioning state: `m_x`, `m_y`, plus configurable `m_xoffset`, `m_yoffset`.
- Dependencies:
  - Depends directly on handler private header and Qt input support device-list helper.
- Integration role:
  - Declares the control plane for lifecycle and event fan-in from handlers to Qt event dispatcher.
- Risks:
  - As a private header, ABI/API stability is intentionally not guaranteed across Qt versions.
- Study notes:
  - No Qt signals/slots declared in this class; integration relies on direct method connections to handler signals in the `.cpp`.

