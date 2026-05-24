# Research: sources/desktop/plasma-workspace/applets/notifications/CompactRepresentation.qml

Source group: `group-012455-6008ee14d24d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/CMakeLists.txt`
- **Purpose:** Build definition for the notifications plasmoid plugin, wiring C++ sources, QML assets, logging category, and Wayland protocol codegen.
- **Important symbols/config:** `TRANSLATION_DOMAIN`, `plasma_add_applet(org.kde.plasma.notifications ...)`, multiple `ecm_target_qml_sources(...)` blocks, `QT_QML_SINGLETON_TYPE` on `global/Globals.qml`, conditional `PRIVATE_CODE` for Qt >= 6.8.
- **Dependencies:** Qt (`Core/Gui/Quick`), KDE Frameworks (`I18n`, `GlobalAccel`, `KIO*`, `Notifications`, etc.), Plasma libs, `PW::LibNotificationManager`, `Wayland::Client`.
- **Integration role:** Defines the applet artifact and ensures both backend types and frontend QML are packaged in the same plugin module.
- **Risks/study notes:** Build is sensitive to protocol paths (`PLASMA_WAYLAND_PROTOCOLS_DIR`, `Wayland_DATADIR`) and Qt version behavior around Wayland client code generation.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/CompactRepresentation.qml`
- **Purpose:** Panel/tray compact icon UI for unread count, running jobs progress, and DND state.
- **Important symbols/config:** `activeCount`, `unreadCount`, `jobsCount`, `jobsPercentage`, `inhibited`; middle-click toggles DND via `Notifications.Globals.toggleDoNotDisturbMode()`.
- **Dependencies:** Kirigami icon/units, Plasma components, QuickCharts `PieChart`, applet globals singleton.
- **Integration role:** Serves as `compactRepresentation` in `main.qml`; reflects model state quickly with icon/state transitions.
- **Risks/study notes:** State precedence relies on order (`jobs` then `inhibited` then `UNREAD`); animation-heavy icon changes may need accessibility/perf review on low-end systems.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/DraggableDelegate.qml`
- **Purpose:** Reusable swipe-to-dismiss wrapper for notification delegates.
- **Important symbols/config:** `property bool draggable`, `signal dismissRequested`, `close()` opens left swipe programmatically, `swipe.enabled` gated by `Kirigami.Settings.tabletMode`.
- **Dependencies:** `QtQuick.Templates` `SwipeDelegate`, Kirigami timing/settings.
- **Integration role:** Used by full history delegates and popup delegate to unify dismissal UX.
- **Risks/study notes:** Swipe dismissal is tablet-mode only; desktop users rely on buttons/shortcuts, so behavior divergence is intentional but worth testing.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/FullRepresentation.qml`
- **Purpose:** Expanded notification center UI with DND controls, history list, grouping, keyboard navigation, and actions.
- **Important symbols/config:** required props (`appletInterface`, `notificationSettings`, `clearHistoryAction`, `historyModel`), DND quick-duration menu, `ListView` with grouped delegates, model action wiring (`close`, `reply`, `invokeAction`, job controls).
- **Dependencies:** `org.kde.notificationmanager`, Kirigami/Plasma extras, KCoreAddons formatting, local `delegates`/`components`.
- **Integration role:** Main expanded view in `main.qml`; marks items read on open, manages group expand/collapse and action routing to notification model.
- **Risks/study notes:** Date mutation logic in DND menu reuses same `Date` object references and may accumulate offsets unexpectedly; complex delegate animation workaround indicates known fragility (QTBUG-110366 path).

## FILE: `sources/desktop/plasma-workspace/applets/notifications/Messages.sh`
- **Purpose:** Extraction script for translatable strings into POT.
- **Important symbols/config:** `$XGETTEXT` over `*.js`, `*.qml`, `*.cpp`; output `plasma_applet_org.kde.plasma.notifications.pot`.
- **Dependencies:** gettext toolchain and KDE l10n environment (`$podir`).
- **Integration role:** i18n maintenance support for this applet.
- **Risks/study notes:** Uses backticks + `find`; shell portability is acceptable in KDE context but quoting/whitespace in unusual paths can be brittle.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/NotificationPopup.qml`
- **Purpose:** Individual popup window content/controller with timeout, hover/focus handling, drag-over activation, and action dispatch.
- **Important symbols/config:** `effectiveTimeout` resolution (`modelTimeout`, `dismissTimeout`, fallback), `takeFocus` policy for reply/clipboard on Wayland, drag activation timer (250ms), expiration vs dismiss behavior.
- **Dependencies:** `NotificationWindow` custom type, `DelegatePopup`, `NotificationManager` roles, Kirigami timing, KQuickAddons mouse listener.
- **Integration role:** Runtime popup surface connected to popup model entries and action callbacks.
- **Risks/study notes:** Timeout gating is complex (`containsMouse`, menus, dragging, reply state); edge-case race conditions around hover/drag/reply are likely regression hotspots.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/draghelper.cpp`
- **Purpose:** Backend helper to initiate URL drags from QML safely.
- **Important symbols/config:** `startDrag(...)` overloads (icon name or pixmap), queued invocation, `m_dragActive`, `dragPixmapSize`.
- **Dependencies:** Qt drag/mime APIs, `KUrlMimeData::exportUrlsToPortal` for portal compatibility.
- **Integration role:** Bridges QML gesture/drag UI to native drag-and-drop infrastructure.
- **Risks/study notes:** Queued lambda avoids use-after-free when originating delegate is destroyed mid-drag; still depends on window/grabber state at execution time.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/draghelper.h`
- **Purpose:** QML-exposed singleton API for drag operations.
- **Important symbols/config:** `QML_ELEMENT`, `QML_SINGLETON`, properties `dragActive`, `dragPixmapSize`, invokable `startDrag`.
- **Dependencies:** QObject/QQuickItem/QPixmap/QUrl.
- **Integration role:** Public contract consumed by QML drag areas.
- **Risks/study notes:** Default pixmap size is magic-numbered (`48`) and must stay synchronized with UI units from QML comment guidance.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/fileinfo.cpp`
- **Purpose:** Resolve file MIME metadata and produce an “Open/Open with …” action for notification attachments.
- **Important symbols/config:** async `KIO::MimeTypeFinderJob`, optimistic extension-based guess via `QMimeDatabase`, `m_openAction` creation/lifecycle, preferred app lookup via `KApplicationTrader`.
- **Dependencies:** KIO jobs/UI delegates, KService trader, KAuthorized, i18n, logging category.
- **Integration role:** Backend info/action provider for file-related UI components.
- **Risks/study notes:** Signal signature mismatch risk in header (`errorChanged(bool)` vs stored `int` error semantics) should be verified; URL validity checks prevent some invalid-job churn.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/fileinfo.h`
- **Purpose:** QML-facing API for file metadata, busy/error state, and launch action.
- **Important symbols/config:** properties `url`, `busy`, `error`, `mimeType`, `iconName`, `openAction`, `openActionIconName`.
- **Dependencies:** QObject/QPointer/QUrl plus `KService::Ptr`.
- **Integration role:** Declarative interface consumed from QML delegates/components.
- **Risks/study notes:** Declares `iconNameChanged` signal but `iconName` property not tied to it (`NOTIFY mimeTypeChanged`), so consumers relying on granular icon signal may not benefit.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/filemenu.cpp`
- **Purpose:** Build and show context menu for file URLs in notifications.
- **Important symbols/config:** actions for open containing folder, open-with, copy/copy location, trash/delete, properties dialog; transient parenting and mouse ungrab workaround.
- **Dependencies:** Qt widgets/menu/clipboard; KIO file ops and confirmation handlers; KFileItemActions; KConfig (`ShowDeleteCommand`).
- **Integration role:** Enables rich file operations directly from notification UI.
- **Risks/study notes:** Menu object lifetime is transient and callback-heavy; correctness relies on defensive no-parent handler allocations and `deleteLater` patterns.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/filemenu.h`
- **Purpose:** QML-exposed wrapper for file context menu control.
- **Important symbols/config:** properties `url`, `visualParent`, `visible`; invokable `open(x,y)`; `actionTriggered` signal passthrough.
- **Dependencies:** QObject/QQuickItem/QUrl.
- **Integration role:** Entry point from QML to native `QMenu` operations.
- **Risks/study notes:** `setVisible(false)` currently does not actively close existing menu (`TODO`), so visibility property is not a full bidirectional state controller.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/globalshortcuts.cpp`
- **Purpose:** Register global actions for toggling DND and clearing history; show OSD feedback via DBus.
- **Important symbols/config:** two `QAction`s with `componentName=plasmashell`, `KGlobalAccel::setGlobalShortcut(..., QKeySequence())` (unbound by default), DBus call to `/org/kde/osdService`.
- **Dependencies:** `KGlobalAccel`, `QDBus`, i18n.
- **Integration role:** Central shortcut bridge used from globals/shell interaction.
- **Risks/study notes:** OSD calls are fire-and-forget (`NoBlock`); failures won’t surface directly, so UX depends on external service availability.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/globalshortcuts.h`
- **Purpose:** Expose shortcut-trigger and OSD methods to QML/backend.
- **Important symbols/config:** signals `toggleDoNotDisturbTriggered`, `clearHistoryTriggered`; invokables for OSD text.
- **Dependencies:** QObject/QML registration.
- **Integration role:** Connects global accelerator events to applet behavior.
- **Risks/study notes:** No properties/state; consumers must handle event-driven flow only.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/jobaggregator.cpp`
- **Purpose:** Aggregate active job notifications into count, shared summary, and average percentage.
- **Important symbols/config:** listens to model reset/rows/data changes; filters `TypeRole == JobType` and non-stopped jobs; summary retained only if equal across jobs.
- **Dependencies:** `QAbstractItemModel`, notification role enums from `notifications.h`.
- **Integration role:** Drives compact tooltip/status text in `main.qml`.
- **Risks/study notes:** “first item summary” logic uses row index, so if first rows are non-job entries combined summary behavior can be unintuitive; average percentage is unweighted.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/jobaggregator.h`
- **Purpose:** QML element contract for job aggregation.
- **Important symbols/config:** properties `sourceModel`, `count`, `summary`, `percentage`.
- **Dependencies:** QObject/QPointer model pointer.
- **Integration role:** Lightweight adapter object embedded in applet root QML.
- **Risks/study notes:** Requires model role compatibility with NotificationManager enums; otherwise silently reports zero/empty.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/main.qml`
- **Purpose:** Root plasmoid logic: status/icon/tooltips, compact/full representation selection, models, actions, and lifecycle hooks.
- **Important symbols/config:** `effectiveStatus` computation, unread cap (`Math.min(99, ...)`), `historyModel` settings (`showExpired/showDismissed/groupLimit/urgencies`), contextual clear action, configure action remap.
- **Dependencies:** Plasma Plasmoid API, NotificationManager models/settings, globals singleton, KCM launcher.
- **Integration role:** Orchestrator that binds backend models to both UI representations and shell affordances.
- **Risks/study notes:** Status/expansion timing hacks (`Qt.callLater`) indicate tray integration edge cases; unread logic subtracts active popups and may drift with racey model updates.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/metadata.json`
- **Purpose:** Plugin metadata and localization bundle for plasmoid discovery/loading.
- **Important symbols/config:** plugin ID provider `X-Plasma-Provides: org.kde.plasma.notifications`, API min `6.0`, parent app `org.kde.plasmashell`, category/icon/name/description translations.
- **Dependencies:** KDE plugin metadata infrastructure.
- **Integration role:** Enables shell to list/load the applet and expose localized identity.
- **Risks/study notes:** Large translation map is data-heavy but standard; functional behavior depends on consistency with build/plugin class identifiers.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/notificationapplet.cpp`
- **Purpose:** C++ plasmoid class plus utility singleton for input transparency and window helpers.
- **Important symbols/config:** `InputDisabler::makeTransparentForInput`, `focussedPlasmaDialog()` detection, `systemTrayRepresentation()` class-name check, `forceActivateWindow()` via `KX11Extras`.
- **Dependencies:** Plasma applet APIs, PlasmaQuick dialogs/windows, X11 extras.
- **Integration role:** Provides non-trivial platform/window hooks not practical in pure QML.
- **Risks/study notes:** `systemTrayRepresentation()` relies on class name string `"SystemTray"`; brittle against refactors.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/notificationapplet.h`
- **Purpose:** Declarations for `NotificationApplet` and QML singleton `InputDisabler`.
- **Important symbols/config:** Q_PROPERTIES `focussedPlasmaDialog`, `systemTrayRepresentation`; invokables `isPrimaryScreen`, `forceActivateWindow`.
- **Dependencies:** Plasma `Applet`, Qt window/item types.
- **Integration role:** Public interface consumed by QML and plugin loader.
- **Risks/study notes:** `forceActivateWindow` is X11-centric in implementation; behavior differs on Wayland.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/notificationwindow.cpp`
- **Purpose:** Specialized popup window class for notifications with Wayland role/focus control and X11 type hints.
- **Important symbols/config:** sets Wayland role `role_notification` / `role_criticalnotification`, `setTakesFocus`, X11 `NET::Notification` / `NET::CriticalNotification`, syncs surface position on create/move.
- **Dependencies:** `PlasmaShellWaylandIntegration`, `KWindowSystem`, `KX11Extras`.
- **Integration role:** Underpins popup windows used by `NotificationPopup.qml`.
- **Risks/study notes:** Cross-platform path bifurcation (Wayland vs X11) is subtle; focus flag and role updates must stay synchronized to avoid compositor-level UX issues.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/notificationwindow.h`
- **Purpose:** QML-exposed window type API for popup behavior flags.
- **Important symbols/config:** properties `takeFocus`, `isCritical`; overridden `event` and `moveEvent`.
- **Dependencies:** `PlasmaQuick::PlasmaWindow`.
- **Integration role:** Declarative bridge enabling QML to configure popup focus/criticality.
- **Risks/study notes:** `isCritical` marked `FINAL`; subclass/extensibility intentionally restricted.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/thumbnailer.cpp`
- **Purpose:** Generate file previews/thumbnails asynchronously for notification content.
- **Important symbols/config:** `QQmlParserStatus` lifecycle (`componentComplete`), `generatePreview()` guards, Dolphin preview plugin config lookup, `KIO::filePreview` callbacks (`gotPreview`, `failed`).
- **Dependencies:** KIO preview stack, KConfig, Qt pixmap/signals.
- **Integration role:** Supplies preview image or fallback icon for file attachments in delegates.
- **Risks/study notes:** No cancellation of prior preview jobs on rapid URL/size churn may cause stale-result races and extra work.

## FILE: `sources/desktop/plasma-workspace/applets/notifications/thumbnailer.h`
- **Purpose:** QML element contract for thumbnail generation state/data.
- **Important symbols/config:** properties `url`, `size`, `busy`, `hasPreview`, `pixmap`, `pixmapSize`, `iconName`, `menuVisible`.
- **Dependencies:** QObject + `QQmlParserStatus`.
- **Integration role:** Declarative data source for preview-capable UI components.
- **Risks/study notes:** `menuVisible` property is exposed but not modified in shown implementation, suggesting either incomplete wiring here or external mutation expectations.

