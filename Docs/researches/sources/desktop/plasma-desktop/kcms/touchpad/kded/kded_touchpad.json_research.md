# Research: sources/desktop/plasma-desktop/kcms/touchpad/kded/kded_touchpad.json

Source group: `group-011924-98d35d425808`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/touchpad/kded/CMakeLists.txt`
- **Purpose:** Builds and installs the KDED touchpad module plugin `kded_touchpad`.
- **Important symbols/configuration:** `kcoreaddons_add_plugin(... INSTALL_NAMESPACE kf6/kded)` registers it as a KDED plugin; source is `kded.cpp`.
- **Dependencies:** Links `Qt::DBus`, `KF6::CoreAddons`, `KF6::DBusAddons`, and internal `touchpad_common`.
- **Integration role:** This is the build-time wiring that makes the runtime D-Bus KDED module available to Plasma.
- **Risks:** Missing/incorrect `touchpad_common` or DBus/KF6 linkage breaks module load at runtime.
- **Study notes:** Confirm where `touchpad_common` is defined and whether plugin metadata filename must match `K_PLUGIN_CLASS_WITH_JSON`.

## `sources/desktop/plasma-desktop/kcms/touchpad/kded/kded.cpp`
- **Purpose:** Implements `TouchpadDisabler` KDED service for enabling/disabling/toggling touchpad state and showing OSD feedback.
- **Important symbols/configuration:**  
  - `K_PLUGIN_CLASS_WITH_JSON(TouchpadDisabler, "kded_touchpad.json")` binds class to plugin metadata.  
  - `migrateConfig(TouchpadBackend*)` migrates legacy `touchpadrc` autodisable settings into backend device settings, then deletes old group.  
  - Build guard `#if BUILD_KCM_TOUCHPAD_X11` + mode check `TouchpadInputBackendMode::XLibinput` restricts migration to X11/libinput path.  
  - D-Bus service: registers `org.kde.touchpad`; calls OSD method `org.kde.osdService.touchpadEnabledChanged` on `org.kde.plasmashell`.  
  - Watches `org.kde.plasmashell` registration and does delayed init (`lateInit`).
- **Dependencies:** `TouchpadBackend`/`LibinputCommon`, Qt DBus classes (`QDBusConnection`, pending calls/watchers), KConfig (`KSharedConfig`, `KConfigGroup`), KDED module base.
- **Integration role:** Bridge layer between backend touchpad state and desktop UX (global D-Bus control + Plasma OSD), with sleep-state awareness (`PrepareForSleep` from logind).
- **Risks:**  
  - Silent degradation paths (warnings only) if session bus service listing fails or OSD call target is unavailable.  
  - Migration mutates per-device settings and deletes old config group; rollback path is not present.  
  - State sync relies on backend signals (`touchpadStateChanged`, `touchpadReset`); backend mismatch could desync `m_userRequestedSuspend`.
- **Study notes:** Trace `TouchpadBackend::implementation()` and `touchpad_common` backends to confirm behavior on Wayland vs X11 and exact signal emission semantics.

## `sources/desktop/plasma-desktop/kcms/touchpad/kded/kded.h`
- **Purpose:** Declares the KDED module interface and internal state for touchpad control.
- **Important symbols/configuration:**  
  - `Q_CLASSINFO("D-Bus Interface", "org.kde.touchpad")` exposes D-Bus contract.  
  - Public scriptable no-reply slots: `toggle()`, `disable()`, `enable()`.  
  - Private slots coordinate state updates, service watch handling, reset handling, async name fetch completion, and sleep notifications.
- **Dependencies:** `KDEDModule`, Qt DBus watcher/pending call types, `TouchpadBackend`.
- **Integration role:** Defines callable D-Bus surface and internal lifecycle hooks used by `kded.cpp`.
- **Risks:** Raw pointer `TouchpadBackend *m_backend` assumes ownership/lifetime from factory; null is handled in ctor but later methods assume valid backend after construction path.
- **Study notes:** Check `kded.h`/`kded.cpp` contract consistency for null-backend scenarios and whether module can receive DBus calls before full init.

## `sources/desktop/plasma-desktop/kcms/touchpad/kded/kded_touchpad.json`
- **Purpose:** KPlugin metadata and KDED loading policy for the touchpad module.
- **Important symbols/configuration:**  
  - `KPlugin.Name`/`Description` with extensive i18n entries.  
  - `"X-KDE-Kded-autoload": true` and `"X-KDE-Kded-load-on-demand": true`.  
  - `"X-KDE-OnlyShowOnQtPlatforms": ["xcb"]` limits activation to X11/xcb platform.
- **Dependencies:** Consumed by KDE plugin/KDED infrastructure; tied to C++ plugin class via JSON filename in macro.
- **Integration role:** Controls discoverability, localization, and when/where KDED loads this module.
- **Risks:** xcb-only gating means no module activation on Wayland Qt platform; expected behavior should be verified against current touchpad shortcut ownership (comment says KWin handles Wayland).
- **Study notes:** Validate semantics of having both autoload and load-on-demand enabled together in current KDED runtime behavior.

