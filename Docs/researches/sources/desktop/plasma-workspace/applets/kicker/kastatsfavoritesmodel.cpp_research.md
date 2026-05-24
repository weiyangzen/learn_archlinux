# Research: sources/desktop/plasma-workspace/applets/kicker/kastatsfavoritesmodel.cpp

Source group: `group-012446-9f10f24da926`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/CMakeLists.txt`
- Purpose: Build the `kicker` backend as a QML module/plugin (`org.kde.plasma.private.kicker`).
- Important symbols/configuration: `TRANSLATION_DOMAIN=libkicker`, `kickerplugin_SRCS`, DBus codegen (`krunner_interface`, `ksmserver_interface`), Wayland protocol codegen, optional `HAVE_APPSTREAMQT`/`HAVE_ICU`, `BUILD_TESTING`.
- Dependencies: Qt Core/QML/Quick, KDE Frameworks (KIO, Runner, Service, I18n, etc.), Plasma Activities/PlasmaQuick, Wayland client, workspace libs.
- Integration role: Central build wiring for all model/entry classes used by the applet backend.
- Risks: `funnelmodel.cpp` appears twice in `kickerplugin_SRCS`; duplicate source listing is worth checking for warning/noise or toolchain-specific issues.
- Study notes: Good file to map optional feature gates (ICU transliteration, AppStream actions, tests).

### FILE: `sources/desktop/plasma-workspace/applets/kicker/Messages.sh`
- Purpose: Extract translatable strings to `libkicker.pot`.
- Important symbols/configuration: `XGETTEXT` over all `*.cpp`.
- Dependencies: gettext tooling and KDE translation infra variables (`$podir`).
- Integration role: Localization pipeline hook for this component.
- Risks: Only scans `.cpp`; strings in QML/other file types are not covered here.
- Study notes: Keep in sync with where user-visible strings actually live.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/abstractentry.cpp`
- Purpose: Provide base/default no-op implementations for entry behavior.
- Important symbols/configuration: `AbstractEntry`, `AbstractGroupEntry`, `SeparatorEntry`.
- Dependencies: `AbstractModel`, Qt core types.
- Integration role: Shared polymorphic base for app/file/system/group/separator items consumed by models.
- Risks: Defaults are permissive (`isValid=true`) and can hide incomplete subclass implementations.
- Study notes: Derived classes must override behavior used by UI roles/actions.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/abstractentry.h`
- Purpose: Define the entry interface contract used across models.
- Important symbols/configuration: `EntryType` enum, virtual getters (`icon/name/group/url`), action API (`actions/run`), child model API.
- Dependencies: `abstractmodel.h`, Qt types (`QDate`, `QUrl`, `QVariantList`).
- Integration role: Core abstraction enabling mixed item types in one list model.
- Risks: Raw `AbstractModel*` ownership is external; lifecycle assumptions matter.
- Study notes: Entry API maps almost 1:1 to `Kicker::*Role` usage in models.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/abstractmodel.cpp`
- Purpose: Base list-model behavior and shared role-name map.
- Important symbols/configuration: `staticRoleNames()`, icon size handling, favorites/root model helpers.
- Dependencies: Qt model APIs, `Kicker` role constants.
- Integration role: Foundation class for all concrete models and forwarding wrappers.
- Risks: `rootModel()` climbs parent chain and stops on first non-`AbstractModel`; fragile if parent hierarchy changes.
- Study notes: Role table here is canonical for QML bindings across the module.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/abstractmodel.h`
- Purpose: Define shared QML-exposed model interface.
- Important symbols/configuration: Q_PROPERTIES (`count`, `separatorCount`, `iconSize`, `favoritesModel`, `sections`), pure `trigger()`, virtual `refresh()`.
- Dependencies: `QAbstractListModel`, QML registration macros.
- Integration role: Unifies model capabilities so views can treat multiple sources consistently.
- Risks: Many virtual defaults invite partial implementations that compile but misbehave at runtime.
- Study notes: `sections` contract is optional but heavily used by app-list navigation UX.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/actionlist.cpp`
- Purpose: Build and execute context-menu action lists for files/apps/recent docs/system settings.
- Important symbols/configuration: `createActionItem*`, `jumpListActions`, `recentDocumentActions`, `handle*Action`, AppStream and extra action-provider support.
- Dependencies: KIO jobs, KService/KApplicationTrader, KActivities Stats, ContainmentInterface, optional AppStreamQt.
- Integration role: Shared action plumbing called by multiple entry/model types (`AppEntry`, `RecentUsageModel`, `RunnerMatchesModel`, `FileEntry`).
- Risks: Stringly-typed action IDs and QVariant payloads are error-prone; behavior varies with optional deps and environment.
- Study notes: This file is the best map of user-visible right-click behavior and side effects (pinning, forget history, edit app).

### FILE: `sources/desktop/plasma-workspace/applets/kicker/actionlist.h`
- Purpose: Declare action helpers and define custom role enum values.
- Important symbols/configuration: `Kicker` role enum (`DescriptionRole`, `ActionListRole`, `IsDropPlaceholderRole`, etc.) and all `create/handle` action APIs.
- Dependencies: KService, KSharedConfig, QVariant.
- Integration role: Shared interface layer between model-role usage and action execution logic.
- Risks: Role enum stability is critical; any reorder/change breaks QML expectations.
- Study notes: Treat this as public internal ABI for the applet backend/QML.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/appentry.cpp`
- Purpose: Concrete application entry implementation (labeling, grouping, launching, actions, new-install state).
- Important symbols/configuration: `groupName()` locale/ICU logic, `s_newlyInstalledDays=3`, `NameFormat`, `serviceActionFromUrl`.
- Dependencies: KService/KIO, KActivities notifyAccessed, ContainmentInterface, actionlist helpers, optional ICU.
- Integration role: Primary item type in app/favorites/recent/runner flows.
- Risks: URL/id parsing paths are complex; constructor fallback path using `m_id` is suspicious; switch fallthrough in `init()` should be intentional/verified.
- Study notes: Good target for testing locale grouping (CJK/Hangul), action menus, and launch semantics.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/appentry.h`
- Purpose: App entry and app-group entry class declarations.
- Important symbols/configuration: `NameFormat` enum, overrides for actions/run/reload/labels, `AppGroupEntry` child-model holder.
- Dependencies: `AbstractEntry`, KService/Group/Action.
- Integration role: Type declarations used by apps/favorites/root/recent models.
- Risks: Static `m_menuEntryEditor` declared but not shown here; verify definition/use elsewhere.
- Study notes: `AppGroupEntry` is the glue for submenu hierarchy in menu trees.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/appsmodel.cpp`
- Purpose: Main applications list/tree model with filtering/sorting/flattening/pagination/sections.
- Important symbols/configuration: `refreshInternal()`, `processServiceGroup()`, `sortEntries()`, hidden-app actions, `appNameFormat`.
- Dependencies: KSycoca/KServiceGroup menu database, `AppEntry`/`GroupEntry`/`SeparatorEntry`, `SectionsModel`, applet config map.
- Integration role: Core data source for app menu categories and many derived views.
- Risks: Refresh deletes/rebuilds full entry tree; recursive flattening mutates `m_sorted`; action path depends on applet config schema.
- Study notes: Central file for understanding how desktop menu structure becomes UI rows.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/appsmodel.h`
- Purpose: Declare `AppsModel` API and QML-facing configuration toggles.
- Important symbols/configuration: properties (`paginate`, `flat`, `sorted`, `showSeparators`, `showTopLevelItems`, `appNameFormat`, `appletInterface`), parser-status hooks.
- Dependencies: `AbstractModel`, `QQmlParserStatus`, `SectionsModel`.
- Integration role: Configurable backbone model instantiated directly and by `RootModel`/group entries.
- Risks: Many toggles trigger full `refresh()`, so runtime churn can be high.
- Study notes: Signals (`hiddenEntriesChanged`, `cleared`) are important for dependent models.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/computermodel.cpp`
- Purpose: Build “Computer” section combining run-command, pinned system apps, and places/devices.
- Important symbols/configuration: `FilteredPlacesModel`, `RunCommandModel`, `QConcatenateTablesProxyModel` composition.
- Dependencies: KFilePlacesModel, Solid storage access, KAuthorized, KRunner DBus interface, SimpleFavoritesModel.
- Integration role: Specialized aggregate model used as a top-level category.
- Risks: Device mount/open flow is async and branchy; failure paths are mostly silent.
- Study notes: Helpful reference for combining heterogeneous sources via concatenate proxy.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/computermodel.h`
- Purpose: Declarations for computer-section model and its helper proxies.
- Important symbols/configuration: QML properties `appNameFormat`, `appletInterface`, `systemApplications`.
- Dependencies: `ForwardingModel`, Qt proxy model classes, Solid types.
- Integration role: Exposes composite source in a single list-model interface to QML.
- Risks: Mixed-source role handling is custom in `.cpp`; role regressions are easy.
- Study notes: `FilteredPlacesModel` sorting/filter rules define place/device ordering.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/containmentinterface.cpp`
- Purpose: Bridge from kicker actions to Plasma containment/taskmanager operations (pin/add launcher, mutability checks).
- Important symbols/configuration: `Target` routing (`Desktop/Panel/TaskManager`), `m_knownTaskManagers` hard-coded plugin IDs.
- Dependencies: Plasma Applet/Containment/Corona APIs, PlasmaQuick AppletQuickItem, KService.
- Integration role: Enables “Add to Desktop/Panel/Task Manager” actions.
- Risks: Hard-coded taskmanager IDs are acknowledged hack; plugin ID drift can break features.
- Study notes: Uses QMetaObject invocations into QML-facing applet items; contract is runtime-checked only.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/containmentinterface.h`
- Purpose: Public static API for containment integrations.
- Important symbols/configuration: `Target` enum, `mayAddLauncher/hasLauncher/addLauncher`, `screenContainment*`.
- Dependencies: QObject/QQuickItem/QUrl, KService.
- Integration role: Consumed by actionlist and app entries to gate/show launcher actions.
- Risks: Static methods assume applet interface contains `_plasma_applet` property.
- Study notes: Good seam for integration tests with panel/desktop modes.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/dashboardwindow.cpp`
- Purpose: Fullscreen dashboard window wrapper with focus behavior and blur.
- Important symbols/configuration: `toggle()`, key forwarding via `keyEventProxy`, X11-specific skip-taskbar/focus enforcement.
- Dependencies: QQuickWindow, KWindowEffects/System/X11Extras, PlasmaShellWaylandIntegration.
- Integration role: Window shell around dashboard-style kicker UI.
- Risks: Platform-conditional focus handling may diverge between X11 and Wayland.
- Study notes: Event override is key to visibility sync and keyboard routing.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/dashboardwindow.h`
- Purpose: QML-exposed API for dashboard window behavior.
- Important symbols/configuration: properties `mainItem`, `visualParent`, `keyEventProxy`, `backgroundColor`; signal `keyEscapePressed`.
- Dependencies: QQuickWindow/QQuickItem, Plasma Theme.
- Integration role: Declarative control surface for dashboard presentation.
- Risks: Parent/screen tracking via pointers requires careful lifecycle handling.
- Study notes: `visualParent`/screen sync explains multi-monitor placement behavior.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/draghelper.cpp`
- Purpose: Safe drag-and-drop starter utility for QML items.
- Important symbols/configuration: queued `startDrag()` -> `doDrag()`, `dragging` state, icon size, optional extra mime payload.
- Dependencies: QDrag/QMimeData/QIcon/QQuickWindow.
- Integration role: Used by views to initiate drag of app/file/favorite items.
- Risks: MIME extra data forced through `toLatin1()` may lose non-Latin payloads.
- Study notes: Queued invocation avoids crashes if source item is destroyed mid-drag.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/draghelper.h`
- Purpose: Drag helper class declaration and QML API.
- Important symbols/configuration: properties `dragIconSize`, `dragging`; invokables `isDrag`, `startDrag`.
- Dependencies: QObject/QUrl/QML registration.
- Integration role: Simple reusable bridge for drag UX in QML.
- Risks: `doDrag` is invokable/private; misuse from QML should be avoided.
- Study notes: State transitions (`dropped`, delayed `dragging=false`) matter for UI release handlers.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/fileentry.cpp`
- Purpose: File/document entry implementation with open/action support.
- Important symbols/configuration: `KFileItem` lifecycle, `run()` open-url job with execute dialog, file-item action dispatch.
- Dependencies: KIO jobs/UI delegates, `actionlist`.
- Integration role: Represents recent docs, favorites-as-files, and generic URL entries.
- Risks: `m_fileItem` manual ownership; invalid URLs degrade to inert entries.
- Study notes: Behavior differs for files vs non-files (`hasActions` check).

### FILE: `sources/desktop/plasma-workspace/applets/kicker/fileentry.h`
- Purpose: Declaration of runnable file-based entry.
- Important symbols/configuration: overrides for icon/name/description/url/actions/run.
- Dependencies: `AbstractEntry`.
- Integration role: Shared concrete entry for document/file resources.
- Risks: `Q_DISABLE_COPY` prevents accidental shallow copies of owned pointer.
- Study notes: Type is `RunnableType`, not `ApplicationType`, affecting role handling in models.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/forwardingmodel.cpp`
- Purpose: Generic wrapper model forwarding most operations/signals to another model.
- Important symbols/configuration: `setSourceModel`, `indexToSourceIndex`, signal bridging, `trigger/labelForRow/modelForRow`.
- Dependencies: `AbstractModel`, Qt model signals.
- Integration role: Base for adapters like `ComputerModel`, `RecentUsageModel`, `FunnelModel`.
- Risks: Does not remap all advanced model semantics (e.g., persistent indices).
- Study notes: Emits `countChanged` on source inserts/removals/reset for QML consistency.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/forwardingmodel.h`
- Purpose: Forwarding model declaration.
- Important symbols/configuration: property `sourceModel`, slot `reset`, overridable `setSourceModel`.
- Dependencies: `AbstractModel`, QPointer.
- Integration role: Reusable model-adapter primitive.
- Risks: Assumes source supports row/role semantics expected by kicker roles.
- Study notes: `favoritesModel()` delegation is important for action/favorite-aware proxies.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/funnelmodel.cpp`
- Purpose: Specialized forwarding model that swaps source models with minimal reset churn.
- Important symbols/configuration: custom `setSourceModel()` with insert/remove/move-aware transitions.
- Dependencies: `ForwardingModel`.
- Integration role: Smooth model replacement path for dynamic result sets.
- Risks: Counts are compared only at top level; deep structural differences still rely on coarse updates.
- Study notes: Preserves better UX by avoiding full reset when row-count deltas are simple.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/funnelmodel.h`
- Purpose: `FunnelModel` declaration.
- Important symbols/configuration: QML element override of `setSourceModel`.
- Dependencies: `ForwardingModel`.
- Integration role: QML-exposed adapter for incrementally changing data sources.
- Risks: Behavior assumptions depend on source models being list-like.
- Study notes: Useful when source object identity changes frequently.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/kastatsfavoritesmodel.cpp`
- Purpose: Favorites model backed by KActivities Stats links, with per-activity ordering and migration logic.
- Important symbols/configuration: `agentForUrl`, `Private::NormalizedId`, `ResultWatcher` link/unlink handlers, ordering persistence in `kactivitymanagerd-statsrc`.
- Dependencies: KActivities Stats/Consumer, AppEntry/FileEntry, KSycoca, config files.
- Integration role: Main favorites backend for root menu with activity-aware semantics.
- Risks: Complex ID normalization/caching can create edge cases; heavy stateful logic across config + watcher events.
- Study notes: This is the key file for favorite persistence, activity scoping, and old-favorites porting.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/kastatsfavoritesmodel.h`
- Purpose: Public API for activity-aware favorites model.
- Important symbols/configuration: properties `enabled/favorites/maxFavorites/activities`, invokables for add/remove/move/link operations.
- Dependencies: `PlaceholderModel`, KActivities types, KConfig.
- Integration role: QML-facing favorites service used by root and other consumers.
- Risks: `favorites` API is kept for compatibility but intentionally non-functional in implementation.
- Study notes: `initForClient()` is required before full operation.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/placeholdermodel.cpp`
- Purpose: Forwarding-like model that injects a temporary drop placeholder row.
- Important symbols/configuration: `dropPlaceholderIndex`, row/source index mapping helpers, trigger inhibition timer (500ms).
- Dependencies: `AbstractModel`, Qt model signals/timer, kicker roles.
- Integration role: Drag-and-drop friendly wrapper used by favorites workflows.
- Risks: Tree models are explicitly unsupported; logs warnings if encountered.
- Study notes: Placeholder insertion/removal/move emits structural signals carefully for QML DnD UX.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/placeholdermodel.h`
- Purpose: Declaration of placeholder-capable model wrapper.
- Important symbols/configuration: properties `sourceModel`, `dropPlaceholderIndex`; mapping helper methods.
- Dependencies: `AbstractModel`, QPointer/QTimer.
- Integration role: Base for models that need inline placeholder behavior.
- Risks: Trigger suppression window may hide very fast user clicks after DnD changes.
- Study notes: `favoritesModel()` delegates through source when possible.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/processrunner.cpp`
- Purpose: Launch external helper process (`kmenuedit`) from kicker.
- Important symbols/configuration: `runMenuEditor(arg)` using `KIO::CommandLauncherJob`.
- Dependencies: KService lookup, KNotificationJobUiDelegate.
- Integration role: Used by “Edit Application…” action.
- Risks: Hard dependency on desktop file `org.kde.kmenuedit`; missing service just warns.
- Study notes: Defaults arg to `/` to collapse tree when already open.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/processrunner.h`
- Purpose: QML-exposed declaration for process helper.
- Important symbols/configuration: static invokable `runMenuEditor`.
- Dependencies: QObject/QML registration.
- Integration role: Thin bridge callable from C++ action handlers or QML.
- Risks: No return/status channel beyond logs.
- Study notes: Minimal wrapper; behavior is all in `.cpp`.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/recentusagemodel.cpp`
- Purpose: Build recent/popular apps/docs/folders model from KActivities usage data.
- Important symbols/configuration: `IncludeUsage`, `Ordering`, `GroupSortProxy`, `InvalidAppsFilterProxy`, action handling (`forget`, `forgetAll`, open parent).
- Dependencies: KActivities ResultModel/query terms, KIO jobs, KRecentDocument, KService/KApplicationTrader, KFilePlacesModel.
- Integration role: Supplies recent sections in root menu and contextual actions.
- Risks: Mixed proxy/source index mapping is intricate; duplicated `UrlRole` branch in `docData()` suggests inconsistent return type handling.
- Study notes: Query composition (`UsedResources`, activity current, limits) is central to result quality/perf.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/recentusagemodel.h`
- Purpose: Declarations for recent-usage model and helper proxies.
- Important symbols/configuration: enums `IncludeUsage`/`Ordering`, properties `ordering`, `shownItems`.
- Dependencies: `ForwardingModel`, KFilePlacesModel, KActivities `ResultModel`.
- Integration role: QML-configurable recent data source.
- Risks: Behavior depends on parser-status lifecycle (`componentComplete` gating refresh).
- Study notes: Helper proxies encode app-validity filtering and group sort policy.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/rootmodel.cpp`
- Purpose: Compose full launcher root structure (all apps, recents, favorites placeholder, power/session).
- Important symbols/configuration: `GroupEntry`, `AllAppsGroupEntry`, many feature toggles, newly-installed tracking (`s_rememberUninstalledDays=3`), periodic timer + DBus score updates.
- Dependencies: `AppsModel`, `KAStatsFavoritesModel`, `RecentUsageModel`, `SystemModel`, KConfig/KActivities DBus.
- Integration role: Top-level orchestrator model presented by kicker UI.
- Risks: `refresh()` is large and stateful; `m_favorites` can be reassigned in paginated all-apps flow, so ownership/lifecycle should be reviewed.
- Study notes: Best file to understand final menu layout policy and category insertion order.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/rootmodel.h`
- Purpose: Root model API and top-level feature flags.
- Important symbols/configuration: properties for visibility/order (`showAllApps`, `showRecent*`, `showPowerSession`, `highlightNewlyInstalledApps`, etc.).
- Dependencies: `AppsModel` and forward declarations of composed models.
- Integration role: Main QML entry point for menu content configuration.
- Risks: Many toggles trigger full model refresh; UI reactivity/perf balance matters.
- Study notes: Signals define what UI can observe without polling.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/runnermatchesmodel.cpp`
- Purpose: Per-runner results model wrapper adding kicker roles/actions/trigger behavior.
- Important symbols/configuration: extends `KRunner::ResultsModel`, maps data roles, action list augmentation (jump list, pinning, recent docs), `favoritesModel` pointer.
- Dependencies: KRunner, KActivities Consumer (history env), KService/KIO/actionlist helpers.
- Integration role: Backend for search result rows used by `RunnerModel`.
- Risks: Service extraction from match URL/data is runner-specific; guard logic is critical to avoid false positives.
- Study notes: Good reference for integrating third-party runner actions with kicker context actions.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/runnermatchesmodel.h`
- Purpose: Declaration of per-runner results model.
- Important symbols/configuration: properties `name/count/description/querying/favoritesModel`, invokable `trigger()`, signal `requestUpdateQueryString`.
- Dependencies: KRunner QueryMatch/ResultsModel, `AbstractModel`.
- Integration role: QML-consumable search bucket model.
- Risks: Exposes count/querying derived from runner manager state; race conditions should be considered.
- Study notes: `roleNames()` reuses `AbstractModel::staticRoleNames()` for consistency.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/runnermodel.cpp`
- Purpose: Manage set of runner result models and query fan-out/merge behavior.
- Important symbols/configuration: lazy `initializeModels()`, `mergeResults`, enabled-runner filtering via `krunnerrc` and `KConfigWatcher`, query debounce timer.
- Dependencies: KRunner runner metadata/manager, KConfig/KSharedConfig.
- Integration role: Top-level search coordinator feeding one or many `RunnerMatchesModel` instances.
- Risks: Query accounting via `m_queryingModels` depends on balanced `queryFinished` signals from all managers.
- Study notes: Runner enablement is dynamic and config-driven; useful for plugin-level debugging.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/runnermodel.h`
- Purpose: QML-facing declaration for search runner coordinator.
- Important symbols/configuration: properties `favoritesModel`, `appletInterface`, `runners`, `query`, `mergeResults`, `querying`; invokable `modelForRow`, `clear`.
- Dependencies: Qt model APIs, KConfigWatcher, KRunner types.
- Integration role: Exposes search orchestration controls to UI.
- Risks: No inheritance from `AbstractModel`; consumers must treat it as list of submodels.
- Study notes: `requestUpdateQuery`/`anyRunnerFinished` signals support advanced search UX synchronization.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/sectionsmodel.cpp`
- Purpose: Lightweight section-index model (`section` -> `firstIndex`).
- Important symbols/configuration: roles `Qt::DisplayRole=section`, `FirstIndexRole`.
- Dependencies: `QAbstractListModel`.
- Integration role: Supports quick-jump/section headers for app lists.
- Risks: `clear()`/`append()` do not emit model-reset/insert signals directly; caller must manage surrounding notifications.
- Study notes: Designed for internal use where parent model emits `sectionsChanged`.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/sectionsmodel.h`
- Purpose: Declaration of section helper model.
- Important symbols/configuration: `count` property constant, `append/clear/lastSection`.
- Dependencies: Qt list model.
- Integration role: Companion object returned by `AbstractModel::sections`.
- Risks: API intentionally non-standard to avoid exposing mutation methods in QML.
- Study notes: Data structure is minimal (`QString section`, `int firstIndex`).

### FILE: `sources/desktop/plasma-workspace/applets/kicker/simplefavoritesmodel.cpp`
- Purpose: Simple ordered favorites model backed by explicit string list (no activity stats backend).
- Important symbols/configuration: `favorites`, `maxFavorites`, DnD placeholder row, `favoriteFromId()` type dispatch.
- Dependencies: `AppEntry`/`FileEntry`/`SystemEntry`, KSycoca change notifications.
- Integration role: Used for system apps list and other lightweight favorites cases.
- Risks: `trigger()` bounds check ignores placeholder offset mapping; verify with active placeholder.
- Study notes: Good contrast with `KAStatsFavoritesModel` complexity.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/simplefavoritesmodel.h`
- Purpose: Declaration for simple favorites list model.
- Important symbols/configuration: properties `enabled/favorites/maxFavorites/dropPlaceholderIndex`, invokables add/remove/move.
- Dependencies: `AbstractModel`.
- Integration role: QML-facing API for explicit favorites management.
- Risks: Favorites list normalization is limited to duplicate removal; no deep validation until refresh.
- Study notes: Emits `favoriteAdded` for external sync hooks.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/submenu.cpp`
- Purpose: Position and orient submenu popup relative to source item and screen bounds.
- Important symbols/configuration: `offset`, `dialogMirrored`, `facingLeft`, `popupPosition()`, per-screen available geometry logic.
- Dependencies: PlasmaQuick::Dialog, QScreen, KWindowSystem.
- Integration role: Handles submenu placement UX in hierarchical app menu.
- Risks: `facingLeft` only toggled on one branch; ensure state is reset when switching direction.
- Study notes: Vertical overshoot correction snaps by item-height increments.

### FILE: `sources/desktop/plasma-workspace/applets/kicker/submenu.h`
- Purpose: Submenu dialog declaration with QML properties.
- Important symbols/configuration: properties `offset`, `dialogMirrored`, read-only `facingLeft`; override `popupPosition`.
- Dependencies: PlasmaQuick/Dialog.
- Integration role: QML component for nested popup behavior.
- Risks: Placement logic assumes source item has a valid window.
- Study notes: `availableScreenRectForItem()` is exposed for layout helpers/debugging.

