# Research: sources/desktop/qtbase/src/platformsupport/input/vxmouse/qvxmousehandler_p.h

Source group: `group-014513-8c3b5db9c332`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/platformsupport/input/vxmouse/qvxmousehandler.cpp`

- **Purpose**: Implements low-level VxWorks evdev mouse ingestion (`/dev/input`-style node), translates raw `EV_DEV_EVENT` stream into Qt mouse events, and emits relative deltas + button state changes.
- **Important symbols/config**:
  - `QVxMouseHandler::create(device, specification)`: parses `specification` args (`nocompress`, `dejitter=`, `grab=`), opens device with `qt_safe_open(..., O_RDONLY|O_NONBLOCK)`.
  - `readMouseData()`: reads batches, decodes `EV_DEV_REL`, `EV_DEV_KEY`, `EV_DEV_SYN`.
  - `sendMouseEvent()`: emits `handleMouseEvent(dx, dy, buttons, button, type)`, with first-event invalidation (`m_prevInvalid`).
  - Compression/jitter: `m_compression`, `m_jitterLimitSquared`, `pendingMouseEvent`.
- **Dependencies**:
  - Qt core/gui: `QObject`, `QSocketNotifier`, `QEvent`, logging, `QWindowSystemInterface` (indirect via manager signal consumer).
  - Platform/private: `qcore_unix_p.h` (`qt_safe_open/close`, `QT_READ`), `evdevLib.h`, `errno`.
- **Integration role**: One handler per device node; integrates into event loop via `QSocketNotifier`, then forwards normalized mouse data to `QVxMouseManager`.
- **Risks/observations**:
  - `grab` and `abs` are parsed/declared but unused in this implementation.
  - Button mapping uses hardcoded numeric codes `0x110..0x11f`; correctness depends on evdev compatibility assumptions.
  - With compression enabled, movement is delayed until `EV_SYN` and filtered by jitter threshold (`>` only), which can suppress tiny motions.
  - On `ENODEV`, handler disables notifier and closes fd to avoid log flooding (good failure containment).
- **Study notes**:
  - Event emission is relative (`dx/dy`), not absolute.
  - `EV_DEV_SYN` acts as frame boundary for dispatch decisions.

## `sources/desktop/qtbase/src/platformsupport/input/vxmouse/qvxmousehandler_p.h`

- **Purpose**: Private declaration of `QVxMouseHandler` (non-public Qt API), including lifecycle, event read entrypoint, and emitted mouse signal contract.
- **Important symbols/config**:
  - Factory: `static std::unique_ptr<QVxMouseHandler> create(...)`.
  - Signal: `handleMouseEvent(int x, int y, Qt::MouseButtons, Qt::MouseButton, QEvent::Type)`.
  - State fields: fd/notifier, current vs previous coords, compression/jitter state, button/event tracking.
- **Dependencies**:
  - Qt object/event primitives and private `qglobal_p.h`.
  - Forward declaration `QSocketNotifier`; logging category declaration `Q_DECLARE_LOGGING_CATEGORY(qLcVxMouse)`.
- **Integration role**: Defines the contract consumed by `QVxMouseManager`; stores per-device parsing and smoothing state.
- **Risks/observations**:
  - Internal header warning applies: API/ABI can change between Qt versions.
  - Raw int coordinates and mutable state imply sensitivity to ordering/thread assumptions (expected main-thread notifier usage).
- **Study notes**:
  - Class is intentionally minimal: no public setters/getters, signal-driven outward interface only.

## `sources/desktop/qtbase/src/platformsupport/input/vxmouse/qvxmousemanager.cpp`

- **Purpose**: Aggregates multiple `QVxMouseHandler` instances, manages discovery/add/remove, maintains global cursor position, clamps to screen bounds, and injects events into Qt window system.
- **Important symbols/config**:
  - Constructor:
    - Reads env override `QT_QPA_VXEVDEV_MOUSE_PARAMETERS`.
    - Parses spec via `QEvdevUtil::parseSpecification`.
    - Supports `xoffset=` / `yoffset=`.
    - Adds explicit devices or auto-discovers mouse/touchpad devices through `QDeviceDiscovery`.
  - `handleMouseEvent(...)`: accumulates relative motion, clamps, calls `QWindowSystemInterface::handleMouseEvent(...)` with current keyboard modifiers from `QInputDeviceManager`.
  - `updateDeviceCount()`: updates pointer-device count through `QInputDeviceManagerPrivate`.
- **Dependencies**:
  - Qt input stack/private APIs: `QEvdevUtil`, `QDeviceDiscovery`, `QGuiApplicationPrivate`, `QInputDeviceManager(_p_p)`, `QHighDpi`.
  - `QtInputSupport::DeviceHandlerList<QVxMouseHandler>` for per-device ownership.
- **Integration role**: Bridge between per-device evdev handlers and Qt’s platform event injection; also keeps pointer device count synchronized with input subsystem.
- **Risks/observations**:
  - Uses primary screen virtual geometry for clamping; behavior in complex multi-screen/hotplug scenarios depends on that geometry source.
  - No explicit null-check before using `QGuiApplication::primaryScreen()` in `clampPosition()`.
  - Modifier state is borrowed from last keyboard event, not device-local tracking (documented in comment).
- **Study notes**:
  - Cursor position can be externally set via `cursorPositionChangeRequested`; manager re-clamps after updates.
  - Discovery path includes both mouse and touchpad flags.

## `sources/desktop/qtbase/src/platformsupport/input/vxmouse/qvxmousemanager_p.h`

- **Purpose**: Private declaration of the Vx mouse manager object, exposing device add/remove and mouse-event handling entrypoints.
- **Important symbols/config**:
  - Core methods: `handleMouseEvent`, `addMouse`, `removeMouse`.
  - Internal helpers: `clampPosition`, `updateDeviceCount`.
  - Key members: `m_spec`, `m_mice`, cursor coords, offsets.
- **Dependencies**:
  - Includes handler private header and `QtInputSupport/private/devicehandlerlist_p.h`.
  - QObject-based manager container for signal connections.
- **Integration role**: Top-level owner for all Vx mouse handlers in this platform support module.
- **Risks/observations**:
  - Internal/private header stability warning applies.
  - Lacks `Q_OBJECT`; fine for current use (no declared signals/slots), but limits future meta-object extensions unless added.
- **Study notes**:
  - `DeviceHandlerList` indicates keyed ownership semantics for hotplug add/remove bookkeeping.

