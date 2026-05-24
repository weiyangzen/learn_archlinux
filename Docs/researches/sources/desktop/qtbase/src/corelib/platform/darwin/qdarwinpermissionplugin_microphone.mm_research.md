# Research: sources/desktop/qtbase/src/corelib/platform/darwin/qdarwinpermissionplugin_microphone.mm

Source group: `group-014230-bb9dce2aeea6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/corelib/platform/darwin/qdarwinpermissionplugin.mm`
- Purpose: Base Darwin permission plugin bridge from Qt `QPermissionPlugin` to Objective-C handlers (`QDarwinPermissionHandler`).
- Important symbols/config: `QDarwinPermissionPlugin::requestPermission`, `permissionUpdated` (queued callback delivery), `verifyUsageDescriptions` (checks `Info.plist` keys from handler), default Objective-C handler methods (`Q_UNREACHABLE` for `checkPermission`, deny-by-default `requestPermission`).
- Dependencies: Qt Core permission internals (`QPermission`, `QMetaObject::invokeMethod`, logging category `lcPermissions`), Foundation `NSBundle`.
- Integration role: Common safety/dispatch layer used by concrete permission handlers; enforces usage-description precheck before native request APIs.
- Risks: Missing `Info.plist` usage keys causes immediate denial; FIXME notes indicate entitlement/process verification gaps; callback threading assumptions rely on queued invoke path.
- Study notes: Callback copy + queued invoke is central to avoid lambda lifetime issues and nested-loop/GCD deadlocks on iOS.

### FILE: `sources/desktop/qtbase/src/corelib/platform/darwin/qdarwinpermissionplugin_bluetooth.mm`
- Purpose: Concrete Bluetooth permission handler via `CoreBluetooth`.
- Important symbols/config: `QDarwinBluetoothPermissionHandler`, `CBCentralManager.authorization` mapping, deferred callback queue `std::deque<PermissionCallback>`, usage key `NSBluetoothAlwaysUsageDescription`.
- Dependencies: `CBCentralManager`, `CBCentralManagerDelegate`, Qt logging.
- Integration role: Starts permission flow by creating `CBCentralManager`; resolves pending callbacks in `centralManagerDidUpdateState`.
- Risks: Assumes callback deque non-empty on delegate update (`Q_ASSERT`); unknown native status maps to denied; state-change timing drives response.
- Study notes: Request side effect is manager initialization; permission result comes from delegate state update, not direct API response.

### FILE: `sources/desktop/qtbase/src/corelib/platform/darwin/qdarwinpermissionplugin_calendar.mm`
- Purpose: Calendar permission handling with read/write-mode-aware semantics.
- Important symbols/config: `QCalendarPermission::accessMode()`, `EKAuthorizationStatusWriteOnly` handling, `requestWriteOnlyAccessToEventsWithCompletion` vs `requestFullAccessToEventsWithCompletion`, usage key `NSCalendarsUsageDescription`.
- Dependencies: EventKit (`EKEventStore`), Qt permission value extraction.
- Integration role: Converts EventKit statuses into Qt status with special handling for write-only permission requests.
- Risks: EventKit warnings documented as API noise; ignores completion `error` intentionally; behavior depends on newer EventKit access-mode APIs.
- Study notes: Status is recomputed via `checkPermission` in completion instead of trusting `granted` bool.

### FILE: `sources/desktop/qtbase/src/corelib/platform/darwin/qdarwinpermissionplugin_camera.mm`
- Purpose: Camera permission adapter using AVFoundation.
- Important symbols/config: `QT_DEFINE_PERMISSION_STATUS_CONVERTER(AVAuthorizationStatus)`, compile split by `BUILDING_PERMISSION_REQUEST`, usage key `NSCameraUsageDescription`.
- Dependencies: `AVCaptureDevice` authorization/request APIs, converter template from private header.
- Integration role: One build path provides check/plugin; request path compiled separately to force-load request code when needed.
- Risks: Unknown native enum values fall back to denied via generic converter; build-time macro split can hide missing request symbol issues if misconfigured.
- Study notes: Pattern mirrors microphone plugin; check/request intentionally separated for plugin packaging/link behavior.

### FILE: `sources/desktop/qtbase/src/corelib/platform/darwin/qdarwinpermissionplugin_contacts.mm`
- Purpose: Contacts permission handler via `Contacts` framework.
- Important symbols/config: `currentStatus` maps `CNAuthorizationStatus*`; conditional grant of `CNAuthorizationStatusLimited` on iOS 18+/visionOS; usage key `NSContactsUsageDescription`.
- Dependencies: `CNContactStore`, completion-handler request API, Qt platform version macros.
- Integration role: Maintains lazily-created `CNContactStore` and returns normalized Qt permission statuses.
- Risks: Platform-conditional enum coverage; ignored request errors may obscure real failures beyond user denial.
- Study notes: “Limited” access treated as granted under guarded SDK/platform conditions.

### FILE: `sources/desktop/qtbase/src/corelib/platform/darwin/qdarwinpermissionplugin_location.mm`
- Purpose: Complex location permission handler supporting availability (`WhenInUse`/`Always`) and accuracy (`Approximate`/full) with request queueing.
- Important symbols/config: warm-up constructor `Q_CONSTRUCTOR_FUNCTION(warmUpLocationServices)`, `PermissionRequest` deque, `authorizationStatus` + `accuracyAuthorization` split, usage keys differ by platform (`NSLocationUsageDescription` vs iOS keys), iOS upgrade warning for WhenInUse→Always.
- Dependencies: CoreLocation (`CLLocationManagerDelegate`), Qt logging + permission types (`QLocationPermission`).
- Integration role: Serializes multiple requests, defers callbacks until meaningful authorization updates, and computes final status from both auth and accuracy dimensions.
- Risks: Edge-case callback ordering from CLLocation delegate; relative-status transitions differ across iOS/visionOS/macOS; explicit denial of unsupported visionOS Always.
- Study notes: Most stateful permission plugin in this group; good reference for handling native async APIs with queueing and platform quirks.

### FILE: `sources/desktop/qtbase/src/corelib/platform/darwin/qdarwinpermissionplugin_microphone.mm`
- Purpose: Microphone permission adapter using AVFoundation.
- Important symbols/config: `QT_DEFINE_PERMISSION_STATUS_CONVERTER(AVAuthorizationStatus)`, `BUILDING_PERMISSION_REQUEST` split, usage key `NSMicrophoneUsageDescription`.
- Dependencies: `AVCaptureDevice` audio authorization/request APIs.
- Integration role: Same architecture as camera plugin; integrates into generic Darwin permission plugin system.
- Risks: Same converter fallback-to-denied behavior on unknown enum values; build split requires correct linkage.
- Study notes: Minimal implementation; useful as baseline pattern for simple status/request permissions.

### FILE: `sources/desktop/qtbase/src/corelib/platform/darwin/qdarwinpermissionplugin_p.h`
- Purpose: Private base declarations for Darwin permission plugins and Objective-C handler interface.
- Important symbols/config: `QDarwinPermissionHandler` ObjC interface (check/request/usageDescriptions), `QDarwinPermissionPlugin` Qt class with `permissionUpdated` slot and `verifyUsageDescriptions`.
- Dependencies: Qt private permission API (`qpermissions_p.h`), ObjC bridge macros (`QT_DECLARE_NAMESPACED_OBJC_INTERFACE`).
- Integration role: Contract between per-permission handler implementations and Qt plugin runtime.
- Risks: Private header with no ABI/API stability guarantees; misuse outside intended plugin context can break across Qt versions.
- Study notes: Defines the cross-language seam; concrete plugins mostly fill this interface.

### FILE: `sources/desktop/qtbase/src/corelib/platform/darwin/qdarwinpermissionplugin_p_p.h`
- Purpose: Private-per-plugin scaffolding for generating concrete plugin/handler symbols from `QT_DARWIN_PERMISSION_PLUGIN`.
- Important symbols/config: macro-generated names (`PERMISSION_PLUGIN_*`), `Q_PLUGIN_METADATA` JSON filename composition, request dummy symbol under `BUILDING_PERMISSION_REQUEST`, generic native-status converter template/macros.
- Dependencies: Qt plugin system, base private header above, compile-time macro definitions.
- Integration role: Eliminates boilerplate across camera/microphone/etc plugins and standardizes status mapping.
- Risks: Heavy macro use can obscure compile/link errors; requires correct `QT_DARWIN_PERMISSION_PLUGIN` definition and matching JSON metadata files.
- Study notes: Key to understanding how multiple Darwin permission plugins are produced from one template pattern.

### FILE: `sources/desktop/qtbase/src/corelib/platform/darwin/qdarwinsecurityscopedfileengine.mm`
- Purpose: Sandbox-aware file-engine layer for Apple security-scoped URLs/bookmarks, including persistent bookmark cache and automatic engine substitution.
- Important symbols/config: `SecurityScopedFileEngineHandler` (`QAbstractFileEngineHandler`), `BackgroundLoader<T>` async initialization, global ctor init, entrypoint `qt_apple_urlFromPossiblySecurityScopedURL`, bookmark persistence (`SecurityScopedBookmarks.plist`), lock-protected bookmark map, `SecurityScopedFileEngine` start/stop access lifecycle.
- Dependencies: Qt FS internals (`QFSFileEngine`, `QFileSystemEngine`, legacy engine creation), Apple Foundation/CoreFoundation/NSURL bookmark APIs, sandbox detection `qt_apple_isSandboxed`.
- Integration role: Intercepts file engine creation for paths outside sandbox/bundle, resolves matching security-scoped bookmark (or ancestor path bookmark), and provides scoped access lifetime around file operations.
- Risks: Recursive engine creation guarded by thread-local flag; stale bookmark handling currently removes cache entry and falls back; relative path resolution can fail under sandbox constraints; dual `stopAccessing...` behavior on macOS must stay balanced.
- Study notes: Major 2025 addition focused on persistence and crash-tolerant bookmark saving; central for sandboxed file access continuity across app restarts.

### FILE: `sources/desktop/qtbase/src/corelib/platform/darwin/qdarwinsecurityscopedfileengine_p.h`
- Purpose: Public-QPA declaration exposing conversion helper for possibly security-scoped `NSURL` to `QUrl`.
- Important symbols/config: `Q_CORE_EXPORT QUrl qt_apple_urlFromPossiblySecurityScopedURL(NSURL *url);`.
- Dependencies: `QUrl`, forward-declared `NSURL`.
- Integration role: Expected entrypoint for file dialogs/drag-drop and other URL sources to register URLs with the security-scoped handler.
- Risks: QPA/private-style stability warning applies; callers must ensure Apple object lifetime/threading correctness.
- Study notes: Tiny but critical API surface that feeds bookmark registration into the engine subsystem.

