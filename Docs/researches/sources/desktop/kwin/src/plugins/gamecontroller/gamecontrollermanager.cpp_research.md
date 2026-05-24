# Research: sources/desktop/kwin/src/plugins/gamecontroller/gamecontrollermanager.cpp

Source group: `group-011327-30f95bc882f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/gamecontroller/CMakeLists.txt`

- **Purpose**: Builds and registers the `gamecontroller` KWin plugin, sets logging category generation, and wires compilation units + link deps.
- **Important symbols/config**:
  - `kcoreaddons_add_plugin(gamecontroller INSTALL_NAMESPACE "kwin/plugins")`
  - Logging category via `ecm_qt_declare_logging_category(... IDENTIFIER KWIN_GAMECONTROLLER ...)`
  - Source set: `main.cpp`, `gamecontrollermanager.cpp`, `gamecontroller.cpp`, `emulatedinputdevice.cpp`
- **Dependencies**:
  - Internal: `kwin`
  - KDE: `KF6::I18n`
  - System/input: `UDev::UDev`, `PkgConfig::libevdev`, `XKB::XKB`
- **Integration role**: Declares plugin as part of KWin plugin namespace and ensures runtime input stack deps are linked.
- **Risks**:
  - Missing/ABI-mismatched `libevdev`, `udev`, or `xkb` will break build/load.
  - Logging header generation is required by source includes; build graph must keep this target correct.
- **Study notes**:
  - This file defines the hard boundary of external runtime/input stack coupling.
  - `metadata.json` is consumed by plugin metadata in `main.cpp`, not listed here but part of runtime behavior.

---

## `sources/desktop/kwin/src/plugins/gamecontroller/emulatedinputdevice.cpp`

- **Purpose**: Converts raw game controller `libevdev` events into KWin virtual keyboard/pointer events.
- **Important symbols/config**:
  - `RebindScope`: scoped guard with static counter (`s_scopes`) for “rebinding in progress” state.
  - `s_deadzone = 0.25`: analog deadzone threshold.
  - Timer (`5ms`, `Qt::PreciseTimer`) driving continuous stick-to-pointer motion.
  - Speed curve constants consumed from header: base/max speed + exponent.
  - Mapping functions: `evkeyMapping`, `evabsMapping`, `updateAnalogStick`, `handleAnalogStickInput`, `sendKeySequence`.
- **Dependencies**:
  - KWin internals: `InputDevice` API/signals, `input()`, keyboard/xkb mapping, `inputMethod()`.
  - Qt: `QTimer`, `QKeySequence`, `QPointF`.
  - Linux input stack: `libevdev` codes/events (`EV_KEY`, `EV_ABS`, `ABS_*`, `BTN_*`, `KEY_*`).
- **Integration role**:
  - Injected by `GameController`; added to KWin input subsystem as a virtual device.
  - Emits pointer/key signals (`pointerMotion`, `pointerButtonChanged`, `keyChanged`, `pointerFrame`) to drive desktop navigation from controller.
- **Risks**:
  - `RebindScope::isRebinding()` exists but is unused in this file; potential incomplete recursion/reentrancy design.
  - `toggleVirtualKeyboard()` has TODO indicating unreliable on-screen keyboard visibility.
  - D-pad release sends both opposite directions as `Released`; behavior depends on upstream key-state handling.
  - `steady_clock` timestamp for analog motion may differ from device event clock domain.
  - `setEnabled()` is empty while `isEnabled()` always `true`; cannot actually disable device behavior.
- **Study notes**:
  - Trigger buttons become mouse clicks using pressure threshold (`>=90%` of max ABS range).
  - Left/right stick arbitration uses larger Manhattan length, then exponential speed scaling for precision + acceleration.
  - Modifier handling in `sendKeySequence` is explicit (`Ctrl/Alt/Shift/Meta`) and keycode lookup is via KWin XKB mapping.

---

## `sources/desktop/kwin/src/plugins/gamecontroller/emulatedinputdevice.h`

- **Purpose**: Declares virtual input device abstraction used to emulate keyboard/mouse from controller events.
- **Important symbols/config**:
  - Inherits `InputDevice`.
  - Public entrypoint: `emulateInputDevice(input_event &ev)`.
  - Motion tuning constants:
    - `MOUSE_BASE_SPEED = 3.0`
    - `MOUSE_MAX_SPEED = 20.0`
    - `SPEED_CURVE_EXPONENT = 2.5`
  - Stores ABS min/max calibration for both sticks at construction.
- **Dependencies**:
  - `keyboard_input.h` (`InputDevice`, key/pointer state types)
  - `libevdev` for input event types and device capability/ranges
  - Qt timer/math types
- **Integration role**: KWin consumes this class as a synthetic input source attached/removed by `GameController`.
- **Risks**:
  - `libevdev *const m_device` is non-owning; lifetime must remain valid externally.
  - API promises enable/disable, but implementation is currently a stub (in `.cpp`).
- **Study notes**:
  - Class is dual-role device (`isKeyboard()` and `isPointer()` return true), enabling full desktop control path.

---

## `sources/desktop/kwin/src/plugins/gamecontroller/gamecontroller.cpp`

- **Purpose**: Wraps one physical controller device FD + `libevdev` instance, reads events, and routes them into emulation.
- **Important symbols/config**:
  - `LibevdevDeleter` for RAII free.
  - `QSocketNotifier` on controller FD for async event processing.
  - `libevdev_set_clock_id(..., CLOCK_MONOTONIC)`.
  - Usage gating: `m_usageCount` disables emulation while other apps hold device open.
  - Test bypass: `isTestEnvironment` allows emulation regardless of usage count.
- **Dependencies**:
  - KWin `input()` global input manager (`addInputDevice`, `removeInputDevice`, `simulateUserActivity`).
  - `libevdev` event read loop + sync recovery (`LIBEVDEV_READ_STATUS_SYNC`).
  - Qt notifier/logging.
- **Integration role**:
  - Per-device runtime worker owned by `GameControllerManager`.
  - Bridges kernel input events to `EmulatedInputDevice`.
- **Risks**:
  - `enableInputEmulation()` recreates device object when usage returns to zero; lifecycle correctness depends on no stale references.
  - Event loop silently returns on `-ENODEV` (expected), which can hide device churn unless manager path removes it.
  - Behavior under simultaneous consumers relies on inotify open/close heuristics, not explicit grab state.
- **Study notes**:
  - Sync-drop handling is present, which is important for evdev robustness.
  - Debug logging is verbose but gated by category debug state.

---

## `sources/desktop/kwin/src/plugins/gamecontroller/gamecontroller.h`

- **Purpose**: Declares per-controller object that owns FD/notifier/evdev and emulation lifecycle.
- **Important symbols/config**:
  - Constructor takes `(path, FileDescriptor&&, libevdev*)`.
  - Methods for usage count transitions: `increaseUsageCount`, `decreaseUsageCount`.
  - `isTestEnvironment` from env var `KWIN_GAMECONTROLLER_TEST`.
- **Dependencies**:
  - `utils/filedescriptor.h` RAII FD wrapper.
  - `emulatedinputdevice.h`.
  - `libevdev`, Qt object/notifier.
- **Integration role**: Central device abstraction used by manager maps/watch tables.
- **Risks**:
  - `usageCount()` is non-const; minor API inconsistency.
  - Correctness relies on manager calling usage transitions consistently from inotify events.
- **Study notes**:
  - Ownership model is clear: unique ownership of evdev and emulated device, with raw pointer exposure for interop.

---

## `sources/desktop/kwin/src/plugins/gamecontroller/gamecontrollermanager.cpp`

- **Purpose**: Discovers/removes controller devices, tracks external usage via inotify, and creates/destroys `GameController` instances.
- **Important symbols/config**:
  - Udev monitor filtered to subsystem `"input"`.
  - Initial scan directory from `KWIN_TEST_INPUT_DIR` or `/dev/input`, matching `event*`.
  - Device admission checks:
    - `isHandledByLibinput()` via udev `ID_INPUT_JOYSTICK`
    - `isGameControllerDevice()` via evdev capability probes
  - Inotify watch mask: `IN_OPEN | IN_CLOSE_WRITE | IN_CLOSE_NOWRITE`.
- **Dependencies**:
  - KWin `Udev`, `UdevMonitor`, `UdevDevice` wrappers + raw `libudev` calls.
  - Linux syscalls: `open`, `inotify_init1`, `inotify_add_watch`, `read`.
  - `libevdev` capabilities + device creation.
  - Qt containers/notifiers.
- **Integration role**:
  - Plugin runtime root that maintains all controller objects and arbitration with other consumers.
  - Reacts to hotplug and open/close activity to toggle emulation availability.
- **Risks**:
  - Logs describe udev add/remove as “unexpected”; may indicate incomplete assumptions about normal hotplug flow.
  - `isHandledByLibinput()` defaults to “handled by libinput” on udev lookup failure, which can suppress controller support.
  - Header declares `removeDeviceWatch`/`checkIfDeviceGrabbed`; not implemented in shown `.cpp` (possible stale API/dead declarations).
  - Inotify open/close counts are heuristic; racey or multi-process edge cases can desync `m_usageCount`.
- **Study notes**:
  - Controller detection intentionally combines udev property and evdev capability checks.
  - Design avoids `openRestricted()` for joysticks due to distro permission model.

---

## `sources/desktop/kwin/src/plugins/gamecontroller/gamecontrollermanager.h`

- **Purpose**: Declares plugin manager coordinating udev monitoring, inotify usage tracking, and controller collection.
- **Important symbols/config**:
  - Inherits `Plugin`.
  - Public slots-like methods: `handleUdevEvent`, `handleFdAccess`.
  - Core state maps:
    - `QMap<QString, int> m_deviceWatches` (path -> watch fd id)
    - `QHash<int, GameController *> m_watchesToGameControllers` (watch id -> controller)
- **Dependencies**:
  - KWin plugin system and udev/filedescriptor utilities.
  - `libevdev`.
  - Qt notifier/containers.
- **Integration role**: Entry point object instantiated by plugin factory; owns all runtime controller state.
- **Risks**:
  - Declared but unused methods (`removeDeviceWatch`, `checkIfDeviceGrabbed`) suggest interface drift.
  - Raw pointer values in watch hash rely on strict erase ordering to avoid dangling pointers.
- **Study notes**:
  - Member layout indicates two independent event channels: udev hotplug and inotify access tracking.

---

## `sources/desktop/kwin/src/plugins/gamecontroller/main.cpp`

- **Purpose**: Registers plugin factory and constructs `GameControllerManager` plugin instance.
- **Important symbols/config**:
  - `Q_PLUGIN_METADATA(... FILE "metadata.json")`
  - Factory method returns `std::make_unique<GameControllerManager>()`.
- **Dependencies**:
  - KWin `PluginFactory` interface.
  - Qt plugin metadata/object macros.
- **Integration role**: Runtime loader hook for KWin plugin infrastructure.
- **Risks**:
  - Plugin load depends on metadata presence/validity and ABI match with KWin plugin factory interface.
- **Study notes**:
  - Very thin bootstrap; all behavior lives in manager/controller classes.

---

## `sources/desktop/kwin/src/plugins/gamecontroller/metadata.json`

- **Purpose**: Plugin metadata configuration.
- **Important symbols/config**:
  - `"EnabledByDefault": true`
- **Dependencies**:
  - Consumed by Qt/KPlugin metadata loader via `main.cpp`.
- **Integration role**: Controls default activation behavior in KWin plugin system.
- **Risks**:
  - Default-on means immature behaviors (noted TODOs and heuristic usage tracking) affect users unless explicitly disabled.
- **Study notes**:
  - No additional capability flags or user-facing metadata shown in this snippet.

