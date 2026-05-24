# Research: sources/desktop/plasma-workspace/libnotificationmanager/watchednotificationsmodel.cpp

Source group: `group-012658-dcbb3726e72b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/libnotificationmanager/portal_p.cpp`
- **Purpose:** Implements the xdg-desktop-portal notification bridge (`org.freedesktop.impl.portal.desktop.plasmanotify`) and translates portal notifications into internal `Notification` objects/signals.
- **Important symbols/config:** `Portal::init()`, `portalIdMask()` (high-bit tagging for portal IDs), `m_idMap` (`uint -> {appId, portalNotificationId}`), DBus methods `AddNotification`/`RemoveNotification`, signal `ActionInvoked`.
- **Dependencies:** Qt DBus (`QDBusConnection`, `QDBusMessage`), KDE activation helpers (`KWaylandExtras`, `KStartupInfo`, `KWindowSystem`), `Notification::processPortalProperties`, `Server::inhibited()`.
- **Integration role:** Feeds `PortalNotificationsModel` via `notificationAdded/replaced/removed`; also forwards user actions back to app DBus (`org.freedesktop.Application.ActivateAction`) or portal signal path.
- **Risks:** ID-space management depends on high-bit mask assumptions; TODOs around portal v1/v2 markup/body behavior; missing watcher/auth enforcement; action invoke on stale IDs logs warning but silently drops.
- **Study notes:** Action path normalization (`.`->`/`, `-`->`_`) and platform-specific activation token payload are key to debugging app activation issues.

### `sources/desktop/plasma-workspace/libnotificationmanager/portal_p.h`
- **Purpose:** Declares hidden `Portal` singleton and portal-notification identity type.
- **Important symbols/config:** `PortalNotificationId` equality via `std::tie`; DBus `version` property; API surface for add/remove/invoke and internal removal by numeric ID.
- **Dependencies:** `QObject`, `QDBusContext`, `QHash`, `Notification`.
- **Integration role:** Contract between DBus adaptor layer and portal notifications model.
- **Risks:** Singleton lifetime is app-global; `version()` currently fixed at `1`, so future portal protocol expansion must preserve behavior.

### `sources/desktop/plasma-workspace/libnotificationmanager/portalnotificationsmodel.cpp`
- **Purpose:** Model wrapper for portal-origin notifications, wiring portal events into `AbstractNotificationsModel`.
- **Important symbols/config:** `create()` weak-singleton factory; overrides `expire`, `close`, `invokeDefaultAction`, `invokeAction`, `reply`, `configure`.
- **Dependencies:** `Portal::self()`, `Server::CloseReason`, private `Notification` internals (`notification.d->...`).
- **Integration role:** UI/model-side operations route back through `Portal::invokeAction` and keep removal reason semantics aligned with server model.
- **Risks:** Uses private notification internals; several TODOs for portal v2 semantics (`reply-with-text`, configure purpose); missing action/row checks only warn and return.

### `sources/desktop/plasma-workspace/libnotificationmanager/portalnotificationsmodel.h`
- **Purpose:** Declares portal-specific notifications model API.
- **Important symbols/config:** `Ptr` shared ownership, `create()`, method overrides for lifecycle/action APIs, overload exposure with `using AbstractNotificationsModel::configure`.
- **Dependencies:** `AbstractNotificationsModel`.
- **Integration role:** Public model type consumable by UI/QML-side logic needing portal stream behavior.
- **Risks:** Constructor private + singleton-like factory may complicate tests/multi-instance expectations.

### `sources/desktop/plasma-workspace/libnotificationmanager/server.cpp`
- **Purpose:** Public facade for the freedesktop notification server and inhibition state.
- **Important symbols/config:** `Server::self()` singleton, `init()`, `invokeAction()` (Wayland token vs X11 startup-id), inhibition query/manipulation, `closeNotification`.
- **Dependencies:** `ServerPrivate`, `KWaylandExtras`, `KStartupInfo`, `KWindowSystem`, Qt/QML singleton registration.
- **Integration role:** Exposes signals/properties to QML and delegates DBus protocol details to `ServerPrivate`.
- **Risks:** Asynchronous token path can delay action emission; behavior-dependent close logic requires callers to pass correct `InvokeBehavior`.

### `sources/desktop/plasma-workspace/libnotificationmanager/server.h`
- **Purpose:** Public API contract for notification server, DBus ownership state, inhibition state, and notification action/reply lifecycle.
- **Important symbols/config:** QML singleton/object properties (`valid`, `currentOwner`, `inhibited`), `CloseReason` enum, signal surface for add/replace/remove/inhibition changes.
- **Dependencies:** `Notification`, `Notifications`, `ServerInfo`, `QQmlEngine`.
- **Integration role:** Primary interface consumed by higher-level models/settings/UI.
- **Risks:** API notes indicate some manual state responsibilities (`setInhibited` is caller-managed), so misuse can desync advertised inhibition from actual policy.

### `sources/desktop/plasma-workspace/libnotificationmanager/server_p.cpp`
- **Purpose:** Core DBus implementation for `org.freedesktop.Notifications` plus KDE extensions (watchers, inhibitions, broadcasts, reply signal).
- **Important symbols/config:** `Notify`, `CloseNotification`, `Inhibit/UnInhibit`, `RegisterWatcher`, `GetCapabilities`, duplicate-spam suppression window (<1000ms), master-mode registration policy via `Utils::isDBusMaster()`.
- **Dependencies:** DBus adaptors (`NotificationsAdaptor`, `NotificationManagerAdaptor`), `Portal` ID mask interaction, `Utils` PID resolution helpers, `KService`, `KConfig`, `KUser`.
- **Integration role:** Turns wire-level DBus calls into internal `Notification` lifecycle signals and tracks external inhibitions/services.
- **Risks:** Multiple heuristics for app identity (desktop entry/process name) can misattribute; duplicate suppression may drop legitimate rapid events; watcher and ownership-loss disconnect logic must stay in sync (explicit code comment warns this).

### `sources/desktop/plasma-workspace/libnotificationmanager/server_p.h`
- **Purpose:** Private server declaration, DBus-exposed methods/signals, and state containers.
- **Important symbols/config:** `Inhibition` struct, DBus property `Inhibited`, state maps (`m_externalInhibitions`, `m_inhibitionServices`), notification ID/cookie counters.
- **Dependencies:** `QDBusContext`, `Notification`, `Notifications`, `QDBusServiceWatcher`.
- **Integration role:** Backend state machine for public `Server`.
- **Risks:** Manual state consistency across multiple hashes/watchers; requires careful lifecycle handling when services disappear.

### `sources/desktop/plasma-workspace/libnotificationmanager/serverinfo.cpp`
- **Purpose:** Tracks current notification server availability and metadata (vendor/name/version/spec) by querying DBus.
- **Important symbols/config:** `ServerInfo::Private::updateServerInformation()`, `Status` transitions (`NotRunning`, `Unknown`, `Running`), owner-change watcher.
- **Dependencies:** `ServerPrivate::notificationServiceName()`, async DBus call watcher (`QDBusPendingCallWatcher`).
- **Integration role:** Supports UI/error flows when notification service ownership is missing or nonfunctional.
- **Risks:** Errors on `GetServerInformation` force `Unknown` even when service exists; async updates can briefly expose stale data.

### `sources/desktop/plasma-workspace/libnotificationmanager/serverinfo.h`
- **Purpose:** Public QObject/QML type for notification server metadata/state.
- **Important symbols/config:** `Status` enum, read-only Q_PROPERTIES, change signals.
- **Dependencies:** Qt object model, export macros.
- **Integration role:** Consumed through `Server::currentOwner` to present diagnostics/service identity.
- **Risks:** Read-only by design; callers must reactively consume signal updates.

### `sources/desktop/plasma-workspace/libnotificationmanager/settings.cpp`
- **Purpose:** Central settings/state manager for notification behavior, DND policies, app/service-specific behavior, and live config syncing.
- **Important symbols/config:** `Private::groupBehavior/setGroupBehavior`, config groups `Services`/`Applications`, `live` mode via `KConfigWatcher`, tracker wiring (`FullscreenTracker`, `MirroredScreensTracker`), dirty tracking.
- **Dependencies:** `KSharedConfig`, `KConfigWatcher`, `KService`, `Server`, generated settings classes (`DoNotDisturbSettings`, `NotificationSettings`, `JobSettings`, `BadgeSettings`).
- **Integration role:** Bridges persistent `plasmanotifyrc` data to runtime QML properties/signals and inhibition state from `Server`.
- **Risks:** Live reload toggles trackers dynamically; edge cases if trackers change while UI assumes persistent object presence. Dirty state is manual and can diverge if writes happen outside this class.

### `sources/desktop/plasma-workspace/libnotificationmanager/settings.h`
- **Purpose:** Public QML-facing API for notification preferences and DND-related runtime state.
- **Important symbols/config:** Large Q_PROPERTY surface (popup behavior, blacklists/whitelists, inhibition controls, mirrored/fullscreen/sound state, live/dirty), behavior flags enum.
- **Dependencies:** `KSharedConfig`, Qt/QML registration, `QDateTime`.
- **Integration role:** Main configuration interface used by settings UI and potentially apps adapting to user notification policy.
- **Risks:** Mixed persistent config and runtime-derived fields in one API may confuse consumers; some setters intentionally refuse forcing true states (mirrored/fullscreen) and only allow temporary revocation semantics.

### `sources/desktop/plasma-workspace/libnotificationmanager/utils.cpp`
- **Purpose:** Shared utility helpers for role-name generation, process/app identity lookup, proxy index mapping, and DBus master detection.
- **Important symbols/config:** `roleNames()` meta-enum transformation, `desktopEntryFromPid()` flatpak/snap-style detection from `/proc`, `mapToModel()` including `QConcatenateTablesProxyModel` special-case, `isDBusMaster()` app property `_plasma_dbus_master`.
- **Dependencies:** Qt model/DBus/file APIs, `KProcessList`, C++ ranges.
- **Integration role:** Used by server code for attribution and by models for role and index handling.
- **Risks:** Linux `/proc` and environment parsing assumptions; desktop-entry extraction may fail silently and cascade to weaker identity heuristics.

### `sources/desktop/plasma-workspace/libnotificationmanager/utils_p.h`
- **Purpose:** Declarations for internal utility functions.
- **Important symbols/config:** `roleNames`, PID resolvers, `mapToModel`, `isDBusMaster`.
- **Dependencies:** Qt core/model types.
- **Integration role:** Internal shared header between server/model components.
- **Risks:** Private header use means ABI/API instability if consumed externally.

### `sources/desktop/plasma-workspace/libnotificationmanager/watchednotificationsmodel.cpp`
- **Purpose:** Implements an unstable watcher model that mirrors notifications by registering as a NotificationWatcher over DBus.
- **Important symbols/config:** Private DBus object at `/NotificationWatcher`, methods `Notify`/`CloseNotification`, registration/unregistration calls to `org.kde.NotificationManager`, `valid` flag.
- **Dependencies:** `OrgFreedesktopNotificationsInterface` (generated DBus interface), `AbstractNotificationsModel`, `Server::CloseReason`.
- **Integration role:** Observability/debug-style model receiving forwarded notifications from server watchers and emitting local model updates.
- **Risks:** Marked unstable API; uses `NoBlock` calls and minimal error handling; `invokeAction` re-registers DBus object and ignores behavior arg.

### `sources/desktop/plasma-workspace/libnotificationmanager/watchednotificationsmodel.h`
- **Purpose:** Public declaration of watcher model (explicitly unstable/no ABI guarantee).
- **Important symbols/config:** `valid` property and signal, Q_INVOKABLE lifecycle/action methods overriding abstract model.
- **Dependencies:** `AbstractNotificationsModel`, QML registration.
- **Integration role:** Optional consumer-facing hook for externally watched notifications.
- **Risks:** Stability warning is explicit; clients should treat as volatile and avoid strong compatibility assumptions.

