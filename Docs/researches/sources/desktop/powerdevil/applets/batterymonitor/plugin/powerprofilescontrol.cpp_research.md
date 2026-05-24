# Research: sources/desktop/powerdevil/applets/batterymonitor/plugin/powerprofilescontrol.cpp

Source group: `group-013211-b827a82e4b88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/applets/batterymonitor/plugin/CMakeLists.txt`
- **Purpose:** Builds the battery monitor QML plugin module `org.kde.plasma.private.batterymonitor`.
- **Key build symbols:** `ecm_add_qml_module(...)`, `ecm_finalize_qml_module(...)`, logging category via `ecm_qt_declare_logging_category` with category `org.kde.applets.batterymonitor`.
- **Sources wired in:** `powerprofilescontrol`, `inhibitioncontrol`, `applicationdata_p`, `inhibitmonitor_p`.
- **Dependencies:** `Qt::Core`, `Qt::DBus`, `Qt::Qml`, `Qt::Gui`, `KF6::Service`, `KF6::I18n`.
- **Integration role:** Declares this plugin as the composition point for applet-side power profile + inhibition control exposed to QML.
- **Risk/study note:** Private `_p` files are still compiled into the public plugin surface; ABI/API boundaries are mostly convention-based here.

## FILE: `sources/desktop/powerdevil/applets/batterymonitor/plugin/applicationdata_p.cpp`
- **Purpose:** Resolves app IDs into display-friendly app name/icon and caches results.
- **Important symbols:** `ApplicationData::populateApplicationData`, static cache `m_applicationInfo`.
- **Resolution strategy:**  
  1) cache hit by raw `name`;  
  2) `KService::serviceByStorageId(name + ".desktop")`;  
  3) fallback to raw name + path-tail icon guess (validated by `QIcon::hasThemeIcon`).
- **Dependencies:** `KService` (desktop metadata lookup), `QIcon` (theme icon presence).
- **Integration role:** Shared enrichment helper for both inhibition lists and profile-hold lists.
- **Risk/study note:** Cache never evicted; if desktop entries/theme icons change during session, stale name/icon data can persist.

## FILE: `sources/desktop/powerdevil/applets/batterymonitor/plugin/applicationdata_p.h`
- **Purpose:** Lightweight helper class declaration for app metadata enrichment.
- **Important symbols:** `populateApplicationData(...)`; static `QHash<QString, QPair<QString, QString>> m_applicationInfo`.
- **Dependencies:** Qt containers/types only.
- **Integration role:** Utility dependency injected as member in higher-level controllers.
- **Risk/study note:** API uses output pointers; callers must pass valid `QString*` (non-null expectation is implicit, not enforced).

## FILE: `sources/desktop/powerdevil/applets/batterymonitor/plugin/inhibitioncontrol.cpp`
- **Purpose:** Tracks and controls power-management inhibitions via D-Bus (PowerDevil + freedesktop interfaces), and exposes state to QML properties.
- **Important symbols/config:**  
  - Services: `org.kde.Solid.PowerManagement`, `org.freedesktop.PowerManagement`  
  - Policy agent path/interface constants  
  - D-Bus marshalling operators for `PolicyAgentInhibition`  
  - `checkInhibitions()` + `updatedInhibitions(...)` pipeline.
- **Dependencies:** Qt D-Bus stack, `InhibitMonitor`, `ApplicationData`, logging category.
- **Integration role:** Main applet-side adapter from backend inhibition signals/properties to `Q_OBJECT_BINDABLE_PROPERTY` state consumed by UI.
- **Behavior highlights:** Watches service register/unregister, subscribes to change signals, async-fetches lid/action and inhibition data, filters irrelevant inhibitions (`plasmashell`, non-`block`, non-`sleep/idle`), enriches app metadata.
- **Risk/study notes:**  
  - `setInhibitionAllowed(...)` fire-and-forget: result is not inspected.  
  - Signal/slot name typo style (`onisManuallyInhibitedErrorChanged`) is consistent internally but fragile for maintenance/search.  
  - Manual reset on service loss is explicit; good for stale-state prevention.

## FILE: `sources/desktop/powerdevil/applets/batterymonitor/plugin/inhibitioncontrol.h`
- **Purpose:** Declares D-Bus inhibition data model and QML-exposed control object.
- **Important symbols:**  
  - `PolicyAgentInhibition` struct + flags  
  - `RequestedInhibition` `Q_GADGET` with QML properties  
  - `InhibitionControl` `QML_ELEMENT` with bindable properties and invokables (`inhibit`, `uninhibit`, `setInhibitionAllowed`).
- **Dependencies:** Qt property/bindable system, QML registration, `ApplicationData`.
- **Integration role:** Defines applet-facing contract for inhibition UI and actions.
- **Risk/study note:** `RequestedInhibition` fields are plain members; validity relies on producer-side filtering/transformation logic in `.cpp`.

## FILE: `sources/desktop/powerdevil/applets/batterymonitor/plugin/inhibitmonitor_p.cpp`
- **Purpose:** Singleton that performs manual inhibit/uninhibit operations and tracks inhibition cookies.
- **Important symbols:** `InhibitMonitor::self()`, sleep/screen suppression begin/stop methods, cookie members (`m_sleepInhibitionCookie`, `m_lockInhibitionCookie`).
- **Dependencies:** Qt D-Bus, `QGuiApplication::desktopFileName()` for inhibitor identity.
- **Integration role:** Operational backend used by `InhibitionControl` for user-triggered manual inhibition.
- **Behavior highlights:** Requests inhibitors on `org.freedesktop.PowerManagement.Inhibit` and `org.freedesktop.ScreenSaver`; optionally notifies Plasma OSD when non-silent.
- **Risk/study notes:**  
  - Error signal semantics are asymmetric (`false` emitted on begin failure, `true` on stop failure), which can confuse consumers.  
  - Destructor performs cleanup calls; good safety, but async DBus teardown timing at shutdown may be race-prone in edge cases.

## FILE: `sources/desktop/powerdevil/applets/batterymonitor/plugin/inhibitmonitor_p.h`
- **Purpose:** Declares singleton inhibit monitor API/signals for manual inhibition state.
- **Important symbols:** `inhibit(...)`, `uninhibit(...)`, `getInhibit()`, signals `isManuallyInhibitedChanged`, `isManuallyInhibitedChangeError`.
- **Dependencies:** Qt object model, `std::optional<uint>` cookie storage.
- **Integration role:** Private stateful service object beneath `InhibitionControl`.
- **Risk/study note:** Singleton lifetime is process-global; tests/multi-instance scenarios must account for shared persistent state.

## FILE: `sources/desktop/powerdevil/applets/batterymonitor/plugin/powerprofilescontrol.cpp`
- **Purpose:** Manages power profile availability/state/actions and exposes them to QML via bindable properties.
- **Important symbols/config:**  
  - Services watched: `org.kde.Solid.PowerManagement` (session bus), `org.freedesktop.UPower.PowerProfiles` (system bus)  
  - Fetch/update slots for profiles, current/configured profile, inhibition/degradation reasons, holds  
  - `setProfile(...)` + OSD notification path.
- **Dependencies:** Qt D-Bus, `QDBusServiceWatcher`, `QStandardPaths` (TLP detection), `ApplicationData`.
- **Integration role:** Applet bridge from PowerDevil/UPower profile APIs to UI state + user actions.
- **Risk/study notes (high-value):**  
  - **Bug candidate:** inhibition-reason fetch lambda declares `QDBusReply<QString> reply;` without assigning `*watcher`, so it will always look invalid.  
  - **Bug candidate:** `degradedReasonCall` is created with `asyncCall(inhibitionReason)` instead of `asyncCall(degradedReason)`.  
  - Unregister path clears most state but keeps TLP flag intentionally sticky (documented in code comment).  
  - `profileHolds` transformation rewrites keys (`Name/Icon/Reason/Profile`) and may drop unknown hold fields by design.

## FILE: `sources/desktop/powerdevil/applets/batterymonitor/plugin/powerprofilescontrol.h`
- **Purpose:** Declares QML-exposed power profile controller object and bindable property contract.
- **Important symbols:** `PowerProfilesControl` `QML_ELEMENT`, properties for daemon presence/profiles/current/configured/errors/reasons/holds/TLP presence, invokable `setProfile(...)`.
- **Dependencies:** Qt bindable properties, QML registration, `ApplicationData`.
- **Integration role:** Public interface consumed by the battery monitor applet UI for profile UX.
- **Risk/study note:** Header uses parameter names like `reason` in `setProfile`/`showPowerProfileOsd` while semantics are profile IDs; harmless but can mislead readers/tools during maintenance.

