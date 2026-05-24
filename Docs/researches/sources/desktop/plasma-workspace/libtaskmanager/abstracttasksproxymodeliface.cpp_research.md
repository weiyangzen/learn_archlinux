# Research: sources/desktop/plasma-workspace/libtaskmanager/abstracttasksproxymodeliface.cpp

Source group: `group-012663-18120ad8368f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/libtaskmanager/CMakeLists.txt`
- **Purpose:** Builds and installs `taskmanager` (exported as `PW::LibTaskManager`) and its QML module `org.kde.taskmanager`.
- **Important symbols/config:** `taskmanager_LIB_SRCS`, `HAVE_X11` conditional sources, Wayland protocol codegen (`qt6_generate_wayland_protocol_client_sources`), `SOVERSION 6`, logging category `org.kde.plasma.libtaskmanager`.
- **Dependencies:** Qt Core/Gui/Quick/Concurrent/DBus/WaylandClient, KF6 ItemModels/Config/I18n/KIO/Service/WindowSystem, Plasma Activities, `PW::KWorkspace`; optional X11/IconThemes.
- **Integration/risk notes:** Public headers are installed as SDK surface; ABI/versioning and generated protocol headers are central. Qt6.8 `PRIVATE_CODE` conditional changes generated client API behavior and can cause build drift across Qt versions.

## `sources/desktop/plasma-workspace/libtaskmanager/LibTaskManagerConfig.cmake.in`
- **Purpose:** Consumer package config template for `find_package(LibTaskManager)`.
- **Important symbols/config:** `find_dependency(Qt6Core/Gui/Quick, KF6ItemModels)` and inclusion of `LibTaskManagerLibraryTargets.cmake`.
- **Dependencies:** Requires exported targets file from install step.
- **Integration/risk notes:** Public dependency list is minimal vs full private link set; consumers get only required public ABI deps.

## `sources/desktop/plasma-workspace/libtaskmanager/abstracttasksmodel.cpp`
- **Purpose:** Base `QAbstractListModel` behavior and no-op command API for task actions.
- **Important symbols/config:** `roleNames()` augments roles from `AdditionalRoles` enum via `QMetaEnum`; `data()` provides safe defaults for all standard task roles.
- **Dependencies:** Qt model APIs; `AbstractTasksModelIface`.
- **Integration/risk notes:** Default values define fallback semantics used across proxy chains; unknown roles return empty `QVariant`.

## `sources/desktop/plasma-workspace/libtaskmanager/abstracttasksmodel.h`
- **Purpose:** Defines core task-role schema and default action interface for flat task models.
- **Important symbols/config:** Large `AdditionalRoles` enum (window state, virtual desktop, activity, launcher, capture/no-border roles), `QML_ELEMENT` + `QML_UNCREATABLE`.
- **Dependencies:** `QAbstractListModel`, `AbstractTasksModelIface`, generated export header.
- **Integration/risk notes:** This enum is the contract shared by all concrete/proxy models and QML consumers; role stability is high-impact for compatibility.

## `sources/desktop/plasma-workspace/libtaskmanager/abstracttasksmodeliface.h`
- **Purpose:** Pure virtual action interface independent of QObject inheritance.
- **Important symbols/config:** Full set of task control operations (`requestActivate`, move/resize/state toggles, desktop/activity changes, delegate geometry publication).
- **Dependencies:** Qt core types (`QModelIndex`, `QRect`, `QUrl`, `QStringList`).
- **Integration/risk notes:** Enables proxy forwarding even when classes cannot derive from `AbstractTasksModel`.

## `sources/desktop/plasma-workspace/libtaskmanager/abstracttasksproxymodeliface.cpp`
- **Purpose:** Generic forwarding implementation from proxy index to source model interface.
- **Important symbols/config:** `mapIfaceToSource()` + `dynamic_cast<AbstractTasksModelIface*>` + guarded forwarding per method.
- **Dependencies:** Source model implementing `AbstractTasksModelIface`.
- **Integration/risk notes:** Invalid indexes are ignored safely; if source doesn’t implement interface, operations no-op.

## `sources/desktop/plasma-workspace/libtaskmanager/abstracttasksproxymodeliface.h`
- **Purpose:** Reusable proxy-side implementation contract for task action forwarding.
- **Important symbols/config:** Concrete overrides for all interface methods; one required hook `mapIfaceToSource`.
- **Dependencies:** `AbstractTasksModelIface`.
- **Integration/risk notes:** Any proxy in the chain can become action-capable by implementing only index mapping.

## `sources/desktop/plasma-workspace/libtaskmanager/abstractwindowtasksmodel.cpp`
- **Purpose:** Adds window/screen-specific invalidation behavior to task base model.
- **Important symbols/config:** Connects to `QGuiApplication::screenAdded` and each `QScreen::geometryChanged`, emits `dataChanged(..., {ScreenGeometry})` for all rows.
- **Dependencies:** `QGuiApplication`, `QScreen`.
- **Integration/risk notes:** Explicitly favors broad invalidation over fine-grained tracking; simpler but potentially noisy on screen topology changes.

## `sources/desktop/plasma-workspace/libtaskmanager/abstractwindowtasksmodel.h`
- **Purpose:** Abstract base for window-backed task models.
- **Important symbols/config:** Minimal type layer over `AbstractTasksModel`.
- **Dependencies:** `AbstractTasksModel`.
- **Integration/risk notes:** Encapsulates shared screen-geometry refresh policy for all window-task implementations.

## `sources/desktop/plasma-workspace/libtaskmanager/activityinfo.cpp`
- **Purpose:** Thin wrapper exposing current/running activity metadata.
- **Important symbols/config:** Shared static `KActivities::Consumer` and `KActivities::ActivitiesModel` with instance-count lifetime management.
- **Dependencies:** Plasma Activities (`Consumer`, `ActivitiesModel`, `Info`).
- **Integration/risk notes:** Global shared backend reduces duplicate subscriptions; lifecycle relies on static pointer cleanup when last instance is destroyed.

## `sources/desktop/plasma-workspace/libtaskmanager/activityinfo.h`
- **Purpose:** QML-facing activity info API.
- **Important symbols/config:** Q_PROPERTY `currentActivity`, `numberOfRunningActivities`; invokables `runningActivities`, `activityName`, `activityIcon`.
- **Dependencies:** QObject/QML registration; Activity backend via cpp.
- **Integration/risk notes:** Acts as temporary adapter per comment; migration to dedicated activities component is anticipated.

## `sources/desktop/plasma-workspace/libtaskmanager/concatenatetasksproxymodel.cpp`
- **Purpose:** Concrete concatenation proxy implementation for task sources.
- **Important symbols/config:** `mapIfaceToSource` returns `mapToSource`.
- **Dependencies:** `QConcatenateTablesProxyModel`, proxy iface mixin.
- **Integration/risk notes:** Used as first aggregation stage in `TasksModel` pipeline.

## `sources/desktop/plasma-workspace/libtaskmanager/concatenatetasksproxymodel.h`
- **Purpose:** Declares action-forwarding concatenate proxy.
- **Important symbols/config:** Multiple inheritance from `QConcatenateTablesProxyModel` and `AbstractTasksProxyModelIface`.
- **Dependencies:** Qt proxy model + iface.
- **Integration/risk notes:** Enables unified action dispatch across merged source models.

## `sources/desktop/plasma-workspace/libtaskmanager/flattentaskgroupsproxymodel.cpp`
- **Purpose:** Flattens grouped task trees into list form.
- **Important symbols/config:** Extends `KDescendantsProxyModel`; stores `sourceTasksModel` on `setSourceModel`.
- **Dependencies:** KF6 `KDescendantsProxyModel`, proxy iface.
- **Integration/risk notes:** `sourceTasksModel` is currently unused in this file; flattening is key for inline-group display mode.

## `sources/desktop/plasma-workspace/libtaskmanager/flattentaskgroupsproxymodel.h`
- **Purpose:** Interface for tree-to-list flattening proxy with task action forwarding.
- **Important symbols/config:** Overrides `setSourceModel`, `mapIfaceToSource`.
- **Dependencies:** KDescendants + task proxy iface.
- **Integration/risk notes:** Used only when `TasksModel::groupInline == true`.

## `sources/desktop/plasma-workspace/libtaskmanager/launchertasksmodel.cpp`
- **Purpose:** Maintains launcher entries as task rows, including activity scoping and launch/open actions.
- **Important symbols/config:** `launchersOrder`, `activitiesForLauncher`, app metadata cache (`appDataCache`), serialized launcher format, add/remove/merge logic, KSycoca invalidation timer.
- **Dependencies:** KService/KDesktopFile/KSycoca/KIO launcher jobs, KActivities, TaskTools helpers (`appDataFromUrl`, `launcherUrlsMatch`, `runApp`, `defaultApplication`).
- **Integration/risk notes:** Feeds launcher branch into main pipeline and supports persistent config round-trip. URL normalization/duplicate merging is complex; careful with key usage in `activitiesForLauncher` paths and activity merge/remove edge cases.

## `sources/desktop/plasma-workspace/libtaskmanager/launchertasksmodel.h`
- **Purpose:** Public API for launcher task model and launcher list mutation/query operations.
- **Important symbols/config:** `launcherList` property; methods for add/remove per global/activity scope; action overrides launch app/open URLs.
- **Dependencies:** `AbstractTasksModel`.
- **Integration/risk notes:** External callers rely on stable serialization semantics and URL matching behavior.

## `sources/desktop/plasma-workspace/libtaskmanager/launchertasksmodel_p.h`
- **Purpose:** Internal launcher utilities and constants.
- **Important symbols/config:** `NULL_UUID`, `isValidLauncherUrl`, `deserializeLauncher` parser for `[activities]\nURL`.
- **Dependencies:** `tasktools.h` for `defaultApplication`.
- **Integration/risk notes:** Serialization format compatibility is critical for persisted launcher config migration.

## `sources/desktop/plasma-workspace/libtaskmanager/regionfiltermode.h`
- **Purpose:** Enum namespace for region-based filtering mode.
- **Important symbols/config:** `Mode { Disabled, Inside, Intersect, Outside }`, `Q_NAMESPACE`, `QML_ELEMENT`.
- **Dependencies:** Qt metatype/QML registration.
- **Integration/risk notes:** Shared enum consumed by filter proxy and QML configuration.

## `sources/desktop/plasma-workspace/libtaskmanager/screencasting.cpp`
- **Purpose:** Wayland screencast client wrapper for output/window stream creation.
- **Important symbols/config:** `ScreencastingStream` Wayland callbacks (`created/closed/failed/serial`), `Screencasting::createOutputStream/createWindowStream`.
- **Dependencies:** Generated Wayland protocol bindings (`zkde_screencast_unstable_v1`), QWayland extension template, Qt platform native interface.
- **Integration/risk notes:** Requires compositor interface advertisement; warns about required desktop-file interface key. Returns `nullptr` when inactive or unresolved output.

## `sources/desktop/plasma-workspace/libtaskmanager/screencasting.h`
- **Purpose:** Declares QML-exposed screencasting service and stream signal object.
- **Important symbols/config:** `QML_ELEMENT` + `QML_UNCREATABLE` for `Screencasting`; stream signals include PipeWire node and object serial.
- **Dependencies:** QtWayland generated headers, QObject/QML.
- **Integration/risk notes:** API bridges KDE Wayland protocol objects to Qt signal-based lifecycle handling.

## `sources/desktop/plasma-workspace/libtaskmanager/screencastingrequest.cpp`
- **Purpose:** Stateful request object that manages one active screencast stream by window UUID or output name.
- **Important symbols/config:** Properties backing `m_uuid`, `m_outputName`, `m_nodeId`, `m_objectSerial`; `setStream()` wires stream lifecycle signals.
- **Dependencies:** `Screencasting`/`ScreencastingStream`.
- **Integration/risk notes:** Switching uuid/output resets stream and node id; failure path logs warning only (no explicit error property).

## `sources/desktop/plasma-workspace/libtaskmanager/screencastingrequest.h`
- **Purpose:** QML API to request and observe screencast stream handles.
- **Important symbols/config:** Q_PROPERTY for `uuid`, `outputName`, `nodeId`, `objectSerial`; reset setters and change signals.
- **Dependencies:** `screencasting.h`, QObject/QML.
- **Integration/risk notes:** Intended as glue from task/window identity to PipeWire node consumers.

## `sources/desktop/plasma-workspace/libtaskmanager/startuptasksmodel.cpp`
- **Purpose:** Platform-selecting proxy for startup-notification tasks.
- **Important symbols/config:** Static shared `sourceTasksModel`; chooses `WaylandStartupTasksModel` or `XStartupTasksModel` via `KWindowSystem`.
- **Dependencies:** `config-X11.h`, platform-specific startup models, `QIdentityProxyModel`.
- **Integration/risk notes:** Singleton-like source sharing minimizes duplicate platform watchers; if no platform-specific model is created, model remains effectively empty.

## `sources/desktop/plasma-workspace/libtaskmanager/startuptasksmodel.h`
- **Purpose:** Public proxy model for startup tasks with forwarded action interface.
- **Important symbols/config:** Inherits `QIdentityProxyModel` + `AbstractTasksProxyModelIface`; overrides `roleNames`.
- **Dependencies:** task proxy iface.
- **Integration/risk notes:** Used as one source branch in top-level `TasksModel` concatenation chain.

## `sources/desktop/plasma-workspace/libtaskmanager/taskfilterproxymodel.cpp`
- **Purpose:** Central filtering proxy for desktop/activity/screen/region/state/taskbar-pager policies.
- **Important symbols/config:** Rich property state in `Private`; `acceptsRow()` evaluates `AbstractTasksModel` roles; optional per-screen virtual desktop filtering via `VirtualDesktopInfo`.
- **Dependencies:** Qt sort/filter proxy, `RegionFilterMode`, `VirtualDesktopInfo`, X11 DPI adjustment logic (`KWindowSystem` + `qGuiApp->devicePixelRatio`).
- **Integration/risk notes:** Critical gate before grouping/sorting in `TasksModel`. Notable issue: `setFilterByRegion()` emits `filterByActivityChanged()` instead of `filterByRegionChanged()`, likely signal bug affecting bindings.

## `sources/desktop/plasma-workspace/libtaskmanager/taskfilterproxymodel.h`
- **Purpose:** API surface for configurable task filtering.
- **Important symbols/config:** Q_PROPERTY set for filter toggles and filter values; `acceptsRow()` helper exposed.
- **Dependencies:** `QSortFilterProxyModel`, task proxy iface, region enum.
- **Integration/risk notes:** Property notifications drive QML/taskmanager behavior; signal correctness is high-impact.

## `sources/desktop/plasma-workspace/libtaskmanager/taskgroupingproxymodel.cpp`
- **Purpose:** Tree-forming proxy that groups tasks (primarily window tasks) by app identity and forwards operations to source.
- **Important symbols/config:** Custom `rowMap` structure, grouping policy (`groupMode`, threshold, blacklists, demanding-attention behavior), custom model mapping, group aggregate role synthesis in `data()`.
- **Dependencies:** `AbstractTasksModel` roles, `TaskTools::appsMatch/launcherUrlsMatch`, Qt model reset/insert/remove handling.
- **Integration/risk notes:** Core complexity point: manual row-map maintenance + many source signal handlers; regressions can corrupt mapping or grouping behavior. Group operations intentionally fan out actions to children for state sync.

## `sources/desktop/plasma-workspace/libtaskmanager/taskgroupingproxymodel.h`
- **Purpose:** Public interface for grouping behavior and grouping-related actions.
- **Important symbols/config:** Properties for mode/threshold/blacklists; `requestToggleGrouping`; full task action overrides.
- **Dependencies:** `QAbstractProxyModel`, `TasksModel::GroupMode`, task iface.
- **Integration/risk notes:** Serves as policy layer between filter proxy and top-level model; blacklist mutation directly influences future and current grouping.

## `sources/desktop/plasma-workspace/libtaskmanager/tasksmodel.cpp`
- **Purpose:** Top-level orchestration model combining window/startup/launcher sources, applying filtering/grouping/flattening, and exposing user-facing sorting/action API.
- **Important symbols/config:** Model chain: `Concatenate -> TaskFilter -> TaskGrouping -> (optional Flatten) -> TasksModel`; shared static `WindowTasksModel`/`StartupTasksModel`; sort modes (`Alpha`, `Manual`, `VirtualDesktop`, `Activity`, `LastActivated`, `WindowPositionHorizontal`); launcher sync and manual sort map (`sortedPreFilterRows`).
- **Dependencies:** All local task models/proxies, `TaskTools`, `VirtualDesktopInfo`, `ActivityInfo`, Qt sort/filter/model APIs.
- **Integration/risk notes:** This is the integration hotspot. Manual sort/map maintenance, launcher-hide/show interplay, inline grouping transitions, and multi-proxy index translation are major regression risk areas. Study `move()`, `syncLaunchers()`, and `filterAcceptsRow()` together since they encode most behavioral edge cases.

