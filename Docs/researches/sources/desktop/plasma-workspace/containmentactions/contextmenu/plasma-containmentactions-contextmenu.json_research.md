# Research: sources/desktop/plasma-workspace/containmentactions/contextmenu/plasma-containmentactions-contextmenu.json

Source group: `group-012511-e3530c3817e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/containmentactions/contextmenu/CMakeLists.txt`
- Purpose: Builds and installs the Plasma containment-actions plugin that provides the standard context menu (`org.kde.contextmenu`).
- Important symbols/configuration:
  - `TRANSLATION_DOMAIN="plasma_containmentactions_contextmenu"` ties i18n lookup domain.
  - `contextmenu_SRCS` includes `menu.cpp`/`menu.h`.
  - `qt_add_dbus_interface(... org.kde.krunner.App.xml krunner_interface)` generates KRunner DBus proxy code.
  - `qt_add_dbus_interface(... ${SCREENSAVER_DBUS_INTERFACE} screensaver_interface)` generates screensaver DBus proxy code (interface path comes from outer build config).
  - Plugin target: `plasma_containmentactions_contextmenu`, installed under `plasma/containmentactions`, output name `org.kde.contextmenu`.
- Dependencies: Qt DBus/QML, Plasma libs, KF6 I18n/GlobalAccel/KIO, Activities, and `PW::KWorkspace`.
- Integration role: Registers as a loadable containment-actions plugin used by Plasma containment right-click behavior.
- Risks:
  - Hidden coupling to externally defined `SCREENSAVER_DBUS_INTERFACE`.
  - DBus XML path changes can break generated interface builds.
- Study notes: Verify where `SCREENSAVER_DBUS_INTERFACE` is defined and whether `screensaver_interface` is still consumed in code (not visible in this snippet).

## FILE: `sources/desktop/plasma-workspace/containmentactions/contextmenu/Messages.sh`
- Purpose: Extracts translatable strings from `*.cpp` into `plasma_containmentactions_contextmenu.pot`.
- Important symbols/configuration:
  - Uses `$XGETTEXT` and `$podir` from KDE l10n tooling environment.
- Dependencies: KDE translation extraction workflow.
- Integration role: Keeps plugin UI/action strings translatable.
- Risks:
  - Only scans `*.cpp`; any user-facing strings moved elsewhere would be missed.
- Study notes: Confirm CI/l10n jobs invoke this script in the expected directory context.

## FILE: `sources/desktop/plasma-workspace/containmentactions/contextmenu/menu.cpp`
- Purpose: Implements `ContextMenu` containment-actions plugin: default action ordering, authorization-gated action exposure, runtime action creation, config UI, and persistence.
- Important symbols/configuration:
  - `ContextMenu::restore(...)` seeds default action order and per-action enabled state by containment type (Panel/CustomPanel vs Desktop/other), then overlays saved config.
  - Special pseudo-keys in `m_actionOrder`: `_context`, `_wallpaper`, `_sep1..4`, `_run_command`, `_open_terminal`, `_lock_screen`, `_logout`, `_display_settings`, `_add panel`.
  - Lazy one-time action object creation (`m_runCommandAction`, `m_openTerminalAction`, etc.) with icons/shortcuts.
  - `contextualActions()` builds final menu list, including wallpaper-provided contextual actions via `wallpaperGraphicsObject` + `QQmlListProperty<QAction>`.
  - `action(name)` maps pseudo-keys to concrete actions and checks policy via `KAuthorized`.
  - Slots:
    - `openTerminal()` -> `KTerminalLauncherJob` at home dir.
    - `runCommand()` -> DBus call `org.kde.krunner::App::display()`.
    - `startLogout()` -> `SessionManagement::requestLogoutPrompt()`.
    - `configureDisplays()` -> launches `kcm_kscreen` via `KIO::ApplicationLauncherJob`.
  - Config UI: `createConfigurationInterface()` creates checkbox list from action order; `configurationAccepted()` writes selections into `m_actions`; `save()` persists them.
  - Plugin export: `K_PLUGIN_CLASS_WITH_JSON(ContextMenu, "plasma-containmentactions-contextmenu.json")`.
- Dependencies:
  - Plasma containment/corona APIs.
  - KDE auth/session/launcher/shortcut/services frameworks (`KAuthorized`, `KGlobalAccel`, `KService`, `KIO`, `SessionManagement`).
  - DBus-generated `krunner_interface`.
  - Activities API (`KActivities::Consumer`) for “manage activities” visibility.
- Integration role: Core runtime behavior for desktop/panel right-click menu composition and user customization.
- Risks:
  - Action availability depends on runtime auth/policy/service presence; menu can vary significantly across deployments.
  - Uses dynamic QObject properties (`wallpaperGraphicsObject`, `contextualActions`) with weak compile-time safety.
  - Shortcut lookup may return empty entries; UI still shows actions without displayed shortcut context.
  - “Remove panel” visibility logic is nontrivial; regression risk around immutability/edit mode conditions.
- Study notes:
  - Track pseudo-action keys carefully; config persistence is key-name based.
  - Compare with containment/corona action IDs (`"add panel"`, `"edit mode"`, `"manage activities"`) when debugging missing items.
  - Confirm whether generated `screensaver_interface` is actually unused/dead in this file set.

## FILE: `sources/desktop/plasma-workspace/containmentactions/contextmenu/menu.h`
- Purpose: Declares `ContextMenu` class interface and internal action/config state.
- Important symbols/configuration:
  - Inherits `Plasma::ContainmentActions`.
  - Overrides: `restore`, `contextualActions`, `createConfigurationInterface`, `configurationAccepted`, `save`.
  - Slots: `openTerminal`, `runCommand`, `startLogout`, `configureDisplays`.
  - State: QAction pointers for concrete/special actions, `m_actions` map, `m_actionOrder`, checkbox group `m_buttons`, `SessionManagement* const m_session`.
- Dependencies: Qt containers/widgets, Plasma containment-actions base class, forward-declared `SessionManagement`.
- Integration role: Defines plugin contract surface consumed by Plasma plugin loader/runtime.
- Risks:
  - Raw pointers rely on Qt parent ownership; safe if object tree remains intact, but refactors could break lifecycle assumptions.
- Study notes: Header mirrors runtime behavior tightly; action key semantics are implemented in `menu.cpp`.

## FILE: `sources/desktop/plasma-workspace/containmentactions/contextmenu/plasma-containmentactions-contextmenu.json`
- Purpose: Plugin metadata for discovery and UI presentation.
- Important symbols/configuration:
  - `KPlugin.Name` with extensive locale translations.
  - `X-Plasma-HasConfigurationInterface: true` indicates configurable plugin UI exists.
- Dependencies: KDE/Plasma plugin metadata loader.
- Integration role: Enables plugin listing/loading and translated display name in UI.
- Risks:
  - Metadata drift (name/interface flag) can desync from implementation capabilities.
- Study notes: Keep JSON filename aligned with `K_PLUGIN_CLASS_WITH_JSON` reference in `menu.cpp`.

