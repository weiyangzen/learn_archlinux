# Research: sources/desktop/plasma-desktop/kcms/recentFiles/kactivitymanagerd_plugins_settings.kcfgc

Source group: `group-011899-d1acdf3d4461`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/recentFiles/CMakeLists.txt`
- **Purpose**: Builds and installs the `kcm_recentFiles` KDE System Settings module (Qt/KF6 plugin), its QML assets, generated config bindings, DBus interface wrapper, and logging category.
- **Important symbols/config**:
  - `TRANSLATION_DOMAIN="kcm_recentFiles"` for i18n extraction/runtime.
  - `KAMD_KCM_DATADIR` install/runtime path; converted to absolute when needed.
  - `configure_file(...recentFiles-kcm-features.h)` injects `KAMD_KCM_DATADIR` macro.
  - `kcmutils_generate_module_data(...)` and `kconfig_add_kcfg_files(...)` generate settings/data glue (`KActivitiesData`, `KActivityManagerdPluginsSettings`).
- **Dependencies**: Qt6 (`Core/Quick/Sql/Qml/DBus`), KF6 (`KCMUtils/XmlGui/I18n/Service` via link), `Plasma::Activities`; DBus XML source for `resourcescoring_interface`.
- **Integration role**: Defines plugin binary, desktop metadata generation, install path under `plasma/kcms/systemsettings_qwidgets`, and QML deployment for the embedded view.
- **Risks**:
  - Links `Qt::QuickWidgets` but `find_package(Qt6...)` does not explicitly request `QuickWidgets`; this can break on stricter setups.
  - Runtime depends on `KAMD_KCM_DATADIR` correctness for loading QML via local file path.
- **Study notes**: This file is the authoritative map for generated artifacts (`moc`, `kcfg`, DBus interface) used by the C++ sources.

## FILE: `sources/desktop/plasma-desktop/kcms/recentFiles/ExcludedApplicationsModel.cpp`
- **Purpose**: Implements a `QAbstractListModel` exposing per-application allow/block state for activity history collection.
- **Important symbols/config**:
  - Roles: `ApplicationIdRole`, `Qt::DisplayRole`, `Qt::DecorationRole`, `BlockedApplicationRole`.
  - Loads settings from generated `KActivityManagerdPluginsSettings`.
  - Reads app IDs from SQLite `.../kactivitymanagerd/resources/database`, table `ResourceScoreCache`, field `initiatingAgent`.
- **Dependencies**: Qt model/sql classes, `QStandardPaths`, `KService` (desktop-name lookup for title/icon), generated settings class.
- **Integration role**: Acts as model for QML UI (`applicationModel`), emits `changed/defaulted/enabledChanged` for KCModule save/default state wiring.
- **Risks**:
  - Bounds checks use `if (index > rowCount())`; `index == rowCount()` and negative values are not rejected, causing out-of-range access in `toggleApplicationBlocked()` and `data()`.
  - `blockedApplicationsItem` incorrectly uses `findItem("allowedApplications")` instead of `"blockedApplications"`; changed/default logic can be wrong.
  - `defaults()` emits `dataChanged(index(0), index(rowCount()-1))` even when empty model (invalid index pair).
- **Study notes**: Core logic merges discovered apps from DB with config allow/block lists and applies `blockedByDefault` policy.

## FILE: `sources/desktop/plasma-desktop/kcms/recentFiles/ExcludedApplicationsModel.h`
- **Purpose**: Declares the model API/signals/slots consumed by the KCM and QML.
- **Important symbols/config**:
  - `Q_PROPERTY(bool enabled ...)` controls whether app-specific controls should be active.
  - Signals: `changed(bool)`, `defaulted(bool)`, `enabledChanged(bool)`.
  - Slots include mutation (`toggleApplicationBlocked`) and lifecycle (`load/save/defaults`).
- **Dependencies**: Qt model base class; KDE `D_PTR` helper macro pattern.
- **Integration role**: Interface contract between C++ model and QML/`RecentFilesKcm`.
- **Risks**: No explicit index validity contract in API docs; callers can pass invalid indices unless guarded in implementation.
- **Study notes**: Role constants and signal semantics are key when tracing UI state propagation.

## FILE: `sources/desktop/plasma-desktop/kcms/recentFiles/Messages.sh`
- **Purpose**: Translation extraction script for UI/resources/source/QML text.
- **Important symbols/config**:
  - Uses `$EXTRACTRC` for `.rc/.ui/.kcfg` and `$XGETTEXT` for `.qml/.h/.js/.cpp`.
  - Outputs pot file: `$podir/kcm_recentFiles.pot`.
- **Dependencies**: KDE l10n tooling environment variables and `find`.
- **Integration role**: Localization pipeline support for `TRANSLATION_DOMAIN`.
- **Risks**: Backtick command substitution and broad `find` patterns can be brittle if run outside expected tree/tooling env.
- **Study notes**: Confirms translatable strings are spread across both QWidget UI and QML/C++.

## FILE: `sources/desktop/plasma-desktop/kcms/recentFiles/definitions.h`
- **Purpose**: Defines shared config-group key macro.
- **Important symbols/config**: `SQLITE_PLUGIN_CONFIG_KEY` = `"Plugin-org.kde.ActivityManager.Resources.Scoring"`.
- **Dependencies**: None beyond preprocessor inclusion.
- **Integration role**: Intended to centralize the kactivitymanagerd plugin config group identifier.
- **Risks**: In the provided code, this macro is not used directly; potential drift vs actual `.kcfg` group name if future edits diverge.
- **Study notes**: Mirrors the `<group name=...>` in `.kcfg`; useful for cross-checking config naming consistency.

## FILE: `sources/desktop/plasma-desktop/kcms/recentFiles/kactivitymanagerd_plugins_settings.kcfg`
- **Purpose**: Declares persistent settings schema for recent-file/activity-history behavior.
- **Important symbols/config**:
  - Config file: `kactivitymanagerd-pluginsrc`.
  - Group: `Plugin-org.kde.ActivityManager.Resources.Scoring`.
  - Entries: `keepHistoryFor`, `blockedByDefault`, `whatToRemember`, `allowedApplications`, `blockedApplications`.
- **Dependencies**: KDE KConfigXT schema format/tooling.
- **Integration role**: Source of generated typed settings class used by KCM/model.
- **Risks**: Integer `whatToRemember` relies on enum-value agreement in C++ (manual mapping in KCM mitigates radio-index mismatch).
- **Study notes**: Two list entries (`allowed`/`blocked`) are jointly maintained by `ExcludedApplicationsModel`.

## FILE: `sources/desktop/plasma-desktop/kcms/recentFiles/kactivitymanagerd_plugins_settings.kcfgc`
- **Purpose**: Generation config for KConfigXT C++ bindings.
- **Important symbols/config**:
  - `ClassName=KActivityManagerdPluginsSettings`
  - `Mutators=true`, `DefaultValueGetters=true`, `Notifiers=true`, etc.
- **Dependencies**: `kconfig_compiler`/KConfigXT build tooling.
- **Integration role**: Produces the class heavily used by both KCM controller and application model.
- **Risks**: Generated API shape is assumed by code (`findItem`, mutators, notifiers); changing flags can silently break call sites.
- **Study notes**: `ParentInConstructor=true` aligns with QObject ownership patterns in this module.

## FILE: `sources/desktop/plasma-desktop/kcms/recentFiles/kcm_recentFiles.cpp`
- **Purpose**: Main KCModule implementation for Recent Files privacy/history settings UI and actions.
- **Important symbols/config**:
  - Plugin entry: `K_PLUGIN_FACTORY_WITH_JSON(... "kcm_recentFiles.json" ...)`.
  - Uses generated settings (`KActivityManagerdPluginsSettings`) and generated DBus proxy (`resourcescoring_interface`).
  - Loads QML view from `KAMD_KCM_DATADIR + "/qml/recentFiles/ExcludedApplicationView.qml"`.
  - Custom `kcfg_property` mapping for `whatToRemember` radio group due to enum/index mismatch.
  - “Forget” actions call `DeleteRecentStats` over session DBus (`KAMD_DBUS_SERVICE`, scoring path).
- **Dependencies**: Qt Widgets/QML/DBus, KF6 config/dialog/message widgets, `ExcludedApplicationsModel`, generated UI header.
- **Integration role**: Orchestrates settings load/save/defaults, unmanaged model change tracking, and history-deletion commands.
- **Risks**:
  - `Private` ctor allocates `excludedApplicationsModel`, then ctor body replaces it with another instance; first object becomes unused (still parent-owned).
  - DBus delete calls are fire-and-forget (no explicit error handling of pending call/result).
  - Runtime hard-depends on installed QML path; missing install/data path breaks embedded view.
- **Study notes**: This is the control hub; model/default indicators/KConfig dialog manager interactions are concentrated here.

## FILE: `sources/desktop/plasma-desktop/kcms/recentFiles/kcm_recentFiles.h`
- **Purpose**: Declares KCModule interface, slots, and local enum for history policy modes.
- **Important symbols/config**:
  - `WhatToRemember` enum: `AllApplications=0`, `SpecificApplications=1`, `NoApplications=2`.
  - Slots: lifecycle (`load/save/defaults`), purge helpers (`forget*`), and UI mapping helper.
- **Dependencies**: `KCModule`, KDE plugin infra, d-pointer helper.
- **Integration role**: Public class contract bound into KDE plugin factory and System Settings.
- **Risks**: `pluginConfig()` declared but not shown in provided implementation snippet; worth confirming definition exists elsewhere to avoid link errors.
- **Study notes**: Enum values are semantically important because `.kcfg` stores `Int`.

## FILE: `sources/desktop/plasma-desktop/kcms/recentFiles/kcm_recentFiles.json`
- **Purpose**: Plugin metadata for System Settings discovery, UI naming, categorization, and search keywords.
- **Important symbols/config**:
  - `KPlugin` block: `Name`, `Description`, `Icon`, bug URL, extensive translations.
  - `X-KDE-System-Settings-Parent-Category`: `security-privacy`.
  - `X-KDE-Weight`: `40`; search keywords include privacy/history terms.
- **Dependencies**: KDE plugin metadata loader and System Settings indexing.
- **Integration role**: Controls how/where the KCM appears and how users find it.
- **Risks**: Metadata/key translation drift can affect discoverability but not core runtime behavior.
- **Study notes**: Confirms product intent is privacy/history management, not just UI cosmetics.

## FILE: `sources/desktop/plasma-desktop/kcms/recentFiles/recentFiles-kcm-features.h.cmake`
- **Purpose**: Template for generated feature/config header consumed by C++.
- **Important symbols/config**:
  - `#cmakedefine KAMD_KCM_DATADIR "@KAMD_KCM_DATADIR@"`.
- **Dependencies**: CMake `configure_file` pipeline.
- **Integration role**: Bridges build-time install path into runtime code for QML loading.
- **Risks**: If macro is undefined or incorrectly expanded, QML source path resolution in `kcm_recentFiles.cpp` fails.
- **Study notes**: Minimal but critical compile-time/runtime boundary file.

