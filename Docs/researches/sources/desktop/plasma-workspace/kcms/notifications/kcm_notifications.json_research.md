# Research: sources/desktop/plasma-workspace/kcms/notifications/kcm_notifications.json

Source group: `group-012589-f3456822beae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/kcms/notifications/CMakeLists.txt`
- Purpose: Builds the Notifications KCM QML module target `kcm_notifications`.
- Important symbols/configuration: `TRANSLATION_DOMAIN="kcm_notifications"`, `kcmutils_add_qml_kcm`, `target_sources(...)`, logging category `KCM_NOTIFICATIONS` (`org.kde.kcm_notifications`).
- Dependencies: KDE Frameworks (`KCMUtils`, `CoreAddons`, `GlobalAccel`, `I18n`, `Service`, etc.), `PW::LibNotificationManager`, `Canberra::Canberra`.
- Integration role: Defines compile/link surface for all KCM implementation files and ties in runtime logging + i18n domain.
- Risks: Missing/incorrect linked components will fail build or break runtime features (global shortcut handling, sound playback, notification settings backend).
- Study notes: Good top-level map of module boundaries and external libraries expected by the code.

### FILE: `sources/desktop/plasma-workspace/kcms/notifications/Messages.sh`
- Purpose: Extracts translatable strings into `kcm_notifications.pot`.
- Important symbols/configuration: Uses `$XGETTEXT` over `*.cpp` and `*.qml`; output path `$podir/kcm_notifications.pot`.
- Dependencies: `bash`, gettext tooling, repository localization pipeline variables (`XGETTEXT`, `podir`).
- Integration role: i18n extraction hook for translators and CI/release workflows.
- Risks: Backtick + `find` usage may be fragile with unusual filenames; extraction scope depends on current directory.
- Study notes: Confirms translation domain from CMake is backed by dedicated POT extraction.

### FILE: `sources/desktop/plasma-workspace/kcms/notifications/filterproxymodel.cpp`
- Purpose: Implements filtering for notification sources shown in UI.
- Important symbols/configuration: `m_query`, `setRecursiveFilteringEnabled(true)`, override `filterAcceptsRow`, special exclusion of `KCMNotifications::plasmaWorkspaceNotifyRcName()`.
- Dependencies: `QSortFilterProxyModel`, `SourcesModel` roles, `KCMNotifications` static helper.
- Integration role: Sits between `SourcesModel` and QML views; supports search and hides Plasma Workspace pseudo-entry from list UI.
- Risks: Filtering only checks `Qt::DisplayRole`; non-display search needs are unsupported. Special-case logic depends on role data consistency for parent/child rows.
- Study notes: `beginFilterChange()/endFilterChange()` is the key Qt pattern used for safe dynamic filtering updates.

### FILE: `sources/desktop/plasma-workspace/kcms/notifications/filterproxymodel.h`
- Purpose: Declares proxy model API and query property for QML binding.
- Important symbols/configuration: `Q_PROPERTY(QString query ...)`, `queryChanged`, override `filterAcceptsRow`.
- Dependencies: Qt model/view base class (`QSortFilterProxyModel`).
- Integration role: Exposes search term state to UI and triggers proxy re-filtering.
- Risks: No explicit role customization; behavior is tightly coupled to `filterAcceptsRow` implementation assumptions.
- Study notes: Minimal surface, easy entry point when tracing search behavior.

### FILE: `sources/desktop/plasma-workspace/kcms/notifications/kcm.cpp`
- Purpose: Main KCM controller: wiring models/settings, load/save/defaults lifecycle, argument-driven navigation, DND shortcut management, sound preview playback.
- Important symbols/configuration: `K_PLUGIN_FACTORY_WITH_JSON`, URI `org.kde.private.kcms.notifications`, `parseArguments` (`--desktop-entry`, `--notifyrc`, `--event-id`), `plasmaWorkspaceNotifyRcName()`, `toggle do not disturb` action metadata, `playSound()` via libcanberra.
- Dependencies: KDE KCM infrastructure (`KQuickManagedConfigModule`, `KGlobalAccel`, plugin factory), `NotificationsData`, `SourcesModel`, `FilterProxyModel`, libnotificationmanager settings classes, libcanberra.
- Integration role: Central orchestrator between QML front-end, per-source/event models, persistent settings objects, and system integrations (global shortcuts + sound theme playback).
- Risks:  
  - Behavior settings indexed by source row assume stable row-order alignment after initial load.  
  - `m_canberraContext` lifecycle lacks visible teardown here (destructor defaulted).  
  - Navigation argument handling defers emit until model load, so timing/order bugs can surface if load flow changes.
- Study notes: This file defines most runtime behavior; map `load/save/defaults/isSaveNeeded` first when debugging state persistence.

### FILE: `sources/desktop/plasma-workspace/kcms/notifications/kcm.h`
- Purpose: Declares KCM public QML-facing API and core state members.
- Important symbols/configuration: Q_PROPERTY exports for models and settings objects, `toggleDoNotDisturbShortcut`, invokables `soundsLocation()` / `playSound()`, `navigateToComponent` signal.
- Dependencies: `KQuickManagedConfigModule`, internal model/data headers, notification manager types, libcanberra forward declaration.
- Integration role: Contract between C++ backend and QML layer.
- Risks: Broad QML-exposed surface means API changes can break UI bindings.
- Study notes: Use as index of what QML can access directly and what must remain internal.

### FILE: `sources/desktop/plasma-workspace/kcms/notifications/kcm_notifications.json`
- Purpose: Plugin metadata and localization bundle for System Settings entry.
- Important symbols/configuration: `KPlugin` block (name/description/icon/form factors), bug URL, doc path, extensive localized keywords, parent category `applications`, weight `20`.
- Dependencies: KDE plugin metadata loader and System Settings catalog/search.
- Integration role: Controls discoverability, categorization, and translated presentation of the KCM.
- Risks: Metadata drift (wrong component/category/keywords) impacts UX discoverability and bug routing.
- Study notes: Large translation payload is data-only; functional debugging usually focuses on a few stable keys (`Name`, `Description`, icon, category fields).

### FILE: `sources/desktop/plasma-workspace/kcms/notifications/notificationsdata.cpp`
- Purpose: Aggregates global notification-related settings objects and manages per-source `BehaviorSettings` lifecycle.
- Important symbols/configuration: `autoRegisterSkeletons()`, `readBehaviorSettings()` from `plasmanotifyrc` (`Applications` + `Services` groups), `isSaveNeededBehaviorSettings()` and `isDefaultsBehaviorSettings()` via `std::ranges::any_of`.
- Dependencies: `KCModuleData`, `KConfig`/`KConfigGroup`, libnotificationmanager settings classes.
- Integration role: Backend data hub used by `KCMNotifications` for load/save/default checks across settings categories.
- Risks: Potential duplication/misalignment with `KCMNotifications::load()` inserting behavior settings by source row; ownership/order assumptions are important.
- Study notes: Compare this pre-read path against runtime row-based inserts to understand final `m_behaviorSettingsList` contents.

### FILE: `sources/desktop/plasma-workspace/kcms/notifications/notificationsdata.h`
- Purpose: Declares `NotificationsData` API for settings access and behavior settings management.
- Important symbols/configuration: Accessors for DND/notification/job/badge settings and behavior-settings batch operations.
- Dependencies: `KCModuleData`, forward declarations for notification manager types.
- Integration role: Encapsulates persistence-oriented logic away from UI controller.
- Risks: `QHash<int, BehaviorSettings*>` keyed by integer index is order-sensitive and less explicit than stable IDs.
- Study notes: Key class for understanding “what is persisted where” outside event-level model logic.

### FILE: `sources/desktop/plasma-workspace/kcms/notifications/soundthemeconfig.cpp`
- Purpose: Tracks current KDE sound theme from `kdeglobals` and emits updates on change.
- Important symbols/configuration: `DEFAULT_SOUND_THEME = "ocean"`, watches `[Sounds] Theme` via `KConfigWatcher`.
- Dependencies: `KConfigWatcher`, `KSharedConfig`, Qt signal/slot mechanism.
- Integration role: Supplies theme name used by `KCMNotifications::playSound()` (`CA_PROP_CANBERRA_XDG_THEME_NAME`).
- Risks: Only reacts to `Sounds/Theme`; other sound-related keys are ignored by design.
- Study notes: Simple reactive config wrapper; useful pattern for lightweight live settings sync.

### FILE: `sources/desktop/plasma-workspace/kcms/notifications/soundthemeconfig.h`
- Purpose: Declares sound-theme watcher object and signal contract.
- Important symbols/configuration: `soundTheme()`, `soundThemeChanged(const QString&)`, private slot `kdeglobalsChanged(...)`.
- Dependencies: `QObject`, `KConfigWatcher`.
- Integration role: Small adapter class consumed by KCM sound preview logic.
- Risks: Header guard style differs from `#pragma once` used elsewhere (not a bug, just style inconsistency).
- Study notes: Minimal and focused; low-complexity component.

### FILE: `sources/desktop/plasma-workspace/kcms/notifications/sourcesmodel.cpp`
- Purpose: Implements hierarchical model of notification sources (apps/services) and their events, including load/save/default logic.
- Important symbols/configuration:  
  - Roles: source + event roles (`NotifyRcNameRole`, `ActionsRole`, `DefaultSoundRole`, etc.).  
  - Data assembly from `*.notifyrc` in notification search paths; regex `^Event/([^/]*)$`.  
  - Adds inferred apps via `KApplicationTrader` (`X-GNOME-UsesNotifications`) and seen-app recovery from `plasmanotifyrc`.  
  - Injects synthetic `"Other Applications"` with desktop entry `@other`.  
  - `saveEvents()` emits DBus signal `/Config` `org.kde.knotification.reparseConfiguration`.
- Dependencies: Qt model APIs, KDE config/service/file utils/trader APIs, `NotificationManager::EventSettings`, DBus.
- Integration role: Primary editable data model for source/event notification behavior used by KCM UI and save pipeline.
- Risks:  
  - Multiple data-origin merges rely on dedupe by desktop entry and may still be sensitive to unusual metadata.  
  - Model reset-heavy operations (`beginResetModel`) can disrupt view state/persistent indexes if callers are careless.  
  - Event role default retrieval toggles `useDefaults(true/false)`, which is subtle and could be error-prone if reused incorrectly.
- Study notes: Most critical file for behavior semantics; trace `load() -> data()/setData() -> saveEvents()` to understand end-to-end flow.

### FILE: `sources/desktop/plasma-workspace/kcms/notifications/sourcesmodel.h`
- Purpose: Declares `SourcesModel` and `SourceData` structure for source/event tree.
- Important symbols/configuration: Role enums, source type enums, Q_INVOKABLE index lookup helpers, event operations (`loadEvents`, `saveEvents`, defaults/save-needed checks).
- Dependencies: `QAbstractItemModel`, `KService`, `eventsettings.h`.
- Integration role: Public model interface consumed by controller/QML, with role names mapped for bindings.
- Risks: `SourceData` stores raw pointers for events; lifetime currently tied to QObject parenting in construction paths.
- Study notes: Role enum here is the authoritative contract for QML bindings and proxy/filter interactions.

