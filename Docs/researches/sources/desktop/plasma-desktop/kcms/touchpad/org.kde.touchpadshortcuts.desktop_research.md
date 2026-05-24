# Research: sources/desktop/plasma-desktop/kcms/touchpad/org.kde.touchpadshortcuts.desktop

Source group: `group-011919-25fa96fbf38d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/touchpad/CMakeLists.txt`
- **Purpose:** Build orchestration for the touchpad KCM, shared backend code, DBus interface generation, plugin install, and logging category export.
- **Important symbols/configuration:** `BUILD_KCM_TOUCHPAD_X11` gates X11 dependency checks; hard-fails with `message(FATAL_ERROR)` if required X11 libs are missing. `add_definitions(-DTRANSLATION_DOMAIN="kcm_touchpad")` sets i18n domain.
- **Dependencies:** Qt (`Core`, `Widgets`, `Quick`, DBus codegen), KF6 (`XmlGui`, `ConfigCore`, `WindowSystem`, `I18n`, `CoreAddons`, `KCMUtilsQuick`), Plasma, X11 libs (conditional).
- **Integration role:** Produces `touchpad_common` static lib, KCM plugin `kcm_touchpad`, installs `org.kde.touchpad.xml`, logging categories, and shortcut desktop file. Post-build symlink creates `kcm_touchpad_init.so` for `kcminit`.
- **Risks:** Build breaks fast on partial X11 setups; symlink-based `kcminit` install can be packaging-sensitive if relative layout differs.
- **Study notes:** Follow into `backends/` and `kded/` for behavior; this file is the feature composition map.

## `sources/desktop/plasma-desktop/kcms/touchpad/Messages.sh`
- **Purpose:** Translation extraction script for UI/resource/code strings.
- **Important symbols/configuration:** Uses `$EXTRACTRC` over `*.rc/*.ui/*.kcfg` into `rc.cpp`, then `$XGETTEXT` over `rc.cpp` and `*.qml/*.cpp/*.h` into `kcm_touchpad.pot`.
- **Dependencies:** KDE l10n tooling environment (`EXTRACTRC`, `XGETTEXT`, `$podir`).
- **Integration role:** Keeps translatable strings synced for translators.
- **Risks:** Relies on shell `find` patterns and env vars; missing tooling/env yields silent or partial extraction.
- **Study notes:** Confirm this script is wired into repo-wide i18n targets.

## `sources/desktop/plasma-desktop/kcms/touchpad/README.md`
- **Purpose:** High-level capability summary.
- **Important symbols/configuration:** Feature split by platform: KCM on Wayland+X; daemon and applet are X-only.
- **Dependencies:** Implies X-specific runtime pieces for typing/mouse auto-disable and shortcuts.
- **Integration role:** Quick orientation for contributors.
- **Risks:** Minimal detail; can drift from implementation as features evolve.
- **Study notes:** Treat as intent, validate against `kded` and backend code.

## `sources/desktop/plasma-desktop/kcms/touchpad/kcm.cpp`
- **Purpose:** Main KCM runtime logic and plugin entry points.
- **Important symbols/configuration:** `K_PLUGIN_FACTORY_WITH_JSON(...)` registers `KCMTouchpad` and `TouchpadModuleData`. `kcminit()` runs only on X11 when compiled with `BUILD_KCM_TOUCHPAD_X11`. `Message` helper type encapsulates user-facing status.
- **Dependencies:** `TouchpadBackend`, `TouchpadModuleData`, `KQuickConfigModule`, `KWindowSystem`, QML type registration.
- **Integration role:** Bridges backend state/events to UI (`needsSave`, hotplug/save-load messages, current device index handling).
- **Risks:** `setCurrentDeviceIndex` dereferences `m_backend` (assumes backend exists); backend init failures are handled, but subsequent code paths depend on that invariant.
- **Study notes:** Trace signal flow from backend (`needsSaveChanged`, `deviceAdded/Removed`) to QML UX messaging.

## `sources/desktop/plasma-desktop/kcms/touchpad/kcm.h`
- **Purpose:** Public interface for KCM and lightweight message model exposed to QML.
- **Important symbols/configuration:** `MessageType` namespace enum (`None/Information/Error`), `Message` as `Q_GADGET`, `KCMTouchpad` `Q_PROPERTY` set for backend and message state.
- **Dependencies:** `KQuickConfigModule`, Qt meta-object system.
- **Integration role:** Defines QML-visible API surface and lifecycle overrides (`load/save/defaults`).
- **Risks:** Raw pointer member `TouchpadBackend *m_backend` depends on external lifetime guarantees.
- **Study notes:** Compare with QML consumers to confirm property contracts and expected signal timing.

## `sources/desktop/plasma-desktop/kcms/touchpad/kcm_touchpad.json`
- **Purpose:** KPlugin metadata for System Settings discovery, labeling, keywords, init behavior, and module relevance behavior.
- **Important symbols/configuration:** `X-KDE-Init-Phase: 1`, `X-KDE-System-Settings-Uses-ModuleData: true`, parent category `pointing-devices`, weight `20`, extensive localized `Name/Description/Keywords`.
- **Dependencies:** KDE plugin loader and System Settings metadata conventions.
- **Integration role:** Controls where/how module appears and searchability across locales.
- **Risks:** Very large localized keyword surface is hard to maintain; metadata drift can impact discoverability.
- **Study notes:** Cross-check `Uses-ModuleData` with `TouchpadModuleData` relevance behavior.

## `sources/desktop/plasma-desktop/kcms/touchpad/org.kde.touchpadshortcuts.desktop`
- **Purpose:** Global shortcut service definition for touchpad enable/disable/toggle actions.
- **Important symbols/configuration:** `X-KDE-GlobalShortcutType=Service`; actions call DBus methods on `org.kde.touchpad` at `/modules/kded_touchpad` (`enable`, `disable`, `toggle`); includes migration keys.
- **Dependencies:** `dbus-send`, kded touchpad module implementing the DBus interface.
- **Integration role:** Connects keyboard shortcuts to runtime touchpad state control.
- **Risks:** `DisableTouchpad` and `ToggleTouchpad` action `Name` fields are set to “Enable Touchpad” (likely copy/paste localization bug), causing misleading UI labels.
- **Study notes:** Verify DBus method compatibility with generated `org.kde.touchpad.xml` and kded implementation.

## `sources/desktop/plasma-desktop/kcms/touchpad/touchpadbackend.cpp`
- **Purpose:** Backend selector/factory for platform-specific touchpad implementations.
- **Important symbols/configuration:** `TouchpadBackend::implementation()` chooses X11 (`XlibBackend`) or Wayland (`KWinWaylandBackend`) based on `KWindowSystem` and compile flags.
- **Dependencies:** Compile-time flags `BUILD_KCM_TOUCHPAD_X11`, `BUILD_KCM_TOUCHPAD_KWIN_WAYLAND`; runtime platform detection.
- **Integration role:** Single entry point used by KCM and module-data for backend access.
- **Risks:** Returns raw pointer to thread-local shared object; behavior is thread-local and can differ per thread. No fallback backend if neither platform matches.
- **Study notes:** Inspect concrete backend constructors for error propagation and signal emission guarantees.

## `sources/desktop/plasma-desktop/kcms/touchpad/touchpadbackend.h`
- **Purpose:** Abstract backend interface and shared signal contract.
- **Important symbols/configuration:** `TouchpadInputBackendMode` enum compile-gated by platform flags; virtual methods for config lifecycle (`load/save/defaults`), device/state queries, and event watching.
- **Dependencies:** `LibinputCommon`, Qt object/signals.
- **Integration role:** Defines the stable contract consumed by KCM UI and daemon-related logic.
- **Risks:** Default virtual implementations mostly no-op/false; incorrect subclassing can silently degrade functionality if overrides are missed.
- **Study notes:** Audit subclasses for complete override coverage and correct `needsSaveChanged`/device signals.

## `sources/desktop/plasma-desktop/kcms/touchpad/touchpadmoduledata.cpp`
- **Purpose:** Dynamic module relevance logic for System Settings visibility.
- **Important symbols/configuration:** In ctor, obtains backend and connects `inputDevicesChanged` to `updateRelevance()`. Relevance is `deviceCount() > 0`.
- **Dependencies:** `KCModuleData`, `TouchpadBackend`.
- **Integration role:** Hides/shows or marks module relevance based on current hardware presence.
- **Risks:** No explicit null-check after `TouchpadBackend::implementation()`; assumes backend always available in supported sessions.
- **Study notes:** Validate behavior when backend selection fails or when device hotplug timing is delayed.

## `sources/desktop/plasma-desktop/kcms/touchpad/touchpadmoduledata.h`
- **Purpose:** Declaration for module relevance helper class.
- **Important symbols/configuration:** `TouchpadModuleData : KCModuleData`, private `updateRelevance()`, backend pointer member.
- **Dependencies:** `KCModuleData` framework class.
- **Integration role:** Companion to `kcm_touchpad.json` (`Uses-ModuleData`) enabling runtime relevance decisions.
- **Risks:** Pointer lifetime/nullability is implicit.
- **Study notes:** Small but central for discoverability behavior; pair with systemsettings module-loading flow.

