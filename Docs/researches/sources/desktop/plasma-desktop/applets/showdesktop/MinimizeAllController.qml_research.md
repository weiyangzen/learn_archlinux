# Research: sources/desktop/plasma-desktop/applets/showdesktop/MinimizeAllController.qml

Source group: `group-011759-f5589b52074a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/applets/showdesktop/CMakeLists.txt`
- **Purpose:** Build and package the `org.kde.plasma.showdesktop` Plasma applet (QML + C++).
- **Important symbols/configuration:** `TRANSLATION_DOMAIN`, `qt_add_dbus_interface(... org.kde.KWin.xml kwin_interface)`, `plasma_add_applet(... GENERATE_APPLET_CLASS)`, bundled QML/CPP/resources.
- **Dependencies:** `Qt::Core`, `Qt::DBus`, `Qt::Qml`, `Qt::Quick`, `KF6::WindowSystem`.
- **Integration role:** Generates the D-Bus proxy (`kwin_interface`) used by `ShowDesktop`, exposes QML module/classes and applet metadata.
- **Risks:** Build coupling to generated DBus header/source; DBus interface changes require regeneration-compatible updates.
- **Study notes:** This file is the wiring map for where runtime pieces come from.

### FILE: `sources/desktop/plasma-desktop/applets/showdesktop/Controller.qml`
- **Purpose:** Abstract controller contract shared by “peek” and “minimize all” behaviors.
- **Important symbols/configuration:** `active`, `titleActive/titleInactive`, `descriptionActive/descriptionInactive`, computed `title/description`, virtual `toggle()`.
- **Dependencies:** `QtQml`.
- **Integration role:** `main.qml` treats both concrete controllers polymorphically via this API.
- **Risks:** No enforcement of override; missing `toggle()` implementation would silently do nothing.
- **Study notes:** Centralizes UI text/state shape to keep main UI logic simple.

### FILE: `sources/desktop/plasma-desktop/applets/showdesktop/Messages.sh`
- **Purpose:** Extract translatable strings from QML/C++ into POT.
- **Important symbols/configuration:** `$XGETTEXT ... -o $podir/plasma_applet_org.kde.plasma.showdesktop.pot`.
- **Dependencies:** gettext tooling, shell, `find`.
- **Integration role:** i18n pipeline support for strings in applet sources.
- **Risks:** `find` expression lacks parentheses; precedence can include unintended paths in some trees.
- **Study notes:** Keeps translation domain output aligned with CMake `TRANSLATION_DOMAIN`.

### FILE: `sources/desktop/plasma-desktop/applets/showdesktop/MinimizeAllController.qml`
- **Purpose:** Implements “minimize all / restore previously minimized by applet” behavior.
- **Important symbols/configuration:** `TaskManager.VirtualDesktopInfo`, `ActivityInfo`, `TasksModel`; per-activity+desktop keys (`activityDesktopId`); maps `activeByActivityDesktop` and `minimizedClients`; `activate()`, `deactivate()`, `toggle()`.
- **Dependencies:** `org.kde.taskmanager`, base `Controller`.
- **Integration role:** One of two behavior engines consumed by `main.qml`; provides titles/descriptions and active state.
- **Risks:** Manual mutation of JS object maps with explicit `...Changed()` calls is easy to break; keying by concatenated activity/desktop can be fragile; state can drift when tasks disappear/move.
- **Study notes:** Restores only windows it minimized (tracked persistent indexes), not all currently minimized windows.

### FILE: `sources/desktop/plasma-desktop/applets/showdesktop/PeekController.qml`
- **Purpose:** Implements “peek desktop” behavior using KWin show-desktop state.
- **Important symbols/configuration:** `ShowDesktop` QML object, `active: showdesktop.showingDesktop`, `toggle()` forwarding to `showdesktop.toggleDesktop()`, edit-mode title override.
- **Dependencies:** local QML module `plasma.applet.org.kde.plasma.showdesktop`, `org.kde.plasma.plasmoid`, base `Controller`.
- **Integration role:** Alternate behavior engine in `main.qml`, mutually exclusive in contextual actions with minimize-all.
- **Risks:** Depends on DBus/KWin availability via `ShowDesktop`; label logic tied to edit mode may hide active phrasing in edit mode.
- **Study notes:** Thin adapter; most logic is in C++ `ShowDesktop`.

### FILE: `sources/desktop/plasma-desktop/applets/showdesktop/main.qml`
- **Purpose:** Main applet UI, input handling, controller arbitration, tooltip/actions, active indicator rendering.
- **Important symbols/configuration:** `isMinimizeAll` from `Plasmoid.pluginName`; `primaryController` and `activeController` selection; click/key/drop activation paths; contextual actions; `KSvg.FrameSvgItem` active-tab indicator.
- **Dependencies:** `QtQuick`, `QtQuick.Layouts`, `PlasmaCore`, `Kirigami`, `KSvg`, `org.kde.plasma.plasmoid`, local controllers.
- **Integration role:** Bridges shell interactions (panel click, keyboard, drag-over) to controller `toggle()` APIs and exposes current state in icon/title/tooltip.
- **Risks:** Multiple activation triggers (click/key/drop timer) can race perceived state; indicator margin logic depends on container internals (`isAppletContainer/getMargins`).
- **Study notes:** `activeController` prefers whichever mode is active so UI reflects current window-management state, not only plugin default.

### FILE: `sources/desktop/plasma-desktop/applets/showdesktop/main.xml`
- **Purpose:** KConfig schema for applet settings.
- **Important symbols/configuration:** `General/icon` default `user-desktop-symbolic`.
- **Dependencies:** KDE KConfigXT schema format.
- **Integration role:** Backing for `Plasmoid.configuration.icon` used in `main.qml`.
- **Risks:** Minimal; only one setting.
- **Study notes:** Customization surface here is intentionally narrow.

### FILE: `sources/desktop/plasma-desktop/applets/showdesktop/metadata.json`
- **Purpose:** Plasma plugin metadata (identity, translations, category, defaults, capabilities).
- **Important symbols/configuration:** `KPlugin` fields, localized `Name`/`Description`, `EnabledByDefault`, `FormFactors`, `X-Plasma-API-Minimum-Version: 6.0`, `X-Plasma-Provides: org.kde.plasma.windowmanagement`.
- **Dependencies:** Plasma plugin loader/metadata conventions.
- **Integration role:** Determines discoverability, naming, and compatibility in Plasma shell.
- **Risks:** Metadata drift (name/description vs behavior variants) can confuse users if plugin mode differs (peek vs minimize-all presentation).
- **Study notes:** Extremely localization-heavy; functional behavior is not defined here.

### FILE: `sources/desktop/plasma-desktop/applets/showdesktop/org.kde.KWin.xml`
- **Purpose:** DBus introspection contract for KWin show-desktop operations.
- **Important symbols/configuration:** interface `org.kde.KWin`, property `showingDesktop`, method `showDesktop(bool)`, signal `showingDesktopChanged(bool)`.
- **Dependencies:** DBus codegen (`qt_add_dbus_interface`) and KWin DBus API stability.
- **Integration role:** Source of generated proxy used in `ShowDesktop` C++.
- **Risks:** API changes in KWin would break proxy compile/runtime behavior.
- **Study notes:** `showDesktop` is marked no-reply, so callers rely on signal/state observation rather than call return.

### FILE: `sources/desktop/plasma-desktop/applets/showdesktop/showdesktop.cpp`
- **Purpose:** Runtime bridge class between QML and window-manager show-desktop APIs.
- **Important symbols/configuration:** `OrgKdeKWinInterface` on session bus (`org.kde.KWin`, `/KWin`), fallback to `KWindowSystem`, `toggleDesktop()`.
- **Dependencies:** generated `kwin_interface`, Qt DBus, `KWindowSystem`.
- **Integration role:** Exposes unified `showingDesktop` property/action to QML (`PeekController`).
- **Risks:** Emits `showingDesktopChanged` immediately after set, potentially before authoritative WM update; may duplicate with incoming backend signals.
- **Study notes:** Robustness strategy is “prefer DBus if valid, else fallback to KWindowSystem”.

### FILE: `sources/desktop/plasma-desktop/applets/showdesktop/showdesktop.h`
- **Purpose:** Public QObject/QML API definition for show-desktop control.
- **Important symbols/configuration:** `QML_ELEMENT`, `Q_PROPERTY(bool showingDesktop READ ... WRITE ... NOTIFY ...)`, `Q_INVOKABLE toggleDesktop()`.
- **Dependencies:** Qt meta-object system, `qqmlintegration.h`, generated `kwin_interface.h`.
- **Integration role:** Type exported to QML module, consumed by `PeekController`.
- **Risks:** Holds raw pointer `OrgKdeKWinInterface*` (owned by QObject parent, so safe if lifecycle remains parented).
- **Study notes:** Very small API surface by design; all policy lives in QML controllers/main UI.

