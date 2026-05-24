# Research: sources/desktop/plasma-desktop/kcms/kded/filterproxymodel.cpp

Source group: `group-011874-4b23f2b4d4fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/kcms/kded/CMakeLists.txt`
- **Purpose:** Build definition for the KCM plugin that configures KDED services.
- **Important symbols/config:**
  - `TRANSLATION_DOMAIN="kcm_kded"` for i18n catalog routing.
  - `kcm_kded_SRCS` includes core implementation files.
  - `qt_add_dbus_interface(... ${KDED_DBUS_INTERFACE} kded_interface)` generates DBus client bindings.
  - Logging category `KCM_KDED` exported and installed.
  - `kcmutils_add_qml_kcm(kcm_kded ...)` creates the QML KCM plugin target.
- **Dependencies:** `KF6::KCMUtilsQuick`, `KF6::I18n`, `Qt::DBus`, plus ECM/KF build macros.
- **Integration role:** Central build glue connecting source files, generated DBus interface, logging infra, and KCM packaging.
- **Risks:** Build depends on externally defined `KDED_DBUS_INTERFACE`; missing/mismatched interface path breaks generation.
- **Study notes:** Trace where `KDED_DBUS_INTERFACE` is set in parent CMake to verify DBus API version alignment.

### FILE: `sources/desktop/plasma-desktop/kcms/kded/Messages.sh`
- **Purpose:** Extract translatable strings into `kcm_kded.pot`.
- **Important symbols/config:** Uses `$XGETTEXT` over `*.cc/*.cpp/*.h/*.qml`; outputs to `$podir/kcm_kded.pot`.
- **Dependencies:** KDE translation tooling environment (`XGETTEXT`, `podir`).
- **Integration role:** Localization pipeline hook for this KCM.
- **Risks:** Shell `find` pattern is broad; may include unintended files if directory layout changes.
- **Study notes:** Confirm CI/i18n scripts invoke this file and that `TRANSLATION_DOMAIN` matches pot naming.

### FILE: `sources/desktop/plasma-desktop/kcms/kded/filterproxymodel.cpp`
- **Purpose:** Implements filtering logic for module list by text query and run-state.
- **Important symbols/config:**
  - `setQuery()` / `setStatusFilter()` call `invalidateFilter()` and emit change signals.
  - `filterAcceptsRow()` checks `Qt::DisplayRole`, `ModulesModel::ModuleNameRole`, and `ModulesModel::StatusRole`.
  - Uses `KDEDConfig::UnknownStatus` as “no status filter”.
- **Dependencies:** `QSortFilterProxyModel`, `ModulesModel` role contracts, `KDEDConfig::ModuleStatus`.
- **Integration role:** View-layer filter sitting between `ModulesModel` and QML UI.
- **Risks:** Assumes source model provides expected roles and types; mismatched roles silently degrade filtering.
- **Study notes:** Verify QML binds to both `query` and `statusFilter`; inspect how status enum is exposed in UI.

### FILE: `sources/desktop/plasma-desktop/kcms/kded/filterproxymodel.h`
- **Purpose:** Declares proxy model API exposed to QML.
- **Important symbols/config:**
  - `Q_PROPERTY(QString query ...)`
  - `Q_PROPERTY(KDEDConfig::ModuleStatus statusFilter ...)`
  - Default `m_statusFilter = KDEDConfig::UnknownStatus` (“all”).
- **Dependencies:** `QSortFilterProxyModel`, `kcmkded.h` (for enum type).
- **Integration role:** Type contract for QML filter controls and list model projection.
- **Risks:** Tight enum coupling to `KDEDConfig`; enum refactor impacts proxy property ABI/usability.
- **Study notes:** Check whether exposing enum via owning KCM type is intentional vs moving enum to shared header.

### FILE: `sources/desktop/plasma-desktop/kcms/kded/kcm_kded.json`
- **Purpose:** Plugin metadata for System Settings KCM discovery and UI labels.
- **Important symbols/config:**
  - `KPlugin` block with `Name`, `Description`, `Icon`, bug URL.
  - Extensive localized `Name`/`Description`/`X-KDE-Keywords`.
  - `X-DocPath: kcontrol/kded/index.html`.
- **Dependencies:** KDE plugin metadata loader and translation system.
- **Integration role:** Runtime registration identity and searchability in System Settings.
- **Risks:** Keyword/name translation drift can affect discoverability; doc path can become stale.
- **Study notes:** Compare with other KCM metadata schemas for any new required keys in current Plasma/KF release.

### FILE: `sources/desktop/plasma-desktop/kcms/kded/kcmkded.cpp`
- **Purpose:** Main KCM controller: model lifecycle, DBus calls to kded, save/load/defaults behavior.
- **Important symbols/config:**
  - `K_PLUGIN_FACTORY_WITH_JSON(... "kcm_kded.json" ...)` registers `KDEDConfig` and `KDEDConfigData`.
  - DBus service name: `org.kde.kded6`; interface object at `/kded`.
  - Registers QML types (`KDEDConfig`, `ModulesModel`, `FilterProxyModel`).
  - Async DBus operations with `QDBusPendingCallWatcher`:
    - `loadModule` / `unloadModule`
    - `loadedModules`
    - `reconfigure`
  - Saves autoload config to `kded5rc` groups `Module-<name>` key `autoload`.
  - Emits UX signals for failures and edge cases (`showSelfDisablingModulesHint`, `showRunningModulesChangedAfterSaveHint`).
- **Dependencies:** Qt DBus, KConfig, KLocalizedString, generated `kded_interface.h`, `ModulesModel`, `FilterProxyModel`.
- **Integration role:** Orchestrator between QML frontend, persistent config, and live kded daemon state.
- **Risks:**
  - Mixed version naming (`kded6` service vs `kded5rc` config file) can be confusing and error-prone if conventions change.
  - Failure paths emit user-facing errors but do not retry/backoff.
  - Logic depends on daemon behavior (`reconfigure` potentially changing running set).
- **Study notes:** Inspect daemon-side semantics for `reconfigure` and config filename compatibility guarantees.

### FILE: `sources/desktop/plasma-desktop/kcms/kded/kcmkded.h`
- **Purpose:** Declares the KCM class interface, QML-visible properties, enums, and invokables.
- **Important symbols/config:**
  - `ModuleType` and `ModuleStatus` enums exposed via `Q_ENUM`.
  - `Q_PROPERTY` for `model`, `filteredModel`, and `kdedRunning`.
  - `Q_INVOKABLE` actions: `startModule`, `stopModule`.
  - Internal state tracking: `m_lastStartedModule`, `m_runningModulesBeforeReconfigure`.
- **Dependencies:** `KQuickConfigModule`, DBus interface forward declarations, model classes.
- **Integration role:** Public contract consumed by QML and backing implementation in `kcmkded.cpp`.
- **Risks:** Enum/type placement in UI-facing class increases coupling across model/proxy/UI layers.
- **Study notes:** Confirm whether enum values are stable for QML/API compatibility across releases.

### FILE: `sources/desktop/plasma-desktop/kcms/kded/kdedconfigdata.cpp`
- **Purpose:** Implements defaults-state detection for KCM data backend.
- **Important symbols/config:**
  - Reads `kded5rc`.
  - Iterates groups prefixed `Module-`.
  - Returns non-default if any `autoload` is `false` (default assumed `true` here).
- **Dependencies:** `KCModuleData`, `KConfig`, `KConfigGroup`.
- **Integration role:** Supports KCM “Defaults” state reporting independent of UI model.
- **Risks:** Assumes default `autoload=true` globally for existing module entries; may diverge from plugin-level defaults for some module types.
- **Study notes:** Cross-check with `ModulesModel::representsDefault()` semantics (which differentiate Autostart vs Manual).

### FILE: `sources/desktop/plasma-desktop/kcms/kded/kdedconfigdata.h`
- **Purpose:** Declares lightweight `KCModuleData` subclass for default-state logic.
- **Important symbols/config:** `bool isDefaults() const override`.
- **Dependencies:** `KCModuleData`, Qt meta-object system.
- **Integration role:** Companion object registered in plugin factory and used by KCM framework.
- **Risks:** Minimal; risk is semantic mismatch with controller/model defaults logic.
- **Study notes:** Verify framework expectations for `isDefaults()` granularity and when it is queried.

### FILE: `sources/desktop/plasma-desktop/kcms/kded/modulesmodel.cpp`
- **Purpose:** Core list model for KDED modules: discovery, categorization, mutable autoload state, runtime status.
- **Important symbols/config:**
  - Roles: display, description, type, autoloadEnabled, status, moduleName, immutable.
  - `load()` discovers plugins via `KPluginMetaData::findPlugins("kf6/kded")`.
  - Reads/writes per-module config from `kded5rc` group `Module-<pluginId>`.
  - Category logic mirrors daemon expectations:
    - `X-KDE-Kded-autoload`
    - `X-KDE-Kded-load-on-demand`
  - Manual type is mapped to `AutostartType` for UI grouping in `data(TypeRole)`.
  - Sorts with `QCollator` and `setIgnorePunctuation(true)`.
  - Tracks dirty/default state with `savedAutoloadEnabled`, `needsSave()`, `representsDefault()`.
  - Runtime status comes from `m_runningModules` and `m_runningModulesKnown`.
- **Dependencies:** Qt model APIs, `KPluginMetaData`, `KConfig`, `KDEDConfig` enums.
- **Integration role:** Primary data provider for KCM list UI and save/default logic.
- **Risks:**
  - Default semantics are nuanced (Autostart default true vs Manual default false); potential mismatch with `KDEDConfigData::isDefaults()`.
  - Manual-type remap in `TypeRole` may obscure true type for consumers.
  - Duplicate plugin IDs are skipped silently after first occurrence.
- **Study notes:** Validate consistency between model defaults, persisted config, and daemon module-init behavior.

### FILE: `sources/desktop/plasma-desktop/kcms/kded/modulesmodel.h`
- **Purpose:** Declares module item struct and list model API/signals.
- **Important symbols/config:**
  - `ModulesModelData` fields include both current and saved autoload state.
  - `Q_DECLARE_TYPEINFO(... Q_RELOCATABLE_TYPE)` hints efficient container moves/copies.
  - Signal `autoloadedModulesChanged` drives KCM dirty/default button state updates.
- **Dependencies:** `QAbstractListModel`, `kcmkded.h` enums.
- **Integration role:** Defines stable role names and mutation surface used by controller and QML.
- **Risks:** Role contract changes can break QML bindings and proxy filtering assumptions.
- **Study notes:** Keep role name strings stable; audit any future additions for backward compatibility.

