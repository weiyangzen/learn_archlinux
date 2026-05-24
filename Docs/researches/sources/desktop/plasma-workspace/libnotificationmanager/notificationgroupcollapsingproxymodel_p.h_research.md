# Research: sources/desktop/plasma-workspace/libnotificationmanager/notificationgroupcollapsingproxymodel_p.h

Source group: `group-012657-9142721f12d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/CMakeLists.txt
- **Purpose:** Builds `notificationmanager` shared library, DBus adaptors/interfaces, QML module, config headers, and install/export metadata.
- **Important symbols/config:** `HAVE_FLATPAK` feature toggle from `PkgConfig::Flatpak`; `notificationmanager_LIB_SRCS`; DBus adaptor generation (`qt_add_dbus_adaptor`); `kconfig_add_kcfg_files`; alias target `PW::LibNotificationManager`.
- **Dependencies:** Qt6 (`Core/Gui/Quick/DBus`), KF6 (`Config*`, `I18n`, `WindowSystem`, `ItemModels`, `Notifications`, `KIOFileWidgets`, `Screen`, `Service`), `Plasma::Plasma`, `PW::LibTaskManager`, `Canberra::Canberra`, optional Flatpak.
- **Integration role:** Central build graph for lib + headers + CMake package config + portal metadata (`plasmanotify.portal`) + notification defaults (`plasmanotifyrc`).
- **Risks:** Heavy generated-code surface (DBus/KConfig/QML) can break ABI/API if XML or kcfg changes are unsynchronized; conditional Flatpak support changes runtime search behavior.
- **Study notes:** Trace generated files in build dir (`*_adaptor.*`, kcfg headers, export header) when debugging linker/runtime mismatches.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/LibNotificationManagerConfig.cmake.in
- **Purpose:** Consumer package config template for downstream `find_package(LibNotificationManager)`.
- **Important symbols/config:** `find_dependency(Qt6Core/Gui/Quick, KF6ItemModels)` and include of `LibNotificationManagerLibraryTargets.cmake`.
- **Dependencies:** CMake package init + dependency macro.
- **Integration role:** Ensures downstream projects pull required transitive deps before importing exported targets.
- **Risks:** Missing private-but-runtime deps in exported interface can cause consumer link/runtime failures.
- **Study notes:** Compare this with `target_link_libraries(PUBLIC ...)` to ensure exposed API deps remain aligned.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/Messages.sh
- **Purpose:** Extracts translatable strings from `*.cpp` into `libnotificationmanager.pot`.
- **Important symbols/config:** `$XGETTEXT`, `$podir/libnotificationmanager.pot`.
- **Dependencies:** gettext tooling in KDE l10n flow.
- **Integration role:** Translation pipeline entrypoint for this submodule.
- **Risks:** Only scans `*.cpp`; strings in other sources won’t be captured.
- **Study notes:** Verify CI/l10n tooling invokes this script in correct directory context.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/abstractnotificationsmodel.cpp
- **Purpose:** Base list-model behavior for notifications: storage, role data, replacement/removal semantics, action invalidation, timeout handling.
- **Important symbols/config:** `s_notificationsLimit=1000`; `pendingRemovalTimer` batching; DBus service watcher to strip dead-app actions; role mapping in `data()`/`setData()`.
- **Dependencies:** Qt model APIs, DBus watcher, KIO command launcher, Wayland activation (`KWaylandExtras`), `Server::CloseReason`.
- **Integration role:** Shared core used by concrete models (`NotificationsModel`, portal model) and higher proxy stack.
- **Risks:** `rowOfNotification` is linear and hot in batch removal paths; timeout logic adds 60s + configured timeout (policy coupling); state transfer on replace is subtle and easy to regress.
- **Study notes:** Follow notification lifecycle: added → replaced/removed → expired/dismissed; inspect emitted roles to debug UI stale state.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/abstractnotificationsmodel.h
- **Purpose:** Abstract API contract for notification models with timeout/action/config hooks.
- **Important symbols/config:** pure virtuals `expire/close/invokeDefaultAction/invokeAction/reply`; `Q_PROPERTY window`.
- **Dependencies:** Qt model/QWindow, exported API macro.
- **Integration role:** Stable interface consumed by wrapper `Notifications` and concrete backends.
- **Risks:** ABI-sensitive exported class; virtual method additions/changes require strict versioning.
- **Study notes:** Distinguish protected helper lifecycle methods (`onNotification*`) from public interaction API.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/abstractnotificationsmodel_p.h
- **Purpose:** Private state holder for `AbstractNotificationsModel`.
- **Important symbols/config:** notification list, timeout map, service watcher, pending-removal queue/timer, `lastRead`, `window`.
- **Dependencies:** Qt timers, DBus service watcher.
- **Integration role:** Encapsulates mutable behavior/state not in public header.
- **Risks:** Raw `QTimer*` ownership in hash requires disciplined cleanup; watcher/removal logic must stay consistent with list mutations.
- **Study notes:** Use this when auditing memory/lifetime behavior of notification timeouts.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/fullscreentracker.cpp
- **Purpose:** Tracks whether current active task is fullscreen.
- **Important symbols/config:** singleton-ish `createTracker()` via `weak_ptr`; listens to `activeTaskChanged` + `dataChanged`.
- **Dependencies:** `TaskManager::TasksModel` roles (`IsFullScreen`).
- **Integration role:** Feeds auto Do-Not-Disturb decisions.
- **Risks:** Fullscreen detection depends only on active task role correctness; false negatives if task model lags.
- **Study notes:** Confirm upstream task role semantics on X11/Wayland when debugging DND auto-toggle issues.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/fullscreentracker_p.h
- **Purpose:** Declaration for fullscreen tracker utility.
- **Important symbols/config:** `fullscreenFocused` state and signal.
- **Dependencies:** Task manager model type.
- **Integration role:** Public helper in notification-manager domain logic.
- **Risks:** Private default ctor declaration is odd (unused) and can confuse maintainers.
- **Study notes:** Verify consumers use `createTracker()` not direct instantiation.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/job.cpp
- **Purpose:** Public `Job` object API for progress notifications.
- **Important symbols/config:** many Q_PROPERTY-backed getters, `effectiveDestUrl()` policy, `suspend/resume/kill` invokables.
- **Dependencies:** `JobPrivate`, Qt signals/slots.
- **Integration role:** Model payload for `JobsModel` and QML `JobDetailsRole`.
- **Risks:** Several setters rely on `Q_ASSERT` immutability assumptions (desktop/app metadata); in release builds these won’t enforce.
- **Study notes:** `textChanged` wiring is broad; useful to inspect when UI churn/perf is high.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/job.h
- **Purpose:** Exported API/metadata for job notifications and QML exposure.
- **Important symbols/config:** `QML_UNCREATABLE`, detailed property contract for progress/details/destination/error.
- **Dependencies:** `Notifications::JobState` enum and QObject meta-system.
- **Integration role:** Stable consumer-facing representation of transfer/background jobs.
- **Risks:** Large signal/property surface increases ABI and behavior regression risk.
- **Study notes:** Use property docs here as source-of-truth for UI expectations.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/job_p.cpp
- **Purpose:** Internal DBus-facing implementation for job lifecycle, text synthesis, and update application.
- **Important symbols/config:** DBus object path `/org/kde/notificationmanager/jobs/JobView_%id`; adaptors V2/V3; delayed show conditions; kill timeout fallback (2s).
- **Dependencies:** DBus, KFilePlacesModel, i18n pluralization, KIO errors.
- **Integration role:** Bridges JobView DBus API to `Job` object state and model signals.
- **Risks:** `setDescriptionField` computes `dirty` but returns `false` unconditionally (likely bug); complex text generation logic has many branches and localization sensitivity.
- **Study notes:** Debug job rendering by tracing `update(properties)` → signal batching in `JobsModelPrivate`.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/job_p.h
- **Purpose:** Private class declaration for DBus job backend state/methods.
- **Important symbols/config:** `ShowCondition` flags; templated `updateField` helpers; DBus handler methods.
- **Dependencies:** QDBusContext/object path/variants, timers.
- **Integration role:** Non-exported mechanics behind public `Job`.
- **Risks:** Template signal dispatch relies on exact signal signatures; easy to break during refactor.
- **Study notes:** Great entry for understanding which DBus methods mutate which fields.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/jobsmodel.cpp
- **Purpose:** Public list model wrapper around internal jobs backend.
- **Important symbols/config:** singleton `createJobsModel`; role mapping for job rows; control methods `close/expire/suspend/resume/kill`.
- **Dependencies:** `JobsModelPrivate`, `Job`.
- **Integration role:** Exposes jobs into merged `Notifications` pipeline.
- **Risks:** `setData` only handles `DismissedRole`; callers expecting more writable roles may silently fail.
- **Study notes:** Compare role fallback returns (empty strings/lists) to avoid QML undefined issues.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/jobsmodel.h
- **Purpose:** Exported interface for jobs model and DBus service registration status.
- **Important symbols/config:** `init()` for DBus registration; `serviceOwnershipLost` signal.
- **Dependencies:** Qt model base.
- **Integration role:** Public control point for job tracking capability.
- **Risks:** Must call `init()` before expecting service behavior.
- **Study notes:** Pair with `jobsmodel_p.cpp::init()` for ownership semantics.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/jobsmodel_p.cpp
- **Purpose:** Internal DBus server for JobView/KUiserver compatibility and job lifecycle orchestration.
- **Important symbols/config:** registers `/JobViewServer`, services `org.kde.JobViewServer` and `org.kde.kuiserver`; pending-vs-active job lists; update compression timer.
- **Dependencies:** DBus interfaces/watcher, `KService`, `KJob`, `Settings`, KIO errors.
- **Integration role:** Core runtime bridge for app-emitted progress jobs into notification system and launcher progress signals.
- **Risks:** Multi-owner DBus fallback paths are subtle; service-loss cleanup can drop running jobs; `m_pendingDirtyRoles` can accumulate duplicates.
- **Study notes:** Understand `requestView()` delayed-show behavior to explain “missing short jobs”.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/jobsmodel_p.h
- **Purpose:** Private declaration for jobs backend/server.
- **Important symbols/config:** DBus request APIs, pending/active structures, role-compression map, watcher/settings members.
- **Dependencies:** Qt DBus context, hashes/lists.
- **Integration role:** Internal contract used by adaptors and public `JobsModel`.
- **Risks:** Many mutable collections keyed by raw pointers; lifecycle consistency is critical.
- **Study notes:** Track `m_jobServices` and watcher interactions when diagnosing leaked watch entries.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/libnotificationmanager-config.h.in
- **Purpose:** Generated compile-time feature header.
- **Important symbols/config:** `#cmakedefine01 HAVE_FLATPAK`.
- **Dependencies:** CMake configure step.
- **Integration role:** Gates Flatpak-specific notifyrc path lookup code.
- **Risks:** Build environment mismatch can silently disable Flatpak integration.
- **Study notes:** Confirm generated header in build dir when Flatpak behavior seems absent.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/libnotificationmanager.notifyrc
- **Purpose:** Notification metadata/resource for this component and event definition.
- **Important symbols/config:** `[Global]` translated names/icon; `[Event/inhibitionSummary]` with `Action=Popup`, `Urgency=Low`.
- **Dependencies:** KNotify notifyrc format.
- **Integration role:** Defines user-facing event used by inhibition summary notification.
- **Risks:** Translation drift or wrong urgency impacts visibility/UX.
- **Study notes:** Keep event key stable (`inhibitionSummary`) because code references it directly.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/limitedrowcountproxymodel.cpp
- **Purpose:** Generic proxy to cap visible top-level rows.
- **Important symbols/config:** `limit` property; filter by `source_row < m_limit`.
- **Dependencies:** `QSortFilterProxyModel`.
- **Integration role:** Final-stage limiter in notifications pipeline.
- **Risks:** Refiltering on row move/insert/remove can be chatty on large updates.
- **Study notes:** Limit only affects top-level rows; grouped children remain unconstrained by this class.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/limitedrowcountproxymodel_p.h
- **Purpose:** Declaration for row-limit proxy.
- **Important symbols/config:** `limitChanged` signal, override of `filterAcceptsRow`.
- **Dependencies:** Qt proxy model API.
- **Integration role:** Utility reused by `Notifications::Private`.
- **Risks:** None beyond expected model filtering caveats.
- **Study notes:** Useful simple example of model-level pagination-like behavior.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/mirroredscreenstracker.cpp
- **Purpose:** Detects mirrored display setups by geometry overlap.
- **Important symbols/config:** singleton-ish `createTracker`; listens to screen add/remove/geometry change.
- **Dependencies:** `QGuiApplication`, `QScreen`.
- **Integration role:** Input for automatic DND while mirroring.
- **Risks:** Geometry-containment heuristic can misclassify some layouts (e.g., unusual scaling/stacking).
- **Study notes:** Check logged geometries (`NOTIFICATIONMANAGER`) when mirror detection seems wrong.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/mirroredscreenstracker_p.h
- **Purpose:** Declaration for mirrored-screen tracker.
- **Important symbols/config:** public `setScreensMirrored()` to allow temporary manual override.
- **Dependencies:** QObject/shared_ptr usage.
- **Integration role:** State provider for policy layer.
- **Risks:** Public setter permits divergence from hardware state until next geometry event.
- **Study notes:** Review comments: override is intentional for temporary DND suppression behavior.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notification.cpp
- **Purpose:** Core notification value type: sanitization, hint parsing, image handling, service/notifyrc resolution, action modeling.
- **Important symbols/config:** HTML sanitizer allowlist; `s_imageCache`; max image size `256x256`; fdo + portal hint handlers.
- **Dependencies:** Qt XML/regex/image/DBus, KService/KConfig/KApplicationTrader.
- **Integration role:** Canonical parse/normalize layer feeding all notification models.
- **Risks:** `processPortalProperties` urgency branch has duplicated `"high"` condition (critical likely unreachable bug); sanitizer/security logic is complex and sensitive.
- **Study notes:** Separate raw vs sanitized body (`rawBody`/`body`) matters for rendering and security audits.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notification.h
- **Purpose:** Exported notification data API.
- **Important symbols/config:** fields for actions/reply/config/state/timeouts/hints; move/copy semantics.
- **Dependencies:** `Notifications` enums and Qt value types.
- **Integration role:** Base record shared through models and server interactions.
- **Risks:** Mutability and broad friend usage increase coupling with internals.
- **Study notes:** `processHints()` is explicit; callers can bypass parsing with `setHints()` if needed.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notification_p.h
- **Purpose:** Private storage and helper API for `Notification`.
- **Important symbols/config:** parsed action IDs, reply/config flags, image cache, hint processors, desktop entry resolution.
- **Dependencies:** KService, DBus argument decoding.
- **Integration role:** Encapsulates normalization and policy state not exposed publicly.
- **Risks:** Shared static cache keyed only by notification id assumes id uniqueness in scope.
- **Study notes:** Good map of all derived fields vs raw protocol values.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notificationfilterproxymodel.cpp
- **Purpose:** Filters merged notification/job stream by expiration, dismissal, urgency, white/blacklists, inhibition flags.
- **Important symbols/config:** blacklist precedence over whitelist; `ignoreBlacklistDuringInhibition`; urgency bitmask filtering.
- **Dependencies:** Notification role contract from `Notifications`.
- **Integration role:** First major policy gate in proxy chain.
- **Risks:** `showAddedDuringInhibition()` getter returns `m_showDismissed` (clear bug); can invert UI behavior/reporting.
- **Study notes:** Read in order of checks; early returns define precedence semantics.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notificationfilterproxymodel_p.h
- **Purpose:** Declaration for policy filter proxy.
- **Important symbols/config:** default urgencies include all; default `showExpired=false`, `showDismissed=false`, `showAddedDuringInhibition=true`.
- **Dependencies:** Qt proxy model and enum flags.
- **Integration role:** Exposes runtime policy knobs to `Notifications` API.
- **Risks:** Naming inconsistency (`setBlackListedDesktopEntries`) may cause API confusion.
- **Study notes:** Defaults here are key to understanding “why item doesn’t show” reports.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notificationgroupcollapsingproxymodel.cpp
- **Purpose:** Collapses/expands children inside grouped notifications with per-group limits and unread expansion policy.
- **Important symbols/config:** `m_limit`, `m_expandUnread`, `m_lastRead`, persistent expanded-group tracking.
- **Dependencies:** grouped tree model roles (`IsGroupRole`, `ReadRole`, timestamps, job state).
- **Integration role:** UX-focused compression layer between grouping and flattening.
- **Risks:** comment notes reversed order behavior (`FIXME`), indicating fragile assumptions about source ordering.
- **Study notes:** Running jobs bypass group child limits to remain visible.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notificationgroupcollapsingproxymodel_p.h
- **Purpose:** Declaration for collapsing proxy behavior/state.
- **Important symbols/config:** signals for `limit/lastRead/expandUnread`; `collapseAll()`.
- **Dependencies:** Qt filter proxy.
- **Integration role:** User-controlled group expansion mechanics.
- **Risks:** Persistent index list can stale if model churn behavior changes.
- **Study notes:** Key class for unread-driven auto-expansion behavior.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notificationgroupingproxymodel.cpp
- **Purpose:** Builds tree grouping by app identity (app name + desktop entry + origin).
- **Important symbols/config:** `rowMap` of source rows; `appsMatch`; dynamic regrouping on source inserts/removals/data changes.
- **Dependencies:** `QAbstractProxyModel`, role data from source.
- **Integration role:** Converts flat list to grouped tree used by collapse+flatten pipeline.
- **Risks:** Manual row map bookkeeping is complex; high risk of index corruption under edge-case model churn.
- **Study notes:** Group parent maps to last child in `mapToSource()` by design; surprising but intentional.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notificationgroupingproxymodel_p.h
- **Purpose:** Declaration of grouping proxy internals.
- **Important symbols/config:** mapping overrides and internal regroup helpers.
- **Dependencies:** Qt proxy model tree APIs.
- **Integration role:** Structural transformation layer for grouped notification UX.
- **Risks:** Nontrivial parent/index invariants; fragile to refactors without exhaustive model tests.
- **Study notes:** Review together with collapsing proxy to understand full group behavior.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notifications.cpp
- **Purpose:** High-level façade model merging notifications, portal notifications, and jobs with filter/sort/group/limit pipeline and actions.
- **Important symbols/config:** proxy chain initialization; counts (`active/expired/unread/jobs%`); inhibition summary notification; optional Qt workaround for `QConcatenateTablesProxyModel` bug.
- **Dependencies:** Qt proxy models, KF notifications/config, canberra audio, internal models/proxies/settings/portal helpers.
- **Integration role:** Main public model consumed by QML/UI for all notification center behavior.
- **Risks:** `updateCount()` uses `if (!active && !read)` (likely logic bug; should likely reference per-item state, not aggregate counter); many index remaps across proxies are brittle.
- **Study notes:** Pipeline comment block is accurate and crucial; follow it when debugging role/value anomalies.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notifications.h
- **Purpose:** Exported API surface for full notifications/jobs model with rich QML properties and actions.
- **Important symbols/config:** comprehensive `Roles`, enums (`Type/Urgency/ClearFlag/JobState/SortMode/GroupMode`), invokable controls (`close/configure/reply/job ops`).
- **Dependencies:** Qt/QML registration and proxy model base.
- **Integration role:** Contract between backend and notification plasmoid/system UI.
- **Risks:** Very broad API; behavior consistency across many roles/properties is difficult to maintain.
- **Study notes:** Role docs define semantics better than implementation in many cases; use as functional spec.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notificationsmodel.cpp
- **Purpose:** Concrete model backend for standard (non-portal) notifications via `Server`.
- **Important symbols/config:** hooks to `Server::notificationAdded/Replaced/Removed`; ownership-loss handling; action/reply/configure dispatch.
- **Dependencies:** `Server`, `Notification`, `AbstractNotificationsModel`.
- **Integration role:** Primary source model for desktop notifications.
- **Risks:** relies on server correctness for ID lifecycle; owner-loss path expires all active notifications.
- **Study notes:** Compare with portal model for behavior differences around action invocation and IDs.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notificationsmodel.h
- **Purpose:** Declaration for standard notifications model implementation.
- **Important symbols/config:** overrides of expire/close/action/reply and `configure(uint)`.
- **Dependencies:** `AbstractNotificationsModel`.
- **Integration role:** typed backend plugged into `Notifications::Private`.
- **Risks:** Singleton-like shared instance can hide lifecycle assumptions in tests.
- **Study notes:** Constructor is private; always obtain through `createNotificationsModel()`.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notificationsortproxymodel.cpp
- **Purpose:** Sorts items by date or by type+urgency buckets.
- **Important symbols/config:** `sortScore()` buckets: critical > job > normal > low; `m_sortOrder`.
- **Dependencies:** role data from merged model.
- **Integration role:** Ordering stage before grouping flatten/limiting.
- **Risks:** Uses `CreatedRole` only in `lessThan`; updated timestamps may be ignored despite comments implying created/updated relevance.
- **Study notes:** If ordering feels wrong after notification replacement/update, inspect this decision first.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notificationsortproxymodel_p.h
- **Purpose:** Declaration for sorting proxy and properties.
- **Important symbols/config:** `sortModeChanged`, `sortOrderChanged`.
- **Dependencies:** Qt sort/filter proxy.
- **Integration role:** Configuration point surfaced through `Notifications`.
- **Risks:** None beyond sorting policy coupling.
- **Study notes:** Default mode is `SortByDate`, descending.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notifyrcpaths.cpp
- **Purpose:** Locates `.notifyrc` files across XDG paths plus optional Flatpak deployments.
- **Important symbols/config:** `allSearchPaths()` search order: `knotifications6`, Flatpak apps, then `knotifications5`.
- **Dependencies:** `QStandardPaths`, `QFile`, optional `flatpak.h`.
- **Integration role:** Enables notification configurability discovery in `Notification::setDesktopEntry`.
- **Risks:** Flatpak enumeration can be expensive; search-order changes can alter which notifyrc wins.
- **Study notes:** Useful when app notifyrc appears “not found” despite install.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/notifyrcpaths.h
- **Purpose:** Public helper declaration for notifyrc search and lookup.
- **Important symbols/config:** exported `allSearchPaths()`, static `locate()`.
- **Dependencies:** QStringList.
- **Integration role:** Shared utility for config resolution.
- **Risks:** `locate()` not exported while class methods mostly static; linkage expectations should be checked if used externally.
- **Study notes:** API comments document intended path semantics succinctly.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/plasmanotify.portal
- **Purpose:** xdg-desktop-portal implementation descriptor for KDE notification portal backend.
- **Important symbols/config:** `DBusName=org.freedesktop.impl.portal.desktop.plasmanotify`; interface list.
- **Dependencies:** xdg-desktop-portal discovery format.
- **Integration role:** Registers Plasma backend as portal notification provider in KDE sessions.
- **Risks:** Incorrect DBus name/interface breaks portal routing.
- **Study notes:** Keep synchronized with actual DBus service/adaptor implementation.

## FILE: sources/desktop/plasma-workspace/libnotificationmanager/plasmanotifyrc
- **Purpose:** Policy defaults/overrides for popup/history/badges behavior per app/service.
- **Important symbols/config:** DND popup allow for Spectacle; history suppression for VLC/Klipper/DrKonqi/`@other`; disable badges for `@other`; hide `libnotificationmanager` service events from history.
- **Dependencies:** Runtime settings loader (`Settings` side).
- **Integration role:** Baseline behavior tuning without user manual config.
- **Risks:** Default suppressions may surprise users/apps expecting history persistence.
- **Study notes:** `@other` bucket ties directly to filter/model logic for non-configurable apps.

