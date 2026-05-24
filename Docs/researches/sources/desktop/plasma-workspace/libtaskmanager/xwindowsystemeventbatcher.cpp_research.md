# Research: sources/desktop/plasma-workspace/libtaskmanager/xwindowsystemeventbatcher.cpp

Source group: `group-012664-a1efc35a600b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/libtaskmanager/tasksmodel.h`
- **Purpose:** Declares the high-level unified `TasksModel` proxy exposed to QML; merges launcher/startup/window task lifecycles and provides filtering, sorting, grouping, and task actions.
- **Important symbols/config:** `SortMode`, `GroupMode`, many `Q_PROPERTY` flags (`filterBy*`, `sortMode`, `groupMode`, launcher/group blacklists, reordering, `activeTask`), `move()`/`syncLaunchers()`, launcher mutation APIs, and all task request methods from `AbstractTasksModelIface`.
- **Dependencies/integration:** Inherits `QSortFilterProxyModel`, `AbstractTasksModelIface`, `QQmlParserStatus`; depends on `VirtualDesktopInfo`/`ActivityInfo`; designed as the central UI-facing model for task manager plasmoids.
- **Risks/study notes:** Behavior complexity is in interactions between `separateLaunchers`, `launchInPlace`, inline grouping, and threshold/blacklists; validate edge cases where multiple filters are enabled simultaneously and when source data churns quickly.

## `sources/desktop/plasma-workspace/libtaskmanager/tasktools.cpp`
- **Purpose:** Implements shared task utility logic: app metadata resolution, window->launcher mapping heuristics, process/service lookup, default app resolution, launcher URL comparison, launching, and “new instance” capability checks.
- **Important symbols/config:** `appDataFromUrl()`, `windowUrlFromMetadata()`, `servicesFromPid()`, `servicesFromCmdLine()`, `defaultApplication()`, `launcherUrlsMatch()`, `appsMatch()`, `runApp()`, `canLauchNewInstance()`.
- **Dependencies/integration:** Heavy KDE stack usage (`KService`, `KApplicationTrader`, `KIO` jobs, `KProcessList`, `KWindowSystem`, activities API); used by both X11 and Wayland tasks/startup models for app identity and launch behavior.
- **Risks/study notes:** Heuristic matching can false-positive/false-negative across localized names, RDN desktop IDs, containerized apps; `/proc/<pid>/environ` parsing is platform-sensitive; note typoed API name `canLauchNewInstance` is public and thus sticky ABI surface.

## `sources/desktop/plasma-workspace/libtaskmanager/tasktools.h`
- **Purpose:** Public utility API declarations and `AppData` contract shared across task models.
- **Important symbols/config:** `AppData`, `UrlComparisonMode`, exported functions for metadata mapping, launching, URL matching, geometry mapping, and instance-launch capability.
- **Dependencies/integration:** Exposes KDE types (`KService::List`, `KSharedConfig` include) and Qt model/url/icon primitives; consumed broadly by backend models.
- **Risks/study notes:** Header comments mention config-driven mapping TODO that is not represented in current signatures; `canLauchNewInstance` is non-exported here (no `TASKMANAGER_EXPORT`) and typo remains part of call sites.

## `sources/desktop/plasma-workspace/libtaskmanager/virtualdesktopinfo.cpp`
- **Purpose:** Implements cross-platform virtual desktop info/control backend with shared singleton-like private state, emitting unified signals for desktop topology and current desktop changes.
- **Important symbols/config:** `VirtualDesktopInfo::Private` abstraction; `XWindowPrivate` and `WaylandPrivate` implementations; DBus-backed `navigationWrappingAround`; Wayland protocol wrappers `PlasmaVirtualDesktop*`.
- **Dependencies/integration:** X11 path uses `KX11Extras`/`NETRootInfo`; Wayland path uses `org_kde_plasma_virtual_desktop(_management)` protocol + `QWaylandClientExtension`; used by task models for desktop-aware filtering/actions.
- **Risks/study notes:** Static `VirtualDesktopInfo::d` + manual refcount is process-global mutable state (lifetime/thread-safety considerations); Wayland per-screen current desktop map can stale if output naming changes; fallback behavior on DBus errors defaults wrapping=true.

## `sources/desktop/plasma-workspace/libtaskmanager/virtualdesktopinfo.h`
- **Purpose:** Public QObject/QML API for virtual desktop state and control.
- **Important symbols/config:** Properties for `currentDesktop`, `desktopIds/names`, `desktopLayoutRows`, `navigationWrappingAround`; invokables for per-screen queries and activate/create/remove operations.
- **Dependencies/integration:** QML element used by filtering/sorting logic in higher-level models and UI.
- **Risks/study notes:** Cross-platform type split (`QString` vs `uint`) is exposed via `QVariant`; callers must normalize desktop IDs carefully.

## `sources/desktop/plasma-workspace/libtaskmanager/waylandstartuptasksmodel.cpp`
- **Purpose:** Tracks pending startup activations on Wayland via plasma activation feedback protocol and exposes them as startup tasks.
- **Important symbols/config:** `PlasmaActivation`, `PlasmaActivationFeedback`, `Private::Startup` vector, config-driven enable/timeout from `klaunchrc` (`FeedbackStyle.TaskbarButton`, `TaskbarButtonSettings.Timeout`).
- **Dependencies/integration:** Depends on Wayland plasma activation protocol, `KConfigWatcher`, and `tasktools::appDataFromUrl`; feeds startup entries that unified task models can merge with windows/launchers.
- **Risks/study notes:** Startup entry creation waits for valid `app_id` desktop file discovery; invalid IDs are dropped; timeout cleanup is crucial to avoid stuck startup tasks when finish events are missing.

## `sources/desktop/plasma-workspace/libtaskmanager/waylandstartuptasksmodel.h`
- **Purpose:** Declares Wayland startup task model subclass of `AbstractTasksModel`.
- **Important symbols/config:** Overrides only `data()` and `rowCount()`, with `Private` ownership via `std::unique_ptr`.
- **Dependencies/integration:** Lightweight façade over protocol/config logic in cpp.
- **Risks/study notes:** Minimal API surface; behavior entirely dependent on backend protocol availability and config toggles.

## `sources/desktop/plasma-workspace/libtaskmanager/waylandtasksmodel.cpp`
- **Purpose:** Full Wayland window tasks backend: window discovery, role mapping, state updates, task actions, transient handling, stacking order, and drag mime encoding.
- **Important symbols/config:** `PlasmaWindow`, `PlasmaWindowManagement`, `PlasmaStackingOrder`, `Private` caches (`appDataCache`, `lastActivated`, transients maps), role-heavy `data()`, request* action methods, `winIdFromMimeData()` helpers.
- **Dependencies/integration:** Uses plasma window-management Wayland protocol v20, `VirtualDesktopInfo`, `tasktools`, `KSycoca` invalidation, `QtConcurrent` for async icon deserialization, optional Qt Quick coupling for minimize geometry publication.
- **Risks/study notes:** Large signal surface and cache invalidation paths are bug-prone; transient leader migration and demanding-attention propagation need careful regression tests; FIXME notes indicate parity gaps vs X11 (skip pager, some activation/desktop semantics).

## `sources/desktop/plasma-workspace/libtaskmanager/waylandtasksmodel.h`
- **Purpose:** Public interface for Wayland window task model and supported window control actions.
- **Important symbols/config:** Declares full `AbstractWindowTasksModel` action overrides and static mime-data extraction helpers.
- **Dependencies/integration:** Backend selected by `WindowTasksModel` when running on Wayland.
- **Risks/study notes:** Header documents known TODO/FIXME parity gaps; callers should not assume X11-identical behavior.

## `sources/desktop/plasma-workspace/libtaskmanager/windowtasksmodel.cpp`
- **Purpose:** Platform-switching proxy that instantiates exactly one shared source window model (`WaylandTasksModel` or `XWindowTasksModel`) across all `WindowTasksModel` instances.
- **Important symbols/config:** Static `instanceCount` and static `sourceTasksModel`; `initSourceTasksModel()` checks `KWindowSystem::isPlatform*()`.
- **Dependencies/integration:** Simple `QIdentityProxyModel` wrapper implementing `AbstractTasksProxyModelIface` mapping.
- **Risks/study notes:** Global shared model lifetime tied to instance count; unusual ownership model can surprise tests/multi-instance consumers.

## `sources/desktop/plasma-workspace/libtaskmanager/windowtasksmodel.h`
- **Purpose:** Public platform-agnostic window tasks proxy declaration.
- **Important symbols/config:** Exposes role names and interface index mapping.
- **Dependencies/integration:** Entry point for consumers that should not care about X11 vs Wayland backend.
- **Risks/study notes:** Thin API; backend behavior differences still surface through roles/actions.

## `sources/desktop/plasma-workspace/libtaskmanager/xstartuptasksmodel.cpp`
- **Purpose:** X11 startup notification model built on `KStartupInfo`, exposing startup entries until removed/timeout.
- **Important symbols/config:** Watches `klaunchrc`; toggles `KStartupInfo` based on `FeedbackStyle.TaskbarButton`; uses configured timeout; deduplicates by appId+bin; delayed removal (500ms grace) to overlap with appearing windows.
- **Dependencies/integration:** KDE X11 startup infra (`KStartupInfo`, `KDirWatch`, `KApplicationTrader`, `KService`); participates in startup/window reconciliation in higher-level models.
- **Risks/study notes:** Heuristic launcher URL mapping from startup metadata may misresolve; grace-delay is race mitigation and may still fail under unusual startup timing.

## `sources/desktop/plasma-workspace/libtaskmanager/xstartuptasksmodel.h`
- **Purpose:** Declares X11 startup tasks model.
- **Important symbols/config:** Simple `data()`/`rowCount()` overrides and pimpl.
- **Dependencies/integration:** X11 counterpart to `WaylandStartupTasksModel`.
- **Risks/study notes:** Behavior entirely backend-driven; no extra safeguards at interface level.

## `sources/desktop/plasma-workspace/libtaskmanager/xwindowsystemeventbatcher.cpp`
- **Purpose:** Batches high-frequency X11 window change events for cacheable properties before emitting, reducing update storms.
- **Important symbols/config:** `BATCH_TIME=10ms`; cachable masks `NET::WMName|WMVisibleName|WMIcon` and `NET::WM2UserTime`; timer-driven flush.
- **Dependencies/integration:** Wraps `KX11Extras` signals and is consumed by `XWindowTasksModel`.
- **Risks/study notes:** Batching trades latency for reduced churn; must preserve correctness when non-cacheable changes arrive while cache exists (code merges pending cached bits for same window).

## `sources/desktop/plasma-workspace/libtaskmanager/xwindowsystemeventbatcher.h`
- **Purpose:** Relay/batcher class declaration for X11 window events.
- **Important symbols/config:** Emits `windowAdded/Removed/Changed`; internal `QHash<WId, AllProps>` cache and timer override.
- **Dependencies/integration:** Utility component for X11 task model event smoothing.
- **Risks/study notes:** Timer-based batching assumes main-thread event loop health; prolonged blockage could delay UI state updates.

## `sources/desktop/plasma-workspace/libtaskmanager/xwindowtasksmodel.cpp`
- **Purpose:** Full X11 window tasks backend: window inventory, role data derivation, window control requests, transient handling, app metadata mapping, and DnD MIME IDs.
- **Important symbols/config:** Cached `KWindowInfo`, `AppData`, delegate geometries, fallback icon tracking; transient maps; `windowChanged()` role invalidation matrix; many request* implementations using `KX11Extras`/`NETWinInfo`.
- **Dependencies/integration:** X11 stack (`KX11Extras`, `KWindowInfo`, NETWM, Xlib) + shared `tasktools`; uses `XWindowSystemEventBatcher` and `KSycoca` refresh path.
- **Risks/study notes:** High complexity in cache invalidation and transient attention propagation; X11-specific unimplemented methods (`requestToggleNoBorder`, `requestToggleExcludeFromCapture`) are explicit no-ops; fallback icon query-string embedding can inflate launcher URLs.

## `sources/desktop/plasma-workspace/libtaskmanager/xwindowtasksmodel.h`
- **Purpose:** Public API for X11-specific window task model.
- **Important symbols/config:** Declares full action surface and static MIME parsers for single/multi window IDs.
- **Dependencies/integration:** Selected by `WindowTasksModel` on X11 platforms.
- **Risks/study notes:** Interface documents X11 semantics (single desktop or all, transient activation rules); consumers need to tolerate behavior differences from Wayland implementation.

