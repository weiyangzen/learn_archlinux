# Research: sources/desktop/plasma-desktop/emojier/app/org.kde.plasma.emojier.desktop

Source group: `group-011816-5c563e61c257`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/emojier/app/CMakeLists.txt`
- **Purpose**: Defines how the `plasma-emojier` app is built, linked, QML-packaged, and installed.
- **Important symbols/config**:
  - `add_executable(plasma-emojier emojier.cpp)` sets the C++ entrypoint.
  - `ecm_add_qml_module(... URI org.kde.plasma.emoji.app)` registers the QML module URI used at runtime.
  - `ecm_target_qml_sources(...)` embeds/ships `ui/Emojier.qml` and `ui/CategoryPage.qml`.
  - `target_link_libraries(...)` ties in Qt + KDE Frameworks runtime pieces.
  - Installs `.desktop` file both to app dir and `kglobalaccel` data dir.
- **Dependencies**:
  - Qt: `Widgets`, `Quick`, `GuiPrivate`.
  - KF6: `ConfigGui`, `I18n`, `CoreAddons`, `Crash`, `DBusAddons`, `WindowSystem`.
  - ECM QML module macros (`ecm_add_qml_module`, `ecm_target_qml_sources`).
- **Integration role**: Build glue between C++ bootstrap and QML UI; installation into `kglobalaccel` suggests global shortcut integration path.
- **Risks**:
  - `Qt::GuiPrivate` is private API surface and can be more brittle across Qt updates.
  - Dual install of the same desktop file is intentional-looking but easy to misconfigure if paths/policies change.
- **Study notes**:
  - Verify how `org.kde.plasma.emoji.app` is resolved at runtime and whether QML is compiled/resources-packaged as expected.
  - Check why `kglobalaccel` install is needed in this app’s shortcut activation flow.

### FILE: `sources/desktop/plasma-desktop/emojier/app/emojier.cpp`
- **Purpose**: Main executable bootstrap for KDE Emoji Selector; initializes app metadata/services and loads QML UI.
- **Important symbols/config**:
  - `Qt::AA_DisableSessionManager` disables session-management behavior.
  - `KCrash::initialize()` enables KDE crash handling.
  - `KLocalizedString::setApplicationDomain("org.kde.plasma.emojier")` sets i18n domain.
  - `KAboutData` uses `WORKSPACE_VERSION_STRING`, app name, license, author.
  - CLI option `--replace` maps to `KDBusService::Replace`.
  - `KDBusService(KDBusService::Unique | startup, &app)` enforces single-instance DBus behavior.
  - Config migration:
    - Deletes old `Window` group from main config.
    - Moves `recent`/`recentDescriptions` from config to state config under `Emojier`.
  - QML startup:
    - `engine.rootContext()->setContextObject(new KLocalizedContext(&engine));`
    - `engine.loadFromModule("org.kde.plasma.emoji.app", "Emojier");`
  - Activation handler on `activateRequested` raises/activates existing `QQuickWindow`.
- **Dependencies**:
  - KDE frameworks: AboutData, Crash, DBusService, localization, config, window system.
  - Qt app/QML/DBus/window stack.
  - Generated workspace config header (`config-workspace.h`).
- **Integration role**: Runtime bridge between desktop entry/global activation and QML frontend; handles single-instance behavior and legacy config/state migration.
- **Risks**:
  - No explicit failure path if `loadFromModule` fails (silent startup failure risk unless logged elsewhere).
  - Window config cleanup runs unconditionally; safe intent, but broad deletion of `Window` group should be confirmed.
  - Several includes appear unused in this snippet, which can hide dependency creep.
- **Study notes**:
  - Trace how QML component `Emojier` performs clipboard copy and recent-emoji persistence.
  - Validate whether migration logic is intended to run every launch or only once.

### FILE: `sources/desktop/plasma-desktop/emojier/app/org.kde.plasma.emojier.desktop`
- **Purpose**: Desktop entry metadata for launching and discovering Emoji Selector, including localization and shortcut hints.
- **Important symbols/config**:
  - `Exec=plasma-emojier`, `Type=Application`, `Icon=preferences-desktop-emoticons`.
  - `OnlyShowIn=KDE;` scopes to KDE sessions.
  - `X-DBUS-StartupType=Unique` aligns with single-instance DBus service behavior.
  - `X-KDE-Shortcuts=Meta+.,Meta+Ctrl+Alt+Shift+Space` declares shortcuts.
  - Extensive localized `Name`, `GenericName`, `Comment`, `Keywords`.
  - `SingleMainWindow=true`.
- **Dependencies**:
  - Freedesktop desktop-entry semantics plus KDE-specific keys (`X-KDE-*`, `X-DBUS-*`).
  - Installed into both app dir and `kglobalaccel` (from CMake) for launcher + shortcut integration.
- **Integration role**: User-facing registration layer that ties executable identity, localization, and accelerator behavior into KDE shell infrastructure.
- **Risks**:
  - Shortcut collisions (`Meta+.` especially) can affect usability depending on user/system bindings.
  - Large translation/keyword surface can drift without validation tooling.
- **Study notes**:
  - Confirm how `kglobalaccel` consumes this entry and whether both declared shortcuts are active by default.
  - Cross-check consistency between desktop `X-DBUS-StartupType=Unique` and `KDBusService::Unique` behavior.

