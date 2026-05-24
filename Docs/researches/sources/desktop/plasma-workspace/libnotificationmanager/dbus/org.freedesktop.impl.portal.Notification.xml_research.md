# Research: sources/desktop/plasma-workspace/libnotificationmanager/dbus/org.freedesktop.impl.portal.Notification.xml

Source group: `group-012660-fabc6696df1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/libnotificationmanager/dbus/org.freedesktop.Notifications.xml`
- **Purpose:** D-Bus contract for the desktop notification server implementing `org.freedesktop.Notifications`, plus KDE-specific extensions.
- **Important symbols/config:**
  - Methods: `Notify`, `CloseNotification`, `GetCapabilities`, `GetServerInformation`.
  - Signals: `NotificationClosed`, `ActionInvoked`, non-standard `NotificationReplied`, `ActivationToken`.
  - Inhibition extension: `Inhibit`, `UnInhibit`, read-only `Inhibited` property.
  - Qt type annotations map `a{sv}` args to `QVariantMap`.
- **Dependencies:** Freedesktop notification spec semantics, D-Bus introspection format, QtDBus codegen/typing.
- **Integration role:** Core entrypoint for app notifications and user interaction callbacks; also exposes global notification inhibition state.
- **Risks:** Mix of standard and non-standard signals can cause client compatibility issues; inhibition behavior depends on consistent token lifecycle (`Inhibit`/`UnInhibit`).
- **Study notes:** Trace how `hints` keys are interpreted server-side and which capabilities are actually advertised at runtime.

---

### `sources/desktop/plasma-workspace/libnotificationmanager/dbus/org.freedesktop.impl.portal.Notification.xml`
- **Purpose:** Backend interface for XDG desktop portal notification handling (`org.freedesktop.impl.portal.Notification`).
- **Important symbols/config:**
  - Property: `version` (`u`).
  - Methods: `AddNotification(app_id, id, notification)`, `RemoveNotification(app_id, id)`.
  - Signal: `ActionInvoked(app_id, id, action, parameter)`.
  - Qt annotation: notification payload `a{sv}` as `QVariantMap`.
- **Dependencies:** xdg-desktop-portal backend expectations, D-Bus, QtDBus.
- **Integration role:** Bridges sandboxed/portal clients to Plasma notification backend using app-scoped IDs.
- **Risks:** ID namespace is string-based per `app_id`; poor uniqueness policy can overwrite/remove wrong notifications.
- **Study notes:** Verify expected `notification` dictionary schema and `parameter` (`av`) action argument conventions in portal implementation.

---

### `sources/desktop/plasma-workspace/libnotificationmanager/dbus/org.kde.JobViewServer.xml`
- **Purpose:** Legacy/earlier job-tracker server API to create per-job view objects.
- **Important symbols/config:**
  - Method: `requestView(appName, appIconName, capabilities) -> trackerPath`.
  - Capability bitfield: `0x0001` cancel, `0x0002` suspend/resume.
- **Dependencies:** D-Bus object-path lifecycle for returned `trackerPath`.
- **Integration role:** Lets apps register long-running jobs for UI tracking/progress display.
- **Risks:** Human-readable app identity fields (`appName`, `appIconName`) are weaker than desktop-entry IDs for stable attribution.
- **Study notes:** Compare callers using this interface vs V2 to understand migration status.

---

### `sources/desktop/plasma-workspace/libnotificationmanager/dbus/org.kde.JobViewServerV2.xml`
- **Purpose:** Revised job-view server API with stronger app identity and extensibility.
- **Important symbols/config:**
  - Method: `requestView(desktopEntry, capabilities, hints) -> trackerPath`.
  - `desktopEntry` replaces free-form app name/icon.
  - `hints` (`a{sv}` with `QVariantMap`) adds forward-compatible metadata channel.
- **Dependencies:** Desktop entry naming conventions, QtDBus type mapping.
- **Integration role:** Preferred registration path for modern job clients; supplies richer metadata without interface churn.
- **Risks:** `hints` keys are untyped/loosely specified, so producer-consumer drift is possible.
- **Study notes:** Catalog currently recognized hint keys in implementation to document de facto schema.

---

### `sources/desktop/plasma-workspace/libnotificationmanager/dbus/org.kde.JobViewV2.xml`
- **Purpose:** Per-job control/update interface (state pushes from app to server, control signals back to app).
- **Important symbols/config:**
  - Update methods: `setTotalAmount`, `setProcessedAmount`, `setPercent`, `setSpeed`, `setInfoMessage`, `setDestUrl`, `setError`.
  - Lifecycle/control: `terminate(errorMessage)`, `setSuspended`.
  - Structured field API: `setDescriptionField(number, name, value) -> res`, `clearDescriptionField(number)`.
  - Signals to app: `suspendRequested`, `resumeRequested`, `cancelRequested`.
  - Many methods are `NoReply` (fire-and-forget).
- **Dependencies:** Shared unit strings and field-number conventions between client/server.
- **Integration role:** Main streaming channel for job progress and user-requested control actions.
- **Risks:** `NoReply` reduces backpressure/error visibility; out-of-order or conflicting updates can desync UI.
- **Study notes:** Identify accepted `unit` values and `destUrl` variant type expectations in concrete implementations.

---

### `sources/desktop/plasma-workspace/libnotificationmanager/dbus/org.kde.JobViewV3.xml`
- **Purpose:** Newer consolidated job-view protocol reducing method surface and moving to property-map updates.
- **Important symbols/config:**
  - `terminate(errorCode, errorMessage, hints)` with `QVariantMap` hints.
  - `update(properties)` (`a{sv}`/`QVariantMap`) replaces many V2 setters.
  - Signals: `updateRequested`, `suspendRequested`, `resumeRequested`, `cancelRequested`.
  - Embedded TODO comments indicate still-evolving semantics.
- **Dependencies:** Shared property-key schema for `update(properties)`.
- **Integration role:** Versioned evolution path toward extensible, batched job-state updates.
- **Risks:** Underspecified property invalidation/removal semantics (noted in TODO) may cause stale UI fields; mixed V2/V3 ecosystem complexity.
- **Study notes:** Build a key-by-key mapping from V2 methods to V3 `properties` entries for migration clarity.

---

### `sources/desktop/plasma-workspace/libnotificationmanager/dbus/org.kde.kuiserver.xml`
- **Purpose:** KUI server coordination interface for job-contact registration and tracker requirement signaling.
- **Important symbols/config:**
  - Methods: `registerService(service, objectPath)`, `emitJobUrlsChanged`, `requiresJobTracker()`, `registeredJobContacts()`.
  - Signals: `jobUrlsChanged(as)` with Qt `QList<QString>` annotation, `requiresJobTrackerChanged(b)`.
- **Dependencies:** External job-contact services exposing expected object paths.
- **Integration role:** Coordination/observer layer around job tracker participants and URL-related state changes.
- **Risks:** String-typed `objectPath` (not DBus `o`) weakens interface validation; manual `emitJobUrlsChanged` can drift from actual state if not synchronized.
- **Study notes:** Check who consumes `registeredJobContacts` and how contacts are pruned on service disappearance.

---

### `sources/desktop/plasma-workspace/libnotificationmanager/dbus/org.kde.notificationmanager.xml`
- **Purpose:** Minimal NotificationManager control interface for watcher registration and action dispatch.
- **Important symbols/config:**
  - Methods: `RegisterWatcher`, `UnRegisterWatcher`, `InvokeAction(id, action_key)`.
- **Dependencies:** Notification ID space from `org.freedesktop.Notifications` and action-key conventions.
- **Integration role:** Internal/adjacent control plane: watchers subscribe/unsubscribe; actions can be invoked programmatically.
- **Risks:** Register/unregister methods have no explicit args/returns in XML, so caller identity/lifetime likely implicit (bus name); misuse could leave stale watcher state.
- **Study notes:** Inspect implementation to confirm watcher scoping (unique bus name vs object path) and authorization checks around `InvokeAction`.

