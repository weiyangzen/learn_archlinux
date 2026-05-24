# Research: sources/desktop/qtbase/src/platformsupport/input/libinput/qlibinputkeyboard.cpp

Source group: `group-014509-589fc318dc7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/platformsupport/input/libinput/qlibinputhandler.cpp`
- **Purpose**: Central libinput event pump for Qt’s platform input stack; initializes udev/libinput, wires fd readiness to dispatch, and routes events to pointer/keyboard/touch handlers.
- **Important symbols/config**:
  - `liOpen`/`liClose` + `liInterface`: libinput backend fd hooks using `qt_safe_open/close`.
  - `liLogHandler`: forwards libinput logs to `qt.qpa.input`.
  - `QLibInputHandler::onReadyRead()`: `libinput_dispatch()` + event drain loop.
  - `processEvent()`: switch over `libinput_event_type`.
  - `QT_CONFIG(libinput_hires_wheel_support)` branch for wheel event enum/API.
- **Dependencies**: `libudev`, `libinput`, Qt event loop (`QSocketNotifier`), `QGuiApplicationPrivate`/`QInputDeviceManagerPrivate`, and sibling handlers (`QLibInputPointer`, `QLibInputKeyboard`, `QLibInputTouch`).
- **Integration role**: Bridge between kernel/libinput stream and Qt window-system event injection; also tracks input device counts and touch device registration lifecycle.
- **Risks/edge cases**:
  - Hardcoded `"seat0"` can be wrong in nonstandard seat setups.
  - `key/spec` args ignored (plugin configurability not used here).
  - Device counts decrement blindly on remove; assumes add/remove balance.
  - Fatal exits on init failures (`qFatal`) make startup brittle.
- **Study notes**: This is the top-level control flow file; read this first, then each modality handler.

## `sources/desktop/qtbase/src/platformsupport/input/libinput/qlibinputhandler_p.h`
- **Purpose**: Private declaration of the libinput handler object and owned subcomponents.
- **Important symbols/config**:
  - `Q_DECLARE_LOGGING_CATEGORY(qLcLibInput)`.
  - Members: `m_udev`, `m_li`, `m_liFd`, notifier, pointer/keyboard/touch handlers, `m_devCount`.
- **Dependencies**: QtCore QObject utilities, forward-declared libinput/udev types.
- **Integration role**: Defines ownership/lifetime boundaries for the input backend.
- **Risks/edge cases**: No explicit QObject `Q_OBJECT` macro in class; fine if no signals/slots metadata needed, but worth noting for refactors.
- **Study notes**: Minimal API surface (`onReadyRead`) confirms this is an internal pump, not a public abstraction.

## `sources/desktop/qtbase/src/platformsupport/input/libinput/qlibinputkeyboard.cpp`
- **Purpose**: Convert libinput keyboard events to Qt key events, maintain modifier state, and synthesize key repeat.
- **Important symbols/config**:
  - Gated by `QT_CONFIG(xkbcommon)`.
  - `REPEAT_DELAY=500`, `REPEAT_RATE=100` ms.
  - `processKey()`: libinput key -> xkb sym/text/modifiers -> `QWindowSystemInterface::handleExtendedKeyEvent`.
  - `xkb_state_update_key()` then push modifiers via `QInputDeviceManager`.
  - `handleRepeat()` emits repeated key press events.
- **Dependencies**: `libinput`, `xkbcommon`, Qt private keyboard mapping helpers (`QXkbCommon`), `QWindowSystemInterface`.
- **Integration role**: Keyboard translation layer between raw keycodes and Qt semantic key events/modifier bookkeeping.
- **Risks/edge cases**:
  - If xkb init fails, keyboard mapping path becomes no-op.
  - Fixed repeat timing ignores per-device/user repeat settings.
  - Modifier-before-update behavior is intentional but subtle (comment references QTBUG-73826).
- **Study notes**: Pay attention to ordering of `modifiers` capture vs `xkb_state_update_key`; this affects shortcut behavior correctness.

## `sources/desktop/qtbase/src/platformsupport/input/libinput/qlibinputkeyboard_p.h`
- **Purpose**: Private keyboard handler declaration with xkb state and repeat buffer.
- **Important symbols/config**:
  - `processKey(libinput_event_keyboard*)`.
  - Under xkbcommon: `m_ctx`, `m_keymap`, `m_state`, `m_repeatTimer`, `m_repeatData`.
  - Declares `keysymToQtKey(...)` overloads.
- **Dependencies**: QtCore timer/object types, optional `xkbcommon`.
- **Integration role**: Defines stateful keyboard conversion and repeat machinery used by `QLibInputHandler`.
- **Risks/edge cases**:
  - `keysymToQtKey` declarations appear unused in shown cpp (possible leftover/private API drift).
- **Study notes**: Cross-check header declarations against implementation for dead/private legacy methods.

## `sources/desktop/qtbase/src/platformsupport/input/libinput/qlibinputpointer.cpp`
- **Purpose**: Translate libinput pointer button/motion/scroll events into Qt mouse/wheel events and maintain cursor position/button state.
- **Important symbols/config**:
  - Button code mapping (`0x110`..`0x11f`) to `Qt::MouseButton`.
  - `processMotion()` uses relative deltas; `processAbsMotion()` uses transformed absolute coords.
  - Uses primary screen virtual geometry converted with `QHighDpi::toNativePixels`.
  - Scroll path branches on `QT_CONFIG(libinput_axis_api)` and `QT_CONFIG(libinput_hires_wheel_support)`; factor `-8` vs `-1`.
- **Dependencies**: `libinput`, Qt GUI screen/app/private input manager, window system interface, HiDPI helpers.
- **Integration role**: Mouse backend feeding global pointer events to Qt’s platform event system.
- **Risks/edge cases**:
  - Uses primary screen virtual geometry as bounds; unusual multi-screen/topology cases may behave unexpectedly.
  - Hardcoded Linux button codes and wheel scaling factors may not fit all devices equally.
- **Study notes**: Event sign/scaling in wheel conversion is a key compatibility area when debugging scroll behavior.

## `sources/desktop/qtbase/src/platformsupport/input/libinput/qlibinputpointer_p.h`
- **Purpose**: Private declaration for pointer handler state and processing entry points.
- **Important symbols/config**:
  - State: `m_pos`, `m_buttons`.
  - APIs: `processButton/Motion/AbsMotion/Axis`, `setPos`.
- **Dependencies**: Qt point/global private headers; forward decl of libinput pointer event.
- **Integration role**: Encapsulates per-backend pointer state used by central dispatcher.
- **Risks/edge cases**: No explicit thread guards; assumes single-threaded event-loop usage.
- **Study notes**: Small, stateful utility class; behavior mainly in cpp.

## `sources/desktop/qtbase/src/platformsupport/input/libinput/qlibinputtouch.cpp`
- **Purpose**: Manage touch device registration/mapping/calibration and translate libinput touch streams into Qt touch events.
- **Important symbols/config**:
  - `DeviceState` per `libinput_device*` with `m_points`, `m_touchDevice`, optional mapped `m_screenName`.
  - `registerDevice()`: reads udev metadata, optional `QOutputMapping`, creates/registers `QPointingDevice`.
  - `setMatrix()`: optional calibration from env `QT_QPA_LIBINPUT_TOUCH_MATRIX` (expects 6 floats).
  - `processTouchDown/Motion/Up/Cancel/Frame` implements slot-based state machine and frame emission.
- **Dependencies**: `libinput`, `udev`, Qt touch device/private APIs, `QOutputMapping`, HiDPI/screen APIs.
- **Integration role**: Touch subsystem bridge with device discovery, coordinate mapping, and lifecycle state batching.
- **Risks/edge cases**:
  - `unregisterDevice()` cannot remove `QPointingDevice` (explicit limitation); stale device objects possible.
  - Relies on frame semantics; has workaround for “last up without frame”.
  - Env-matrix parsing is fragile to formatting errors.
  - `m_screen` cache + dynamic screen changes could desync mappings.
- **Study notes**: Most complex modality logic; focus on slot/state transitions and frame boundary behavior.

## `sources/desktop/qtbase/src/platformsupport/input/libinput/qlibinputtouch_p.h`
- **Purpose**: Private touch handler declaration with per-device state map.
- **Important symbols/config**:
  - `DeviceState::point(slot)` lookup helper.
  - `m_devState: QHash<libinput_device*, DeviceState>`.
  - `m_screen: QPointer<QScreen>` cached mapped screen.
- **Dependencies**: Qt containers/pointers, `QWindowSystemInterface`, forward-declared libinput types.
- **Integration role**: State container for multi-device/multi-touch tracking used by touch cpp.
- **Risks/edge cases**:
  - Device keying by raw `libinput_device*` assumes stable pointer identity during lifecycle.
  - Cached `m_screen` shared at handler level, not per device, may be subtle if multiple mapped screens are active.
- **Study notes**: Header clarifies ownership and lookup model for touch points/devices; useful when tracing per-device bugs.

