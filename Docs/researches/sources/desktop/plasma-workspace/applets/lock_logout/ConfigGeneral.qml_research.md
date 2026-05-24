# Research: sources/desktop/plasma-workspace/applets/lock_logout/ConfigGeneral.qml

Source group: `group-012449-406d836b7229`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/applets/lock_logout/CMakeLists.txt`
- **Purpose:** Registers the Lock/Logout Plasma applet target `org.kde.plasma.lock_logout`.
- **Important symbols/config:** `plasma_add_applet(...)`, QML sources (`main.qml`, `config.qml`, `ConfigGeneral.qml`, `data.js`), config resource (`main.xml`), `GENERATE_APPLET_CLASS`.
- **Dependencies:** KDE Plasma CMake macros/build system.
- **Integration role:** Build-time manifest tying runtime QML/UI/config files into a packaged applet plugin.
- **Risks:** File list must stay aligned with actual source set; missing/renamed files break build or runtime loading.
- **Study notes:** Good anchor file to confirm what is shipped and which QML/config assets are canonical.

### `sources/desktop/plasma-workspace/applets/lock_logout/ConfigGeneral.qml`
- **Purpose:** Configuration UI for selecting which actions are shown and reordering them.
- **Important symbols/config:**
  - `cfg_show_*` booleans mirror `main.xml` entries.
  - `cfg_actionsOrder` stores action order.
  - `checkedOptions` enforces at least one enabled option.
  - `SessionManagement` capability checks (`canLock`, `canShutdown`, etc. via dynamic property access).
  - Drag reorder via `Kirigami.ListItemDragHandle` updates `cfg_actionsOrder`.
- **Dependencies:** QtQuick/Layouts/Controls, Kirigami, `org.kde.plasma.private.sessions`, KCM, `data.js`.
- **Integration role:** Writes config consumed by `main.qml` (`Plasmoid.configuration.show_*`, `actionsOrder`).
- **Risks:**
  - `actionMap` is populated twice (redundant loop).
  - `cfgKeys` is filled but not used in this file (possible leftover).
  - Visibility/enablement logic mixes capability and “last checked option” constraint; edge UX states may appear as “Unavailable”.
- **Study notes:** This file is the policy source for action ordering and user-toggle constraints.

### `sources/desktop/plasma-workspace/applets/lock_logout/Messages.sh`
- **Purpose:** Extract translatable strings into POT.
- **Important symbols/config:** `$XGETTEXT`, `find . -name *.js -o -name *.qml -o -name *.cpp`, output `plasma_applet_org.kde.plasma.lock_logout.pot`.
- **Dependencies:** Translation tooling (`xgettext`) and KDE l10n environment (`$podir`).
- **Integration role:** Localization pipeline script for applet UI/tooltips.
- **Risks:** Old-style backticks and unquoted globs/paths are brittle in unusual path names.
- **Study notes:** Confirms JS and QML strings are first-class translation sources.

### `sources/desktop/plasma-workspace/applets/lock_logout/config.qml`
- **Purpose:** Declares applet configuration pages.
- **Important symbols/config:** `ConfigModel` with one `ConfigCategory` (“General”) bound to `ConfigGeneral.qml`.
- **Dependencies:** `org.kde.plasma.configuration`.
- **Integration role:** Entry point for the applet’s settings dialog.
- **Risks:** Minimal; misnaming `source` would silently break config UI loading.
- **Study notes:** Single-category config, so behavior complexity lives in `ConfigGeneral.qml`.

### `sources/desktop/plasma-workspace/applets/lock_logout/data.js`
- **Purpose:** Central action catalog (icon, operation method, config key, tooltip strings, capability requirement).
- **Important symbols/config:**
  - `operation` names map to `SessionManagement` methods (`lock`, `requestShutdown`, etc.).
  - `configKey` maps to persisted keys (`show_<configKey>`).
  - `requires` maps to capability suffix (`can<requires>`).
- **Dependencies:** i18n/i18nc runtime helpers; consumed by both main UI and config UI.
- **Integration role:** Shared schema prevents duplication between runtime buttons and config list.
- **Risks:** Stringly-typed contracts (operation/configKey/requires) can drift; no static checks.
- **Study notes:** Primary place to add/remove actions; update `main.xml` defaults and any capability logic in parallel.

### `sources/desktop/plasma-workspace/applets/lock_logout/main.qml`
- **Purpose:** Runtime applet UI showing action icons and invoking session operations.
- **Important symbols/config:**
  - `PlasmoidItem` + `Flow` adaptive layout by form factor.
  - `buildOrderedModel()` reorders from `Plasmoid.configuration.actionsOrder`.
  - Delegate uses `PlasmaCore.ToolTipArea`, keyboard activation, `TapHandler`.
  - `performOperation(operation)` calls dynamic `session[operation]()`.
- **Dependencies:** Plasma/Kirigami/QtQuick, `SessionManagement`, `data.js`.
- **Integration role:** Final execution layer: reads persisted config, renders visible actions, triggers system session actions.
- **Risks:**
  - Visibility condition appears logically wrong:  
    `visible: show && (requires !== "" || session["can"+requires])`  
    For actions with non-empty `requires`, this is always true; likely intended `(requires === "" || session["can"+requires])`.
  - `visibleButtons` can become `0`; divisions by `visibleButtons` risk invalid geometry.
  - Dynamic method/property calls are runtime-only checked.
- **Study notes:** Highest-impact file for behavior correctness; validate capability gating and zero-button layout handling first.

### `sources/desktop/plasma-workspace/applets/lock_logout/main.xml`
- **Purpose:** KConfig schema for persisted applet settings.
- **Important symbols/config:**
  - `actionsOrder` (`StringList`).
  - `show_*` booleans with defaults (only `show_requestLogoutScreen` and `show_lockScreen` default true).
- **Dependencies:** KDE KConfigXT (`kcfg`) schema tooling/runtime.
- **Integration role:** Storage contract used by config UI and runtime UI.
- **Risks:** Key name changes break existing user settings and JS/QML dynamic lookups.
- **Study notes:** Source of truth for defaults; useful when diagnosing “why this button appears by default”.

### `sources/desktop/plasma-workspace/applets/lock_logout/metadata.json`
- **Purpose:** Plugin metadata (identity, translations, discoverability, compatibility).
- **Important symbols/config:**
  - `KPlugin` block: name, description, icon, category, bug URL, authors, license, website.
  - `FormFactors: ["desktop"]`, `EnabledByDefault: true`.
  - `X-Plasma-API-Minimum-Version: "6.0"`.
  - Localized `Name`/`Description` and keyword indexing.
- **Dependencies:** KDE plugin metadata loader and Plasma package system.
- **Integration role:** Controls plugin registration, searchability in widget explorer, and compatibility gating.
- **Risks:** Metadata quality issues can affect discoverability or localization correctness; API min version constrains runtime compatibility.
- **Study notes:** If applet is “missing” in UI, this file is one of the first checks (ID, API version, form factor, enabled-by-default policy).

