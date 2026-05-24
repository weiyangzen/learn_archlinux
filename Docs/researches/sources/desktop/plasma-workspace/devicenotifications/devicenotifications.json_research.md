# Research: sources/desktop/plasma-workspace/devicenotifications/devicenotifications.json

Source group: `group-012516-d7eb44771e8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/devicenotifications/CMakeLists.txt`
- **Purpose:** Builds and installs the `devicenotifications` KDED plugin.
- **Important config/symbols:**
  - `-DTRANSLATION_DOMAIN="kded_devicenotifications"` sets i18n domain used by `i18n(...)`.
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/kded")` registers as a KDED plugin.
  - `qt6_generate_wayland_protocol_client_sources(...)` generates Qt Wayland client bindings from `kde-output-device-v2.xml`.
- **Dependencies:** Qt Wayland client, KF6 DBus/Core/I18n/Notifications, libudev, Wayland client.
- **Integration role:** Connects build system to runtime pieces in `devicenotifications.cpp/.h` and generated protocol code.
- **Risks:** Build depends on `PLASMA_WAYLAND_PROTOCOLS_DIR` and matching protocol version; drift can break compile/runtime behavior.
- **Study notes:** Verify generated `qwayland-kde-output-device-v2.*` matches the protocol version expected by compositor.

### `sources/desktop/plasma-workspace/devicenotifications/Messages.sh`
- **Purpose:** Extracts translatable strings from `*.cpp` into `kded_devicenotifications.pot`.
- **Important config/symbols:** Uses `$XGETTEXT`; output filename matches translation domain.
- **Dependencies:** Translation tooling environment (`XGETTEXT`, `podir`).
- **Integration role:** Keeps notification titles/text localizable.
- **Risks:** Only scans `*.cpp`; strings moved elsewhere would be missed.
- **Study notes:** Domain alignment with CMake define is correct and important.

### `sources/desktop/plasma-workspace/devicenotifications/devicenotifications.cpp`
- **Purpose:** Implements runtime logic for USB/display connect/disconnect notifications in a KDED module.
- **Important symbols/configuration:**
  - `K_PLUGIN_CLASS_WITH_JSON(KdedDeviceNotifications, "devicenotifications.json")` plugin entrypoint.
  - `decodePropertyValue(...)` decodes udev escaped fields (`\\`, `\xNN`).
  - `UdevDevice` wrapper for `udev_device*`; property/model/vendor/display-name derivation.
  - `Udev` monitor listens on netlink with subsystem filter `"usb"`.
  - Wayland output tracking via `OutputDeviceRegistry`/`OutputDevice` (`kde-output-device-v2` protocol).
  - Debounce timers: `500ms` for burst suppression; `2000ms` delayed output-removal notification workaround.
- **Dependencies:** libudev event stream, Qt event loop/signals, Wayland registry callbacks, KNotification delivery, i18n.
- **Integration role:** Central orchestrator joining hardware events + Wayland output events into user-facing notifications.
- **Risks:**
  - `UdevDevice` defines destructor and copy-assignment but no explicit copy constructor/move ops; implicit copy semantics may be fragile around raw pointer ref/unref ownership.
  - Timing heuristics (`500ms`, `2000ms`) can suppress or delay edge-case notifications.
  - Wayland output notifications are disabled outside Wayland (`QWaylandApplication` unavailable), by design.
  - `OutputDeviceRegistry` self-deletes on protocol `finished`; lifetime is callback-driven and needs care.
- **Study notes:** Event flow to trace: udev fd notifier -> `onDeviceAdded/Removed`; Wayland output add/remove -> delayed removal suppression path; notification replacement/closing logic prevents stacking.

### `sources/desktop/plasma-workspace/devicenotifications/devicenotifications.h`
- **Purpose:** Declares all classes implementing device/output monitoring and notification delivery.
- **Important symbols/configuration:**
  - `UdevDevice`, `Udev` encapsulate libudev device and monitor behavior.
  - `OutputDeviceMode`, `OutputDevice`, `OutputDeviceRegistry` wrap generated Wayland protocol interfaces.
  - `KdedDeviceNotifications` is `KDEDModule` with D-Bus interface `org.kde.plasma.devicenotifications`.
  - `Q_SCRIPTABLE void dismissUsbDeviceAdded();` exposes notification-dismiss action over D-Bus.
  - State containers: removable device paths, cached display names, recently removed outputs, QPointer notification handles, debounce timers.
- **Dependencies:** Qt Core/Wayland, KDED/KNotification, generated protocol header, libudev.
- **Integration role:** Defines module boundaries and signal/slot contracts used by implementation.
- **Risks:** Ownership model mixes raw pointers, Qt parent ownership, and protocol-managed lifetimes; correctness depends on callback ordering and RAII consistency.
- **Study notes:** Pay close attention to lifetime-sensitive members (`m_outputRegistry`, `QPointer<KNotification>`, udev handles) when modifying behavior.

### `sources/desktop/plasma-workspace/devicenotifications/devicenotifications.json`
- **Purpose:** Plugin metadata and localization bundle for KDED discovery.
- **Important config/symbols:**
  - `KPlugin.Name` / `KPlugin.Description` with many locale translations.
  - `"X-KDE-Kded-autoload": true` enables automatic startup.
- **Dependencies:** Loaded by plugin factory macro in `.cpp`.
- **Integration role:** Binds human-facing metadata to the compiled module and controls autoload behavior.
- **Risks:** Description emphasizes audible feedback, while implementation sends KNotifications (sound depends on notification system/event config); wording can diverge from observed UX.
- **Study notes:** Keep JSON keys stable because plugin loading and desktop metadata tools depend on schema/field names.

