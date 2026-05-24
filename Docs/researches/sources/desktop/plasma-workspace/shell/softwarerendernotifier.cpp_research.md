# Research: sources/desktop/plasma-workspace/shell/softwarerendernotifier.cpp

Source group: `group-013135-d76f4b1d1e41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/shell/shellcorona.cpp`
- **Purpose**
  - Main runtime controller for Plasma shell UI lifecycle: load/unload layouts, manage desktop/panel views per screen/activity, expose DBus shell operations, and coordinate input/focus/edit mode behavior.
- **Important symbols/configuration**
  - `ShellCorona` methods define most shell behavior: `init()`, `load()`, `unload()`, `loadDefaultLayout()`, `createWaitingPanels()`, `setScreenForContainment()`, `activateLauncherMenu()`, `setWallpaper()`, `evaluateScript()`.
  - Layout serialization/export via `dumpCurrentLayoutJS()` + `dumpconfigGroupJS()`.
  - Config touchpoints: `plasmarc`, `plasma-<shell>-appletsrc`, look-and-feel defaults, `plasmashellrc`.
  - Timers: `m_appConfigSyncTimer` (deferred config sync), `m_waitingPanelsTimer` (deferred panel instantiation).
  - Conditional compilation gates: `USE_SCRIPTING`, `HAVE_X11`; runtime Wayland path in `setupWaylandIntegration()`.
- **Dependencies**
  - Qt (QML/Quick, DBus, windowing), KDE Frameworks (`KConfig`, `KPackage`, `KGlobalAccel`, `KWindowSystem`, `KSycoca`, etc.), Plasma libs (`Plasma::Corona`, applets/containments), KActivities, KWayland client APIs.
  - Local shell components: `DesktopView`, `PanelView`, `ScreenPool`, `StrutManager`, `ShellContainmentConfig`, scripting engine.
- **Integration role**
  - Central orchestrator between persistent config, activity state, screen topology, and actual UI windows.
  - Provides DBus interfaces (`/PlasmaShell`, color/wallpaper/script/control actions) consumed by external tools/components.
  - Delegates strut/available-geometry calculation to `StrutManager` while retaining internal baseline geometry methods (`_availableScreenRect/_Region`).
- **Risks / fragile areas**
  - Heavy async/event-driven flow (DBus replies, timers, screen reorder, activity daemon startup) can cause ordering bugs.
  - Frequent manual object lifetime handling (`destroy()`, `deleteLater()`, moved containers) is sensitive to use-after-free; code has explicit workarounds for known Qt bugs.
  - Runtime scripting (`evaluateScript`, layout/update scripts) is powerful but can mutate shell state unpredictably.
  - Screen/activity remapping logic is complex; corruption or inconsistent `lastScreen` can still produce edge cases.
- **Study notes**
  - Read in this order: `init()` → `load()` → `createContainmentForActivity()`/`addOutput()`/`createWaitingPanels()` → screen-change handlers.
  - Track two parallel maps carefully: `m_desktopViewForScreen` vs `m_panelViews`.
  - Distinguish geometry APIs: internal (`_available*`) vs strut-filtered public (`available*`) vs strict variant including autohide.

## FILE: `sources/desktop/plasma-workspace/shell/shellcorona.h`
- **Purpose**
  - Public/protected interface and state model for `ShellCorona`, including Qt properties/signals/slots and DBus-exposed methods.
- **Important symbols/configuration**
  - Qt properties: `shell`, `numScreens`, `panelBeingConfigured`.
  - DBus interface declaration: `org.kde.PlasmaShell` via `Q_CLASSINFO`.
  - Core API groups: screen/region queries, panel operations, activity/shell switching, wallpaper/script DBus methods, containment screenshot methods.
  - Internal state stores: screen/view maps, pending screen changes, waiting panels, activity plugin mapping, look-and-feel/default config groups.
- **Dependencies**
  - Inherits `Plasma::Corona` and `QDBusContext`; depends on `ScreenPool`, `DesktopView`, `PanelView`, `StrutManager`, `KActivities::Controller`, KWayland plasma window management.
- **Integration role**
  - Contract layer used by QML, DBus clients, tests (`friend class ShellTest`), and sibling shell components.
- **Risks / design pressure**
  - Very broad class surface (UI orchestration + DBus + config + activity + screen topology), making regressions easier when changing unrelated paths.
  - Many mutable containers/pointers require invariant discipline.
- **Study notes**
  - Use this header as map of responsibilities; then jump to corresponding cpp methods for behavior.
  - Pay attention to which functions are `Q_INVOKABLE`/slot (external entry points).

## FILE: `sources/desktop/plasma-workspace/shell/softwarerendernotifier.cpp`
- **Purpose**
  - Shows a status notifier warning when Qt Quick falls back to software rendering.
- **Important symbols/configuration**
  - `notifyIfRelevant()` gates creation on `QQuickWindow::sceneGraphBackend() == "software"`.
  - Persisted opt-out in config group `softwarerenderer`, key `neverShow`.
  - Activation opens `kcmshell6 qtquicksettings`; context action sets `neverShow=true`.
- **Dependencies**
  - Qt Quick/windowing/process/menu and KDE SNI/config/localization.
- **Integration role**
  - User-facing diagnostics path for degraded rendering, likely called during shell startup.
- **Risks**
  - Assumes backend string check is sufficient; backend naming changes could bypass notification.
  - Uses detached process launch; failures aren’t surfaced to user.
- **Study notes**
  - Self-managed lifecycle: object is heap-allocated and deletes itself on “Never show again”.

## FILE: `sources/desktop/plasma-workspace/shell/softwarerendernotifier.h`
- **Purpose**
  - Minimal API for the software-render warning component.
- **Important symbols**
  - `static void notifyIfRelevant();` is the only public entry.
  - Constructor/destructor private to enforce self-managed pattern.
- **Integration role**
  - Keeps caller API trivial while encapsulating SNI setup details.
- **Risk/study note**
  - Private lifetime model means callers must not expect handle/control after triggering.

## FILE: `sources/desktop/plasma-workspace/shell/strutmanager.cpp`
- **Purpose**
  - Aggregates external per-screen available-geometry constraints (“struts”) from DBus services and combines them with shell’s own panel-reserved geometry.
- **Important symbols/configuration**
  - Registers DBus object `/StrutManager` (`ExportAllSlots`) and DBus metatype `QList<QRect>`.
  - `availableScreenRect/Region()` intersects shell baseline with each registered service’s constraints.
  - `setAvailableScreenRect/Region()` records constraints keyed by `(service, screenId)` and emits changed signals.
  - `QDBusServiceWatcher` removes stale constraints on service disappearance.
- **Dependencies**
  - `ShellCorona` for baseline geometry + signal emission; `ScreenPool` for name→id mapping; Qt DBus watcher/interfaces.
- **Integration role**
  - External extension point: other services can reserve or limit usable desktop area without directly editing shell internals.
- **Risks**
  - Trust boundary: any registered DBus service can constrain geometry; incorrect constraints can shrink usable space unexpectedly.
  - Intersection semantics mean one bad rect/region can over-constrain.
- **Study notes**
  - Understand two data stores separately: `m_availableScreenRects` and `m_availableScreenRegions`; both are intersected independently by corresponding getters.

## FILE: `sources/desktop/plasma-workspace/shell/strutmanager.h`
- **Purpose**
  - Interface for DBus strut management and geometry query helpers.
- **Important symbols**
  - DBus interface name: `org.kde.PlasmaShell.StrutManager`.
  - Public query APIs (`availableScreenRect/Region`) and DBus slots for setting constraints.
  - Internal maps keyed by service name then screen id.
- **Integration role**
  - Declares IPC-facing contract consumed by external services and used by `ShellCorona`.
- **Risk/study note**
  - `QHash<const QString, ...>` key type is unusual style; behavior is still value-based but worth tracking if refactoring.

## FILE: `sources/desktop/plasma-workspace/shell/userfeedback.cpp`
- **Purpose**
  - Configures KDE telemetry provider for plasmashell and adds shell-specific data source (`panelCount`).
- **Important symbols/configuration**
  - `PanelCountSource` (`KUserFeedback::AbstractDataSource`) reports `corona->panelCount()`.
  - `UserFeedback` sets product id `org.kde.plasmashell`, server `https://telemetry.kde.org/`, submission interval, encouragement timing.
  - Telemetry mode loaded from `PlasmaUserFeedback` config: `[Global] FeedbackLevel`.
- **Dependencies**
  - `KUserFeedback` sources/provider, `KSharedConfig`, localization, `ShellCorona`.
- **Integration role**
  - Central telemetry bootstrap for shell runtime and user-consent-driven data submission.
- **Risks**
  - Telemetry behavior depends on config correctness; misconfigured levels could under/over-report.
  - Custom metric is small, but provider setup is global and sensitive.
- **Study notes**
  - `describeDataSources()` is useful for auditing exactly what gets collected.

## FILE: `sources/desktop/plasma-workspace/shell/userfeedback.h`
- **Purpose**
  - Thin wrapper class around `KUserFeedback::Provider`.
- **Important symbols**
  - Constructor requires `ShellCorona*` (for panel-count source wiring).
  - `describeDataSources()` exposes provider’s source description text.
- **Integration role**
  - Encapsulates telemetry setup from the rest of shell startup code.
- **Risk/study note**
  - Minimal surface; primary behavior is in cpp/provider configuration.

