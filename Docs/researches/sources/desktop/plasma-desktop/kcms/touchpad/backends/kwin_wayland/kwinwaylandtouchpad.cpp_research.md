# Research: sources/desktop/plasma-desktop/kcms/touchpad/backends/kwin_wayland/kwinwaylandtouchpad.cpp

Source group: `group-011921-5847c05a9b04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [kwinwaylandbackend.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/touchpad/backends/kwin_wayland/kwinwaylandbackend.cpp)

- **Purpose**: Implements the Wayland/KWin touchpad backend lifecycle: discover devices from `KWinDevices::DevicesModel`, wrap each as `KWinWaylandTouchpad`, and fan out `load/save/defaults/isSaveNeeded` across all devices.
- **Important symbols/config**
  - `m_devicesModel`: filtered to pointer devices with `touchpad=true`.
  - `setMode(TouchpadInputBackendMode::WaylandLibinput)`: marks backend type for higher layers.
  - Qt model signals:
    - `rowsInserted` -> `onDeviceRowsInserted`
    - `rowsAboutToBeRemoved` -> `onDeviceRowsAboutToBeRemoved`
  - `m_errorString`: set when initial touchpad creation/load fails.
- **Dependencies**
  - `TouchpadBackend` base interface/contract.
  - `KWinDevices::DevicesModel` for device discovery.
  - `KWinWaylandTouchpad` concrete device object.
  - Qt model/containers and KDE logging/i18n.
- **Integration role**
  - Bridge between KCM touchpad UI/backend abstraction and KWin DBus-backed per-device objects.
  - Emits `deviceAdded/deviceRemoved/inputDevicesChanged` so UI/model layers can react hot-plug/hot-unplug.
- **Risks / observations**
  - In both row handlers, loop variable `i` is ignored; code always indexes `first`. Multi-row insert/remove can process wrong device repeatedly.
  - `onDeviceRowsAboutToBeRemoved` removes pointer from list but does not delete it; potential leak unless ownership is external (not evident here).
  - If one device load fails in initial discovery, function returns early and may skip remaining devices.
- **Study notes**
  - Confirm expected ownership semantics for `LibinputCommon*` in `m_devices`.
  - Check whether `rowsInserted/rowsAboutToBeRemoved` can batch ranges in this model; if yes, index bug is actionable.

---

### FILE: [kwinwaylandbackend.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/touchpad/backends/kwin_wayland/kwinwaylandbackend.h)

- **Purpose**: Declares backend class implementing `TouchpadBackend` for KWin Wayland.
- **Important symbols/config**
  - Overrides: `save`, `load`, `defaults`, `isSaveNeeded`, `errorString`, `deviceCount`, `inputDevices`.
  - Private slots/helpers: `findTouchpads`, row insert/remove handlers.
  - State: `KWinDevices::DevicesModel *m_devicesModel`, `QList<LibinputCommon *> m_devices`, `QString m_errorString`.
- **Dependencies**
  - `touchpadbackend.h` (base API).
  - Forward-declared `KWinDevices::DevicesModel`.
- **Integration role**
  - Exposes uniform backend API used by higher-level KCM code while hiding DBus/model-specific details.
- **Risks / observations**
  - Raw pointer list requires strict manual lifetime control; class design makes leaks/double-delete risks possible if signal paths are not symmetric.
- **Study notes**
  - Compare with other backends (e.g., X11/libinput direct) for consistency of ownership and error propagation.

---

### FILE: [kwinwaylandtouchpad.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/touchpad/backends/kwin_wayland/kwinwaylandtouchpad.cpp)

- **Purpose**: Implements per-touchpad DBus read/write against KWin (`org.kde.KWin.InputDevice`) and local change tracking through `Prop<T>`.
- **Important symbols/config**
  - `load()`: DBus `GetAll` on `/org/kde/KWin/InputDevice/<dbusName>`, then populates many properties via `valueLoader`.
  - `save()`: DBus `Set` per changed property via `valueWriter`.
  - `defaults()`: resets mutable properties to “enabled/default” values loaded from `...EnabledByDefault` / default fields; sets `scrollFactor=1.0`.
  - `isSaveNeeded()`: OR of `.changed()` flags across writable props.
  - `valueLoader`/`valueWriter`: generic template helpers for typed property transfer.
- **Dependencies**
  - `QDBusConnection`, `QDBusMessage`, `QDBusReply`, `QDBusVariant`.
  - `LibinputCommon`/`Prop<T>` infrastructure (not shown here) for property storage, signals, and typed conversion (`valueLoaderPart<T>`).
  - KDE logging category `KCM_TOUCHPAD`.
- **Integration role**
  - Core adaptation layer from UI/backend property model to KWin DBus property API.
  - Ensures only changed values are written, reducing DBus traffic and avoiding unnecessary churn.
- **Risks / observations**
  - `load()` returns aggregate success; missing any property logs critical and marks load failure even if device otherwise usable.
  - DBus writes are per-property synchronous calls; partial success is possible (no transaction semantics).
  - Duplicate load of `m_leftHandedEnabledByDefault` appears twice in `load()`; likely harmless but suspicious.
- **Study notes**
  - Validate `valueLoaderPart<T>` conversions for all property types (bool, int, qreal, etc.) in `LibinputCommon`.
  - Consider whether strict “all properties must exist” is intentional for forward/backward compatibility with KWin versions.

---

### FILE: [kwinwaylandtouchpad.h](/home/sansha/Github/learn_archlinux/sources/desktop/plasma-desktop/kcms/touchpad/backends/kwin_wayland/kwinwaylandtouchpad.h)

- **Purpose**: Declares KWin Wayland touchpad device class extending `LibinputCommon`, with DBus-backed load/save/defaults behavior and capability getters/setters.
- **Important symbols/config**
  - `Q_PROPERTY(scrollFactor ...)` exposes scroll factor to Qt property system/signals.
  - Capability/query overrides: disable events, handedness, acceleration profiles, scroll modes, click methods.
  - Behavior overrides: `load/defaults/save/isSaveNeeded`.
  - Template helpers: `valueLoader` and `valueWriter`.
  - Local member props shown here are only a subset (`name/sysName`, selected capabilities, `scrollFactor`, `m_dbusName`), implying many additional props come from `LibinputCommon`.
- **Dependencies**
  - `<backends/libinputcommon.h>` is the critical dependency for `Prop<T>`, most touchpad properties, and base virtual API.
- **Integration role**
  - Presents device-level API expected by backend/UI layers while encapsulating DBus identifier and property plumbing.
- **Risks / observations**
  - `supportsHorizontalScrolling()` hardcoded `false`; correctness depends on KWin API expectations and may hide hardware capability.
  - Header/cpp split relies heavily on inherited members; maintainers must track base-class property names exactly to keep DBus mapping working.
- **Study notes**
  - Review `LibinputCommon` to map which props are inherited vs local here; this is necessary to understand full device state and signal behavior.

