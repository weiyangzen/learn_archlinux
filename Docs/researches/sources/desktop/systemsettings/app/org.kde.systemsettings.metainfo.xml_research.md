# Research: sources/desktop/systemsettings/app/org.kde.systemsettings.metainfo.xml

Source group: `group-017545-0ad0d39e0a84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/systemsettings/app/CMakeLists.txt`
- Purpose: Builds the `systemsettings` executable, wires QML module resources, and defines install/runtime packaging behavior.
- Important symbols/configuration: `ecm_add_qml_module(... URI org.kde.systemsettings ...)`, `ecm_target_qml_sources(...)`, `-DPROJECT_VERSION`, install of both `systemsettings.desktop` and `kdesystemsettings.desktop`, symlink creation in `kglobalaccel`, zsh completion install.
- Dependencies: KDE Frameworks (`KF6::*` including `KCMUtils`, `KIOWidgets`, `GuiAddons`, `AuthCore`), Plasma Activities, Qt Quick/QML/QuickWidgets.
- Integration role: Central build manifest for app code + QML + desktop integration artifacts.
- Risks: Very broad link set; silent runtime feature regressions if a KF/Qt target is removed; symlink install code relies on install paths/environment (`DESTDIR`) correctness.
- Study notes: Track `ecm_finalize_qml_module(systemsettings)` behavior and why both desktop entries are shipped.

### FILE: `sources/desktop/systemsettings/app/ExternalAppModule.cpp`
- Purpose: Widget wrapper for modules that are external applications instead of in-process KCMs.
- Important symbols/configuration: `ExternalAppModule::runExternal()`, `showEvent()` first-show auto-launch, fallback to deprecated `X-KDE-PluginInfo-Name`, relaunch button wiring.
- Dependencies: `KIO::ApplicationLauncherJob`, `KIO::createDefaultJobUiDelegate`, `KService`.
- Integration role: Used by `ModuleView` when `MenuItem::isExternalAppModule()` is true.
- Risks: Auto-launch on first show may surprise users; deprecated metadata fallback indicates mixed metadata quality; no explicit failure UI if launch fails.
- Study notes: Check external module desktop metadata quality and launch error surfacing.

### FILE: `sources/desktop/systemsettings/app/ExternalAppModule.h`
- Purpose: Declares the external-module widget and launch lifecycle hooks.
- Important symbols/configuration: `moduleService` (`KService::Ptr`), `firstShow`, `runExternal()` slot, overridden `showEvent`.
- Dependencies: Qt Widgets, generated `ui_externalModule.h`, `KService`.
- Integration role: Type boundary between menu metadata and launcher UI.
- Risks: Stateful first-show logic can misbehave if widget reused unusually.
- Study notes: Ownership is straightforward (`moduleService` const ptr + UI struct by value).

### FILE: `sources/desktop/systemsettings/app/MenuItem.cpp`
- Purpose: Core tree node model for categories/modules with metadata, search keywords, and default-state indicators.
- Important symbols/configuration: `Private` fields (`children`, `metaData`, `moduleData`, category flags), `setCategoryConfig`, `setMetaData`, `keywords`, `descendantForModule`, `updateDefaultIndicator`, `isLibrary`.
- Dependencies: `KPluginMetaData`, `KDesktopFile/KConfigGroup`, `KJsonUtils`, `KCModuleData`, helper `loadModuleData`.
- Integration role: Underlying data object used by `MenuModel`, `SidebarMode`, startup module resolution, and defaults highlighting.
- Risks: Raw owning tree (`qDeleteAll(children)`); recursive indicator updates may cascade frequently; `name()/category()` return non-const refs from const methods.
- Study notes: Keyword design intentionally mixes localized + English terms and strips soft hyphens for search robustness.

### FILE: `sources/desktop/systemsettings/app/MenuItem.h`
- Purpose: Public API contract for `MenuItem` tree operations and metadata access.
- Important symbols/configuration: tree APIs (`child`, `children`, `parent`), metadata setters, indicator APIs, category-owner APIs.
- Dependencies: Forward declarations for KDE metadata/data classes, `KService` include.
- Integration role: Shared interface consumed by menu/model/view layers.
- Risks: Legacy comments reference `KService/KCModuleInfo` semantics no longer fully aligned with current metadata-centric implementation.
- Study notes: Semantics of “category owner” are key for ordering/depth behavior in views.

### FILE: `sources/desktop/systemsettings/app/MenuModel.cpp`
- Purpose: `QAbstractItemModel` adapter exposing `MenuItem` tree to Qt/QML roles and categorized sorting/filtering.
- Important symbols/configuration: custom roles (`DepthRole`, `IsKCMRole`, `DefaultIndicatorRole`, `IsRelevantRole`, `AuxiliaryActionRole`), exception flattening (`addException`, `childrenList`, `parentItem`), signal wiring to `KCModuleData`.
- Dependencies: Qt model APIs, `KCategorizedSortFilterProxyModel` role constants, `KCModuleData`.
- Integration role: Source model for categorized sidebar model and flat search model.
- Risks: Exception-based virtual tree can make parent/row logic subtle; lambda captures depend on `MenuItem` lifetime stability.
- Study notes: `UserFilterRole` joins keywords with zero-width space to avoid false token merges in search.

### FILE: `sources/desktop/systemsettings/app/MenuModel.h`
- Purpose: Declares hierarchical model API and custom role namespace for UI layers.
- Important symbols/configuration: `Roles` enum, exception APIs, `indexForItem`.
- Dependencies: Qt `QAbstractItemModel`.
- Integration role: Stable role contract consumed by `MenuProxyModel` and QML.
- Risks: Root `MenuItem` lifetime must exceed model lifetime; called out in docs.
- Study notes: Role naming is central to QML bindings and filter/sort correctness.

### FILE: `sources/desktop/systemsettings/app/MenuProxyModel.cpp`
- Purpose: Filter/sort proxy with category-aware ordering and relevance/category pruning rules.
- Important symbols/configuration: `lessThan`, `subSortLessThan`, `filterAcceptsRow`, `setShowIrrelevantModules`, overloaded `setFilterRegularExpression`.
- Dependencies: `KCategorizedSortFilterProxyModel`, `MenuModel` roles, `MenuItem`.
- Integration role: Powers both main categorized sidebar and search result behavior.
- Risks: `flags()` disables non-matching items via regex-on-keyword-string, which can diverge from row acceptance semantics; filtering logic is easy to regress due to category/relevance interplay.
- Study notes: Uses Qt 6.9-style `beginFilterChange()` before `invalidateRowsFilter()`.

### FILE: `sources/desktop/systemsettings/app/MenuProxyModel.h`
- Purpose: Declares proxy behavior plus Q_PROPERTY for search text exposure to QML.
- Important symbols/configuration: `filterRegExp` property, relevance visibility toggles.
- Dependencies: KDE categorized proxy model base.
- Integration role: QML-facing filter/sort abstraction.
- Risks: API docs still mention `setFilterRegExp` wording while implementation uses `setFilterRegularExpression`.
- Study notes: Property emits `filterRegularExpressionChanged()` manually in string overload.

### FILE: `sources/desktop/systemsettings/app/ModuleView.cpp`
- Purpose: Hosts loaded KCM pages, lifecycle for apply/reset/default/help, auth, unsaved-change resolution, and header styling.
- Important symbols/configuration: `ModuleView::addModule`, `resolveChanges`, `activeModuleChanged`, `updateButtons`, `authStatusChanged`, custom `CustomTitle`, `mPages`/`mPagesPluginIdMap`.
- Dependencies: `KCModule/KCModuleLoader`, `KPageWidget`, `KAuth`, `KMessageDialog`, `KActivities::ResourceInstance`, `ExternalAppModule`.
- Integration role: Main right-pane content controller used by `SidebarMode`; bridges module metadata to actual module widget runtime.
- Risks: Multiple race-condition comments indicate fragile timing around page closure/header updates; manual signal blocking in page switch path is complex; module destruction ordering is critical.
- Study notes: Handles both QML KCM and QWidget KCM header UX differently; supports per-module help via `X-DocPath`.

### FILE: `sources/desktop/systemsettings/app/ModuleView.h`
- Purpose: Public interface for module loading/display, state transitions, and control actions.
- Important symbols/configuration: slots (`loadModule`, `moduleHelp`, `moduleLoad`, `saveActiveModule`, `moduleDefaults`), signals (`moduleChanged`, `moduleSaved`, `closeRequest`).
- Dependencies: Qt widgets/events, KAuth types, `KPluginMetaData`.
- Integration role: Contract consumed by `SidebarMode` and `SettingsBase`.
- Risks: `closeModules()` intentionally skips save prompt; callers must enforce `resolveChanges()`.
- Study notes: Visibility toggles (`setApplyVisible`, `setDefaultsVisible`) are mode-dependent (System Settings vs Info Center).

### FILE: `sources/desktop/systemsettings/app/SettingsBase.cpp`
- Purpose: Main window bootstrapper: builds module/category tree, initializes toolbar/actions, constructs sidebar mode, manages startup module and window sizing.
- Important symbols/configuration: `initApplication`, `initMenuList`, `initToolBar`, `queryClose`, `sizeHint` scaling by font size, mode switch (`SystemSettings` vs `InfoCenter`).
- Dependencies: `SidebarMode`, `MenuItem`, metadata helper functions, KDE action/help/menu APIs, KIO OpenUrlJob.
- Integration role: Top-level orchestrator from app startup into navigable UI and actions.
- Risks: Recursive category/module assembly relies on metadata consistency; lost+found fallback may mask taxonomy issues; screen-change min-size handling can affect UX on dynamic displays.
- Study notes: Bug-report action toggles between page-specific and general report based on current module metadata.

### FILE: `sources/desktop/systemsettings/app/SettingsBase.h`
- Purpose: Declares main-window state and setup lifecycle.
- Important symbols/configuration: state fields for root/home/lostFound menu nodes, startup module args, action pointers.
- Dependencies: `KMainWindow`, `SidebarMode`, `MenuItem`, KDE UI classes.
- Integration role: Owner of long-lived application UI state.
- Risks: Raw pointers across many UI objects demand strict QObject parenting discipline.
- Study notes: `queryClose()` override is key guardrail for unsaved KCM changes.

### FILE: `sources/desktop/systemsettings/app/SidebarMode.cpp`
- Purpose: Hybrid QML+widgets shell managing sidebar models, search/category synchronization, module loading, defaults highlighting, and action popup.
- Important symbols/configuration: `MenuModel` + `MenuProxyModel` + `KDescendantsProxyModel`, `SubcategoryModel`, `loadModule` row-mapping logic, `toggleDefaultsIndicatorsVisibility`, `initWidget` with `Main.qml`.
- Dependencies: Qt Quick (`QQuickWidget`, `QQmlEngine`, `QQmlComponent`), KDE proxy models/localization contexts, `ModuleView`.
- Integration role: Primary navigation controller connecting model selection to `ModuleView` page loading.
- Risks: Heavy model-index mapping across three proxies is fragile; eventFilter contains explicit QQuickWidget workarounds; startup placeholder vs immediate load path can race with UI state.
- Study notes: Persists defaults-highlighting preference in `systemsettings_sidebar_mode` config group.

### FILE: `sources/desktop/systemsettings/app/SidebarMode.h`
- Purpose: Declares QML-exposed controller (`SidebarMode`) and helper widgets/models (`FocusHackWidget`, `SubcategoryModel`).
- Important symbols/configuration: many `Q_PROPERTY`s for models/active rows/UI state, `Q_INVOKABLE` actions and module load hooks.
- Dependencies: `KSelectionProxyModel`, Qt/QML registration macros.
- Integration role: Public bridge between QML sidebar UI and C++ backend logic.
- Risks: Large surface area to QML increases coupling; property-change signaling must stay consistent with internal state.
- Study notes: `QML_UNCREATABLE` ensures instance ownership remains in C++.

### FILE: `sources/desktop/systemsettings/app/externalModule.ui`
- Purpose: Designer UI for external-module info/relaunch page.
- Important symbols/configuration: `LblText` explanatory label, `PbRelaunch` button with `system-run-symbolic`, centered layout with spacers.
- Dependencies: Qt Widgets `.ui` compilation via `ki18n_wrap_ui`.
- Integration role: Instantiated by `ExternalAppModule` and text localized at runtime.
- Risks: Placeholder `windowTitle`/static geometry are generic; layout mostly spacer-driven.
- Study notes: `LblText` is runtime-populated, not translated in `.ui` file.

### FILE: `sources/desktop/systemsettings/app/kcmmetadatahelpers.h`
- Purpose: Inline discovery/filter/loading helpers for KCM and external module metadata.
- Important symbols/configuration: `MetaDataSource` bitmask enum, `findKCMsMetaData`, `findExternalKCMModules`, platform/form-factor filter, `loadModuleData`.
- Dependencies: `KPluginMetaData`, `KRuntimePlatform`, `KAuthorized`, `KService`, `KPluginFactory`, `QStandardPaths`.
- Integration role: Shared metadata backend for startup list, tree construction, and CLI `--list`.
- Risks: Duplicate plugin IDs only warn (still appended); external module metadata synthesized from `.desktop` files may miss richer plugin semantics.
- Study notes: Filters by Qt platform prefix and runtime form factors; defaults desktop form-factor when runtime list is empty.

### FILE: `sources/desktop/systemsettings/app/kdesystemsettings.desktop`
- Purpose: Alternate launcher desktop file (primarily non-KDE session behavior and AppStream handling).
- Important symbols/configuration: `X-AppStream-Ignore=true`, `NotShowIn=KDE`, DBus service name `org.kde.systemsettings`, translated `Name/GenericName/Comment/Keywords`.
- Dependencies: Desktop environment menu/launcher standards.
- Integration role: Complements `systemsettings.desktop` to avoid duplicate appstream entries and support session-specific exposure.
- Risks: Two launcher files can drift in metadata over time.
- Study notes: Uses same executable and DBus uniqueness contract as main desktop file.

### FILE: `sources/desktop/systemsettings/app/main.cpp`
- Purpose: Entry point for both `systemsettings` and `kinfocenter` modes with CLI parsing and single-instance activation.
- Important symbols/configuration: mode selection from executable name, `KDE_KIRIGAMI_FORMS_STYLE` defaulting to `flat`, `--list`, positional module argument + `--args`, `KDBusService::Unique`.
- Dependencies: Qt app/CLI/surface, KDE about/crash/dbus/windowing APIs, metadata helpers, `SettingsBase`.
- Integration role: Bootstraps app identity, mode, and startup-module routing into UI.
- Risks: Args parsing split-by-spaces limits complex quoted module args; behavior depends on executable path suffix.
- Study notes: `activateRequested` reparses incoming args and reactivates existing window/module.

### FILE: `sources/desktop/systemsettings/app/org.kde.systemsettings.metainfo.xml`
- Purpose: AppStream metadata for software centers/storefronts.
- Important symbols/configuration: component id `org.kde.systemsettings`, launchable desktop-id, translated names/summaries/descriptions, URLs, release history.
- Dependencies: AppStream consumers.
- Integration role: Distribution metadata and user-facing app presentation.
- Risks: Release entries can become stale if not updated; extensive localization requires ongoing sync.
- Study notes: Explicitly provides both desktop IDs to align dual desktop-file packaging.

### FILE: `sources/desktop/systemsettings/app/systemsettings.desktop`
- Purpose: Primary KDE launcher entry for System Settings.
- Important symbols/configuration: `OnlyShowIn=KDE`, `X-KDE-Shortcuts=Tools,Meta+I`, doc path, DBus uniqueness keys, desktop actions launching specific KCMs.
- Dependencies: Desktop launcher/action infrastructure.
- Integration role: User entrypoint plus quick actions to common modules.
- Risks: Very large translated metadata/action blocks are maintenance-heavy; action plugin IDs must stay valid.
- Study notes: Pairs with `main.cpp` DBus startup behavior and module positional argument handling.

### FILE: `sources/desktop/systemsettings/app/systemsettings.zsh`
- Purpose: Shell completion for `systemsettings`, `kinfocenter`, `kcmshell5`, `kcmshell6`.
- Important symbols/configuration: dynamic module completion via `$service --list`, dedupe via associative array, service-specific option sets (`--highlight` only for `kcmshell6`).
- Dependencies: zsh completion system and runtime availability of command `--list`.
- Integration role: CLI usability layer aligned with `main.cpp`/kcmshell behavior.
- Risks: Parsing assumes output format `"plugin - description"`; changes in CLI list output can break completion extraction.
- Study notes: Smartly avoids suggesting already-used modules and supports multi-module quantity for kcmshell variants.

