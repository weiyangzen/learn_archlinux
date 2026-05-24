# Research: sources/desktop/plasma-workspace/startkde/session-shortcuts/sessionshortcuts.json

Source group: `group-013160-a59296ace5f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/startkde/session-shortcuts/CMakeLists.txt`

- **Purpose**: Builds and installs a KDED plugin named `plasma_session_shortcuts` for Plasma session shortcut handling.
- **Important symbols/configuration**:
  - `add_definitions(-DTRANSLATION_DOMAIN=\"session-shortcuts-kded\")`: binds i18n calls to this domain.
  - `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kf6/kded")`: declares a KF6 KDED plugin target and install location.
  - `target_link_libraries(...)`: explicit runtime/build deps.
- **Dependencies**:
  - Qt: `Qt::Core`, `Qt::DBus`
  - KDE Frameworks: `KF6::GlobalAccel`, `KF6::XmlGui`, `KF6::I18n`, `KF6::DBusAddons`
  - Plasma Workspace: `PW::KWorkspace`
- **Integration role**: Connects the module source (`main.cpp`) into KDE’s daemon plugin system (`kded`), making it discoverable/loaded as configured in plugin metadata.
- **Risks**:
  - Tight coupling to KF6/PW ABI; version drift can break build/load.
  - `DBusAddons` requirement implies runtime DBus environment assumptions.
- **Study notes**:
  - `KF6::XmlGui`/`KActionCollection` pairing is relevant for global action registration.
  - Install namespace confirms this is a background service plugin, not a standalone app.

---

### `sources/desktop/plasma-workspace/startkde/session-shortcuts/Messages.sh`

- **Purpose**: Extracts translatable strings from `*.cpp` into POT catalog.
- **Important symbols/configuration**:
  - `$XGETTEXT *.cpp -o $podir/session-shortcuts-kded.pot`
- **Dependencies**:
  - Build/l10n tooling must provide `XGETTEXT` and `podir`.
- **Integration role**: Feeds KDE localization pipeline for strings declared in `main.cpp` (`i18n`, `i18nc`).
- **Risks**:
  - Only scans `*.cpp`; strings moved elsewhere (e.g., headers/json) won’t be captured unless tooling is extended.
- **Study notes**:
  - Output catalog name matches translation domain in CMake (`session-shortcuts-kded`), which is important for runtime lookup consistency.

---

### `sources/desktop/plasma-workspace/startkde/session-shortcuts/main.cpp`

- **Purpose**: Implements a KDED module that registers global session-management shortcuts and dispatches corresponding logout/shutdown/reboot requests.
- **Important symbols/configuration**:
  - `class SessionShortcutsModule : public KDEDModule`
  - `K_PLUGIN_CLASS_WITH_JSON(SessionShortcutsModule, "sessionshortcuts.json")`: plugin entrypoint + metadata binding.
  - `SessionManagement` instance used for action effects:
    - `requestLogoutPrompt()`
    - `requestLogout(...)`
    - `requestShutdown(...)`
    - `requestReboot(...)`
  - `KActionCollection`:
    - `setComponentDisplayName("Session Management")`
    - `setComponentName("ksmserver")` for migration compatibility.
  - Action IDs/texts include:
    - `"Log Out"` => “Show Logout Screen” with default `Ctrl+Alt+Delete`
    - `"LogOut"`, `"Shut Down"`, `"Reboot"` (force prompt mode)
    - No-confirmation variants (`"Log Out Without Confirmation"`, `"Halt Without Confirmation"`, `"Reboot Without Confirmation"`)
  - TODOs indicate planned action ID renames and settings migration.
- **Dependencies**:
  - KDE action/accelerator/i18n/plugin stack: `KActionCollection`, `KGlobalAccel`, `KLocalizedString`, `KPluginFactory`, `KDEDModule`
  - Session backend via `<sessionmanagement.h>`
- **Integration role**:
  - Autoloaded daemon module that seeds global shortcuts into KDE’s accelerator system and bridges user key events to session control APIs.
- **Risks**:
  - Action ID rename TODOs can break existing shortcut mappings if migration is incomplete.
  - Multiple dangerous “without confirmation” actions increase accidental-trigger impact if user binds them.
  - Assumes `SessionManagement` API behavior/availability; backend changes can alter semantics.
- **Study notes**:
  - Distinction between display text and stable action IDs is central for shortcut migration behavior.
  - `setComponentName("ksmserver")` suggests backward-compatibility with legacy shortcut storage namespace.

---

### `sources/desktop/plasma-workspace/startkde/session-shortcuts/sessionshortcuts.json`

- **Purpose**: Declares plugin metadata, localization strings, and KDED loading behavior.
- **Important symbols/configuration**:
  - `KPlugin.Name` / `KPlugin.Description` with extensive translations.
  - `OnlyShowIn: "KDE"` limits environment applicability.
  - `X-KDE-Kded-autoload: true`
  - `X-KDE-Kded-load-on-demand: false` (eager load, not lazy).
- **Dependencies**:
  - KDE plugin metadata parser and KDED loader conventions.
- **Integration role**:
  - Controls discovery/registration and startup behavior for `SessionShortcutsModule`.
  - Works with `K_PLUGIN_CLASS_WITH_JSON(..., "sessionshortcuts.json")` binding in C++.
- **Risks**:
  - Autoload + not-on-demand means module is always active in KDE sessions; startup regressions affect all users.
  - Metadata/string mismatches can degrade plugin visibility/debuggability.
- **Study notes**:
  - This file is operational config, not just descriptive metadata; load policy here materially affects runtime behavior.

