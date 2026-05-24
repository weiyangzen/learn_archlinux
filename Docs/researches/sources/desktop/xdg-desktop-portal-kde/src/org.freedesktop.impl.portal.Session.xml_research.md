# Research: sources/desktop/xdg-desktop-portal-kde/src/org.freedesktop.impl.portal.Session.xml

Source group: `group-017734-e86c80ba578f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes: group-017734-e86c80ba578f

### `sources/desktop/xdg-desktop-portal-kde/src/inputcapture.cpp`
- **Purpose:** Implements `org.freedesktop.impl.portal.InputCapture` flow: session creation, user consent, zone discovery, pointer barrier validation, EIS connection, and runtime enable/disable/release.
- **Important symbols/config:** `kwinService()/kwinInputCapturePath()/...Interface()`, `kwinDBusTimeout=3000`, `InputCapturePortal::State`, `PersistMode`, `m_zoneId`, `setupInputCaptureSession()`, DBus marshalling for `zone` and barrier tuples.
- **Dependencies:** `Session`/`Request`/`RestoreData`, `InputCaptureDialog`, `checkAndMakeBarrier()`, KWin EIS DBus API, `KNotification`, `KGlobalAccel`, Qt screen APIs.
- **Integration role:** Bridge between xdg-desktop-portal API and KWin input-capture backend; emits portal-facing signals (`Activated`, `Deactivated`, `Disabled`, `ZonesChanged`).
- **Risks:** `Disable()` calls `session->enable()` instead of `disable()` (likely bug); many synchronous DBus calls can stall; repeated screen signal connections per `GetZones()` call can accumulate; state machine integrity depends on timely KWin signal delivery.
- **Study notes:** Follow lifecycle `CreateSession/CreateSession2 -> Start -> GetZones -> SetPointerBarriers -> ConnectToEIS -> Enable/Release/Disable`.

### `sources/desktop/xdg-desktop-portal-kde/src/inputcapture.h`
- **Purpose:** Declares InputCapture portal adaptor and `InputCaptureSession`.
- **Important symbols/config:** Capability bitflags (`Keyboard/Pointer/TouchScreen`), `version()=2`, `SupportedCapabilities()=All`, portal methods (`CreateSession2`, `Start`, `GetZones`, etc.), session `state`.
- **Dependencies:** Extends `QDBusAbstractAdaptor`; session derives from shared `Session` base.
- **Integration role:** Contract surface for DBus export and internal state handling.
- **Risks:** API/state coupling is tight; wrong state transitions propagate to DBus errors quickly.
- **Study notes:** Compare method signatures to implementation for async reply paths and expected DBus output maps.

### `sources/desktop/xdg-desktop-portal-kde/src/inputcapturebarrier.cpp`
- **Purpose:** Validates and normalizes pointer barriers against screen edge geometry.
- **Important symbols/config:** `checkAndMakeBarrier()`, `BarrierFailureReason::{Diagonal,NotOnEdge,BetweenScreensOrDoesNotFill}`.
- **Dependencies:** Qt geometry (`QRect/QPoint`), caller-supplied screen geometry list.
- **Integration role:** Safety gate before barriers are handed to KWin.
- **Risks:** Edge logic assumes exact full-edge matches and can reject near-valid input; transpose/right-edge normalization is subtle and easy to regress.
- **Study notes:** Test mirrored/multi-screen adjacency and right/top edge coordinate normalization.

### `sources/desktop/xdg-desktop-portal-kde/src/inputcapturebarrier.h`
- **Purpose:** Declares barrier validation API and failure enum.
- **Important symbols/config:** `std::variant<BarrierFailureReason, QPair<QPoint,QPoint>>` return contract.
- **Dependencies:** Qt point/rect types, `<variant>`.
- **Integration role:** Shared utility for `SetPointerBarriers`.
- **Risks:** Caller must correctly branch variant alternative.
- **Study notes:** Keep failure semantics stable; UI/DBus failures map from this enum.

### `sources/desktop/xdg-desktop-portal-kde/src/inputcapturedialog.cpp`
- **Purpose:** Builds QML quick dialog for input capture permission/persistence prompt.
- **Important symbols/config:** `create("InputCaptureDialog", {app, persistenceRequested})`, `allowRestore()` property readback.
- **Dependencies:** `QuickDialog`, `Utils::applicationName`.
- **Integration role:** User consent UI for `InputCapturePortal::Start`.
- **Risks:** `capabilities` constructor arg currently unused in this cpp; potential UI/backend drift.
- **Study notes:** Check corresponding QML for `allowRestore` and capability display behavior.

### `sources/desktop/xdg-desktop-portal-kde/src/inputcapturedialog.h`
- **Purpose:** Declares InputCapture consent dialog wrapper.
- **Important symbols/config:** ctor args include appId/capabilities/persistence; `allowRestore()`.
- **Dependencies:** `inputcapture.h`, `quickdialog.h`.
- **Integration role:** Typed boundary between portal logic and QML dialog.
- **Risks:** Interface suggests capability-specific UI; implementation currently only passes app/persistence.
- **Study notes:** Verify if capability rendering is intentionally omitted.

### `sources/desktop/xdg-desktop-portal-kde/src/notificationinhibition.cpp`
- **Purpose:** RAII wrapper over `org.freedesktop.Notifications` `Inhibit/UnInhibit`.
- **Important symbols/config:** async `Inhibit` call + cookie tracking; destructor un-inhibits if active.
- **Dependencies:** session bus, `QDBusPendingCallWatcher`, `QPointer` lifetime guard.
- **Integration role:** Used to enable Do Not Disturb during screencast sessions.
- **Risks:** Depends on external notification daemon API extension; call name `UnInhibit` must match daemon behavior.
- **Study notes:** Good pattern for async-reply-after-owner-destruction handling.

### `sources/desktop/xdg-desktop-portal-kde/src/notificationinhibition.h`
- **Purpose:** Declaration for notification inhibition RAII object.
- **Important symbols/config:** `m_cookie`, static `uninhibit()`.
- **Dependencies:** Qt object lifetime.
- **Integration role:** Utility owned by session objects.
- **Risks:** None beyond backend availability.
- **Study notes:** Keep as lightweight side-effect object.

### `sources/desktop/xdg-desktop-portal-kde/src/org.freedesktop.impl.portal.Session.xml`
- **Purpose:** DBus introspection spec for shared portal Session interface.
- **Important symbols/config:** `Close` (deprecated), `Closed` signal, `version` property.
- **Dependencies:** xdg-desktop-portal protocol contract.
- **Integration role:** Baseline semantics for all long-lived sessions.
- **Risks:** Comment notes `Close` no longer called by upstream portal; implementations must support `Close2` behavior elsewhere.
- **Study notes:** Useful when auditing `session.cpp` behavior against protocol versioning.

### `sources/desktop/xdg-desktop-portal-kde/src/org.kde.KWin.TabletModeManager.xml`
- **Purpose:** KWin DBus introspection for tablet mode state.
- **Important symbols/config:** properties `tabletModeAvailable`, `tabletMode`; change signals.
- **Dependencies:** consumed by generated DBus interface wrapper.
- **Integration role:** Backing data source for Settings portal `org.kde.TabletMode`.
- **Risks:** Property renaming mismatch handled manually in code.
- **Study notes:** Keep generated interface in sync when XML changes.

### `sources/desktop/xdg-desktop-portal-kde/src/org.kde.KWin.VirtualKeyboard.xml`
- **Purpose:** KWin DBus introspection for virtual keyboard controls/state.
- **Important symbols/config:** availability/enabled/active/visible properties, `willShowOnActive()`, `forceActivate()`.
- **Dependencies:** generated interface class in settings module.
- **Integration role:** Exposed through Settings portal group `org.kde.VirtualKeyboard`.
- **Risks:** Read/write properties could change behavior across compositor versions.
- **Study notes:** Read path in settings only; no writes here.

### `sources/desktop/xdg-desktop-portal-kde/src/outputsmodel.cpp`
- **Purpose:** QAbstractListModel for selectable outputs (real + synthetic: workspace/region/virtual), with ordering and preview images.
- **Important symbols/config:** `OutputOrder` Wayland extension client; roles (`Display/Geometry/ImageUrl/...`); synthetic partitioning; async PlasmaShell wallpaper grab.
- **Dependencies:** QGuiApplication screens, Wayland client extension `kde_output_order_v1`, PlasmaShell DBus, Qt model/view.
- **Integration role:** Shared chooser model for screencast/remote desktop dialogs.
- **Risks:** Async preview update scans full model each callback; screen-add path relies on order extension signals; temporary file lifecycle tied to shared ptr in `Output`.
- **Study notes:** Verify behavior on FreeBSD note (`std::views::enumerate` absent) and output reorder/reset semantics.

### `sources/desktop/xdg-desktop-portal-kde/src/outputsmodel.h`
- **Purpose:** Declares `Output` value object and `OutputsModel`.
- **Important symbols/config:** `Option` flags (`WorkspaceIncluded`, `VirtualIncluded`, etc.), custom roles, selection APIs, `virtualScreenIdForApp()`, geometry matcher.
- **Dependencies:** QML exposure via `QML_ELEMENT`, QScreen/QTemporaryFile.
- **Integration role:** UI-facing selection state and metadata transport.
- **Risks:** `outputAt(row)` no bounds guard; geometry equality assumption documented as intentional.
- **Study notes:** Keep `geometryIntersects` signature synced with `FilteredWindowModel`.

### `sources/desktop/xdg-desktop-portal-kde/src/portalicon.cpp`
- **Purpose:** DBus marshalling for `PortalIcon`.
- **Important symbols/config:** `operator<<`/`operator>>` for structure `(str, data)`.
- **Dependencies:** Qt DBus.
- **Integration role:** Reusable icon payload type for DBus APIs.
- **Risks:** Struct format must remain stable across sender/receiver.
- **Study notes:** Minimal serialization shim.

### `sources/desktop/xdg-desktop-portal-kde/src/portalicon.h`
- **Purpose:** Declares `PortalIcon` and metatype registration helper.
- **Important symbols/config:** `str`, `QDBusVariant data`, `registerDBusType()`.
- **Dependencies:** Qt DBus metatype system.
- **Integration role:** Shared typed carrier for icon-related DBus fields.
- **Risks:** Any schema expansion needs explicit serialization updates.
- **Study notes:** Check where `registerDBusType()` is invoked in startup path.

### `sources/desktop/xdg-desktop-portal-kde/src/print.cpp`
- **Purpose:** Implements Print portal (`PreparePrint` dialog + `Print` execution).
- **Important symbols/config:** large page-size mapping table copied from Qt internals; printer token map `m_printers`; CUPS/lpr/lp argument builders; async delayed dialog reply.
- **Dependencies:** Qt PrintSupport (incl. private `qcups_p.h`), `KProcess`, filesystem/temp files, DBus helpers.
- **Integration role:** Converts portal settings/page setup maps into `QPrinter` config and produces final print job or output file.
- **Risks:** Depends on Qt private API and copied enum mapping (sync hazard); `Print` returns raw process exit value in one branch (not guaranteed portal response code); potential printer object lifetime growth in `m_printers`; host command availability variability.
- **Study notes:** Audit response-code normalization and token cleanup strategy; validate mapping when Qt upgrades.

### `sources/desktop/xdg-desktop-portal-kde/src/print.h`
- **Purpose:** Print portal adaptor declaration and helper method signatures.
- **Important symbols/config:** DBus slots `PreparePrint`/`Print`, `m_printers` token cache.
- **Dependencies:** `QPrinter`, DBus adaptor.
- **Integration role:** Public portal endpoint + internal command-option assembly API.
- **Risks:** Raw pointer ownership for printers is manual.
- **Study notes:** Pair with cpp to track object lifecycle and response handling.

### `sources/desktop/xdg-desktop-portal-kde/src/quickdialog.cpp`
- **Purpose:** Generic QML-backed dialog host with accepted/rejected signaling.
- **Important symbols/config:** `create()` loads module `org.kde.xdgdesktopportal`; connects `accept/reject`; `present()` via singleShot.
- **Dependencies:** `QQmlApplicationEngine`, `KLocalizedQmlContext`, `QQuickWindow`.
- **Integration role:** Base class for most portal permission dialogs.
- **Risks:** If QML load fails, `m_theDialog` stays null and callers must guard; accept/reject relies on QML signals existing.
- **Study notes:** Central place for dialog lifecycle and warning logging.

### `sources/desktop/xdg-desktop-portal-kde/src/quickdialog.h`
- **Purpose:** Declaration of reusable dialog wrapper.
- **Important symbols/config:** `windowHandle()`, `create()`, virtual `accept()`, `finished(DialogResult)`.
- **Dependencies:** `DialogResult` from `utils.h`.
- **Integration role:** Common API surface for request wrapping and delayed reply.
- **Risks:** Callers using `windowHandle()` before `create()` get null.
- **Study notes:** Many portals assume immediate availability after `create()`.

### `sources/desktop/xdg-desktop-portal-kde/src/remotedesktop.cpp`
- **Purpose:** Implements RemoteDesktop portal session/device selection/start and input event forwarding.
- **Important symbols/config:** `isAppMegaAuthorized()` permission-store lookup, `continueStart()`, EIS cookie handling, device types, persist/restore checks.
- **Dependencies:** `ScreenCastSession`/`RemoteDesktopDialog`, `WaylandIntegration`, KWin EIS RemoteDesktop DBus API, PermissionStore DBus interface, notifications.
- **Integration role:** Merges screen streaming + remote input control into one portal workflow.
- **Risks:** Permission-store query timeout hardcoded (1s); restore validity checks are strict and may reject benign deltas; heavy reliance on Wayland/KWin-specific interfaces.
- **Study notes:** Compare to ScreenCast flow; remote desktop piggybacks screencast state and stream creation.

### `sources/desktop/xdg-desktop-portal-kde/src/remotedesktop.h`
- **Purpose:** Declares RemoteDesktop portal and `RemoteDesktopSession`.
- **Important symbols/config:** `DeviceType` flags, `version()=2`, notify methods for pointer/keyboard/touch, `ConnectToEIS`.
- **Dependencies:** inherits from screencast/session stack.
- **Integration role:** Public DBus contract and session state API.
- **Risks:** Many notify methods trust downstream validation; minimal per-call authorization logic in this layer.
- **Study notes:** Device type and screen-share booleans drive dialog wording and restore checks.

### `sources/desktop/xdg-desktop-portal-kde/src/remotedesktopdialog.cpp`
- **Purpose:** Builds permission dialog and user-visible descriptive text for remote desktop privileges.
- **Important symbols/config:** `buildMainText`, `buildRequestDescription`, `buildNotificationDescription`, `allowRestore`.
- **Dependencies:** `QuickDialog`, localization, `Utils::applicationName`.
- **Integration role:** UI wording source for both prompt and ongoing notification content.
- **Risks:** Description is markdown-like bullet text; frontend must render as expected.
- **Study notes:** Good single source for privilege text consistency.

### `sources/desktop/xdg-desktop-portal-kde/src/remotedesktopdialog.h`
- **Purpose:** Declaration for remote desktop consent dialog.
- **Important symbols/config:** static text builders; ctor parameters include device/screen/persist.
- **Dependencies:** remotedesktop/screencast/output model headers.
- **Integration role:** Typed wrapper around QML component.
- **Risks:** `selectedOutputs()` declared but not implemented/used here (legacy artifact risk).
- **Study notes:** Cross-check header/implementation drift.

### `sources/desktop/xdg-desktop-portal-kde/src/request.cpp`
- **Purpose:** Implements per-request virtual DBus object with closable request semantics.
- **Important symbols/config:** registers virtual object on request handle path; handles `org.freedesktop.impl.portal.Request.Close`.
- **Dependencies:** `QDBusVirtualObject`, session bus.
- **Integration role:** Lets portal clients close pending dialogs via standard request path.
- **Risks:** Registration failure silently self-destructs request object; caller must tolerate missing close channel.
- **Study notes:** Introspection string is hardcoded minimal interface.

### `sources/desktop/xdg-desktop-portal-kde/src/request.h`
- **Purpose:** Declaration + convenience template helpers to bind request close to dialog reject (and optional session close).
- **Important symbols/config:** `makeClosableDialogRequest*` templates.
- **Dependencies:** `Session`.
- **Integration role:** Reused by almost all async dialog-based portal methods.
- **Risks:** Template expects dialog type exposes `reject()`.
- **Study notes:** Good choke point for request-close behavior changes.

### `sources/desktop/xdg-desktop-portal-kde/src/restoredata.cpp`
- **Purpose:** Serialization of `RestoreData` over DBus.
- **Important symbols/config:** payload `QVariantMap` serialized into `QByteArray` via `QDataStream`, wrapped in `QDBusVariant`.
- **Dependencies:** Qt DBus + data stream.
- **Integration role:** Shared persist/restore token payload for screencast/remote/inputcapture.
- **Risks:** Binary payload format/versioning must stay compatible; no checksum/validation.
- **Study notes:** Version guard currently external (`currentRestoreDataVersion()`).

### `sources/desktop/xdg-desktop-portal-kde/src/restoredata.h`
- **Purpose:** Defines restore payload schema.
- **Important symbols/config:** `session`, `version`, `payload`; `currentRestoreDataVersion()=1`.
- **Dependencies:** QVariantMap and DBus operators.
- **Integration role:** Standardized persistence envelope across portals.
- **Risks:** Version bump requires coordinated compatibility path.
- **Study notes:** Keep payload keys namespaced/consistent per portal.

### `sources/desktop/xdg-desktop-portal-kde/src/screencast.cpp`
- **Purpose:** Implements ScreenCast portal session creation, source selection, dialog flow, stream startup, restore support, and session tray UI behavior.
- **Important symbols/config:** `WindowRestoreInfo`, `levenshteinDistance/tryMatchWindows`, `continueStartAfterDialog`, `inhibitionsEnabled`, `ScreenCastSession::setStreams`.
- **Dependencies:** WaylandIntegration streaming API, NotificationInhibition, Request/RestoreData, `ScreenChooserDialog`, KStatusNotifierItem.
- **Integration role:** Core screen/window/region/virtual capture backend for portal requests; also base for remote desktop sharing.
- **Risks:** Restore matching for windows is heuristic; persistence validation can fail on environment drift; stream startup errors collapse whole request.
- **Study notes:** RemoteDesktop reuses this stack; understanding `ScreenCastSession` is key for both features.

### `sources/desktop/xdg-desktop-portal-kde/src/screencast.h`
- **Purpose:** Declares ScreenCast portal and `ScreenCastSession`.
- **Important symbols/config:** source/cursor/persist enums, `version()=4`, `AvailableSourceTypes` and `AvailableCursorModes`.
- **Dependencies:** `Session`, `waylandintegration.h`.
- **Integration role:** DBus contract + session state container for active streams.
- **Risks:** Default `types=Any` later normalized to `Monitor`; behavior depends on option parsing.
- **Study notes:** `ScreenCastSession` encapsulates both portal option state and UI indicator state.

### `sources/desktop/xdg-desktop-portal-kde/src/screencasting.cpp`
- **Purpose:** Wayland protocol wrapper for creating screencast streams from outputs/windows/regions/virtual outputs.
- **Important symbols/config:** `ScreencastingStreamPrivate` callbacks (`created/closed/failed`), metadata population (`source_type`, size/position), protocol version branch for virtual output description.
- **Dependencies:** generated Wayland protocol classes (`qwayland-zkde-screencast-unstable-v1.h`), KWayland window types, QPA native screen output handle.
- **Integration role:** Lowest-level stream factory used by `WaylandIntegration`/portal flows.
- **Risks:** Hard dependency on Wayland compositor protocol support; typo in comment “naems”; missing output handle returns null stream.
- **Study notes:** Metadata contract is consumed upstream for portal stream result maps.

### `sources/desktop/xdg-desktop-portal-kde/src/screencasting.h`
- **Purpose:** Public C++ API for screencasting protocol wrapper and stream object.
- **Important symbols/config:** `Screencasting::CursorMode`, stream creation methods, `nodeid()/geometry()/metaData()`.
- **Dependencies:** Qt/KWayland types.
- **Integration role:** Abstraction boundary between protocol backend and portal/session code.
- **Risks:** Lifecycle management via scoped private pointers; callers must handle failed/null stream creation.
- **Study notes:** Signals are essential for stream lifecycle cleanup (`closed`).

### `sources/desktop/xdg-desktop-portal-kde/src/screenchooserdialog.cpp`
- **Purpose:** Dialog controller for selecting outputs/windows/region/virtual source in screencast flows.
- **Important symbols/config:** `FilteredWindowModel` (filters taskbar/switcher/self windows), dynamic props (`outputsModel`, `windowsModel`, `mainText`), region-selection override in `accept()`.
- **Dependencies:** `OutputsModel`, KWayland `PlasmaWindowModel`, `SelectionEditor`, `WaylandIntegration`, `QuickDialog`.
- **Integration role:** Main user interaction point for ScreenCast source authorization.
- **Risks:** Text logic is complex and branchy; model pointers are retrieved from dynamic window properties; region flow re-presents dialog on cancel.
- **Study notes:** Signature parity note with `OutputsModel::geometryIntersects` is intentional and fragile.

### `sources/desktop/xdg-desktop-portal-kde/src/screenchooserdialog.h`
- **Purpose:** Declares screen chooser dialog API.
- **Important symbols/config:** `selectedOutputs/windows/region`, `allowRestore()`, `accept()` override, `clearSelection` signal.
- **Dependencies:** screencast/output/KWayland types.
- **Integration role:** Typed result extraction for screencast start.
- **Risks:** Region state is mutable side channel (`m_region`) set only in region flow.
- **Study notes:** Used directly in delayed reply lambda in `ScreenCastPortal::Start`.

### `sources/desktop/xdg-desktop-portal-kde/src/screenshot.cpp`
- **Purpose:** Implements Screenshot portal (`Screenshot` and `PickColor`).
- **Important symbols/config:** DBus marshalling for `ColorRGB` and `QColor`; interactive vs non-interactive screenshot flow; saves PNG to Pictures path with timestamp name.
- **Dependencies:** `ScreenshotDialog`, `Request`, KWin ColorPicker DBus endpoint.
- **Integration role:** User-mediated screen capture/color pick service for sandboxed apps.
- **Risks:** Always writes to default Pictures dir; filename collision unlikely but possible; non-interactive branch bypasses delayed-reply path.
- **Study notes:** `createReply` helper centralizes image-null/save-failure mapping.

### `sources/desktop/xdg-desktop-portal-kde/src/screenshot.h`
- **Purpose:** Screenshot DBus adaptor declaration.
- **Important symbols/config:** `version()=2`, `ColorRGB` struct, slots `Screenshot` and `PickColor`.
- **Dependencies:** DBus adaptor.
- **Integration role:** Portal interface declaration.
- **Risks:** None beyond implementation behavior.
- **Study notes:** `PickColor` returns structured RGB doubles for cross-DE parity.

### `sources/desktop/xdg-desktop-portal-kde/src/screenshotdialog.cpp`
- **Purpose:** Implements screenshot acquisition dialog + KWin ScreenShot2 capture pipeline.
- **Important symbols/config:** pipe-based pixel transfer (`pipe2`, `poll`, `readData`), `takeScreenshot()` method selecting capture mode, async `QtConcurrent::run(readImage, ...)`.
- **Dependencies:** `QuickDialog`, KWin ScreenShot2 DBus API, POSIX fd ops, Qt Concurrent.
- **Integration role:** Backend for screenshot portal UI and non-interactive mode.
- **Risks:** Manual fd handling/timeouts; metadata-trusted image allocation; capture timeout fixed at 30s.
- **Study notes:** Good example of DBus+fd streaming and delayed UI preview update via property.

### `sources/desktop/xdg-desktop-portal-kde/src/screenshotdialog.h`
- **Purpose:** Declares screenshot dialog wrapper.
- **Important symbols/config:** `Flags`, `ScreenshotType`, `takeScreenshotInteractive/NonInteractive`, `failed` signal.
- **Dependencies:** `QuickDialog`, `QFuture`, `QImage`.
- **Integration role:** Exposes screenshot result and async capture triggers to portal layer/QML.
- **Risks:** Capture failures signaled but caller behavior varies by mode.
- **Study notes:** Non-interactive waits synchronously on future.

### `sources/desktop/xdg-desktop-portal-kde/src/session.cpp`
- **Purpose:** Base session object implementation with DBus registration, global registry map, and close signaling.
- **Important symbols/config:** static `sessionList` map, `SessionAdaptor`, `close()` emits `org.freedesktop.impl.portal.Session.Closed`.
- **Dependencies:** DBus, generated session adaptor, shared portal/session infrastructure.
- **Integration role:** Common lifecycle backbone for all portal session types.
- **Risks:** Global map keyed by path; assumes uniqueness and single-threaded access patterns.
- **Study notes:** `close()` both emits DBus signal and internal `closed()` for cleanup hooks.

### `sources/desktop/xdg-desktop-portal-kde/src/session.h`
- **Purpose:** Declares abstract base class for portal sessions.
- **Important symbols/config:** `SessionType` enum, static typed `getSession<T>()`, `version()=2`, `Close()` DBus entrypoint.
- **Dependencies:** QObject/DBus types.
- **Integration role:** Shared API for screencast/remotedesktop/inputcapture/etc.
- **Risks:** Lifetime and ownership decentralized in derived classes.
- **Study notes:** `isValid()` guards DBus registration success.

### `sources/desktop/xdg-desktop-portal-kde/src/settings.cpp`
- **Purpose:** Implements Settings portal with multiple modules (`org.freedesktop.appearance`, `org.kde.VirtualKeyboard`, `org.kde.TabletMode`, `org.kde.kdeglobals`).
- **Important symbols/config:** `groupMatches()` wildcard logic; module classes deriving `SettingsModule`; `SettingChanged` forwarding; DBus marshalling for `AccentColorArray`.
- **Dependencies:** KConfig/KConfigWatcher, Qt palette change signals, generated KWin DBus interfaces for virtual keyboard/tablet mode.
- **Integration role:** Unified read/readall and change-signal bridge from KDE system settings into portal API.
- **Risks:** Pattern matching (`startsWith` etc.) may match broader groups than expected; some settings branches are TODO; environment variable side effect (`BREEZE_IS_TABLET_MODE`).
- **Study notes:** Strong module separation; easiest extension point is adding another `SettingsModule`.

### `sources/desktop/xdg-desktop-portal-kde/src/settings.h`
- **Purpose:** Declares settings portal and pluggable module abstraction.
- **Important symbols/config:** `SettingsModule` virtual interface (`group/readAll/read`), portal `version()=1`, `SettingChanged` signal.
- **Dependencies:** `DesktopPortal`, `dbushelpers.h` (`VariantMapMap`).
- **Integration role:** Structure for aggregating heterogeneous settings namespaces behind one portal.
- **Risks:** Module order may affect overlapping group-prefix resolution in `Read`.
- **Study notes:** `Read` dispatch is first-prefix-match behavior.

### `sources/desktop/xdg-desktop-portal-kde/src/usb.cpp`
- **Purpose:** Implements USB portal `AcquireDevices` dialog and result filtering.
- **Important symbols/config:** local `Device` gadget with `id/writable/properties`; DBus tuple list registration; returns accepted devices with writable flag.
- **Dependencies:** `QuickDialog`, `Request`, `Utils::applicationName`, Qt DBus cast helpers.
- **Integration role:** User consent gate for device access requests.
- **Risks:** Calls `Utils::setParentWindow(dialog->windowHandle(), ...)` before `create()`, so handle is likely null and parenting may be ineffective; no explicit use of `options`.
- **Study notes:** Device property extraction depends on nested variant map schema from caller.

### `sources/desktop/xdg-desktop-portal-kde/src/usb.h`
- **Purpose:** Declares USB portal adaptor.
- **Important symbols/config:** `version()=1`, slot `AcquireDevices(...)` with device tuple list.
- **Dependencies:** DBus adaptor.
- **Integration role:** Entry point for USB permission prompts.
- **Risks:** Complex tuple signature may be brittle across language bindings.
- **Study notes:** Verify DBus type registration remains aligned with introspection.

### `sources/desktop/xdg-desktop-portal-kde/src/userinfodialog.cpp`
- **Purpose:** Builds user-info sharing consent dialog with cached account details.
- **Important symbols/config:** `UserDetails` caches AccountsService fields (`iconFile`, `realName`, `userName`); fallback avatar generation via icon loader.
- **Dependencies:** AccountsService DBus interface, `QuickDialog`, `KService`, icon/theme APIs.
- **Integration role:** UI for UserInfo portal-like flows requiring identity disclosure.
- **Risks:** Depends on system bus Accounts service availability; fallback URI logic warns about symlink/canonicalization mismatch.
- **Study notes:** Good cache pattern prevents repeated DBus property lookups per dialog.

### `sources/desktop/xdg-desktop-portal-kde/src/userinfodialog.h`
- **Purpose:** Declaration for user info consent dialog.
- **Important symbols/config:** getters `id()/name()/image()`, unique_ptr to `UserDetails`.
- **Dependencies:** `QuickDialog`.
- **Integration role:** Typed access to dialog-provided identity fields.
- **Risks:** None obvious.
- **Study notes:** Copy/move disabled to preserve unique ownership semantics.

### `sources/desktop/xdg-desktop-portal-kde/src/utils.cpp`
- **Purpose:** Shared utility helpers for parent-window binding, app name resolution, and no-streaming warning dialogs.
- **Important symbols/config:** `setParentWindow(QWidget*/QWindow*)` supporting `x11:` and `wayland:` handles; `applicationName()` reads desktop entries; `warnNoStreaming()` context struct.
- **Dependencies:** `KWindowSystem`, `QSettings`, `QStandardPaths`, `QMessageBox`.
- **Integration role:** Common UX/plumbing helpers used across many portal methods.
- **Risks:** Desktop file lookup may return empty/incorrect names; parent-window parsing is string-based and fragile to malformed handles.
- **Study notes:** Useful for cross-portal consistency in dialog parenting and app labeling.

### `sources/desktop/xdg-desktop-portal-kde/src/utils.h`
- **Purpose:** Declares shared utility API and `DialogResult` enum.
- **Important symbols/config:** `DialogResult::{Accepted,Rejected}`, `WarningContext`.
- **Dependencies:** forward-declared `QWidget/QWindow`.
- **Integration role:** Lightweight shared contract for dialog and messaging helpers.
- **Risks:** Global helper surface can accumulate unrelated concerns.
- **Study notes:** `DialogResult` underpins many delayed DBus reply lambdas.

### `sources/desktop/xdg-desktop-portal-kde/src/wallpaper.cpp`
- **Purpose:** Implements Wallpaper portal `SetWallpaperURI` for desktop/lockscreen/both with optional preview dialog.
- **Important symbols/config:** helpers `setDesktopBackground()`, `setLockScreenBackground()`, `setWallpaper()`, option keys `set-on` and `show-preview`.
- **Dependencies:** PlasmaShell DBus `setWallpaper`, `KConfig` (`kscreenlockerrc`), `QuickDialog`, `Request`.
- **Integration role:** Applies wallpaper changes across KDE components through portal request.
- **Risks:** `parent_window` is logged but not used for dialog parenting; URI validity checked but flow does not early-return after invalid URL branch; lockscreen config write assumes schema stability.
- **Study notes:** Desktop update is async per screen; lockscreen write is config-only side effect.

### `sources/desktop/xdg-desktop-portal-kde/src/wallpaper.h`
- **Purpose:** Declares wallpaper portal adaptor and `WallpaperLocation` namespace enum.
- **Important symbols/config:** DBus interface `org.freedesktop.impl.portal.Wallpaper`; slot `SetWallpaperURI`.
- **Dependencies:** DBus adaptor, QML enum exposure (`Q_NAMESPACE`, `QML_ELEMENT`).
- **Integration role:** Interface contract for wallpaper requests.
- **Risks:** No version property declared here unlike many other portals.
- **Study notes:** Location enum is shared between C++ logic and QML dialog.

