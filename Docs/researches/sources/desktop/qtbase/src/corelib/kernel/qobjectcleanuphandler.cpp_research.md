# Research: sources/desktop/qtbase/src/corelib/kernel/qobjectcleanuphandler.cpp

Source group: `group-014224-57038f7a9ae2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/kernel/qobject_p_p.h`
- **Purpose:** Private internal data structures for `QObject` signal-slot connection storage and lifecycle; explicitly non-API but exposed for specialized tooling.
- **Important symbols/config:** `QObjectPrivate::ConnectionList`, `TaggedSignalVector` (pointer tagging), `Connection`, `SignalVector`, `ConnectionData`, `Sender`; atomic fields and bitfields encode connection type/flags.
- **Dependencies:** `qalloc.h`, `qobject.h`, `qobject_p.h`, Qt atomics, manual allocation (`fittedMalloc`, `sizedFree`), lock discipline expected from callers.
- **Integration role:** Backbone used by `qobject.cpp` for connect/disconnect/emit bookkeeping, orphan cleanup, signal vector growth, and sender-stack tracking during emission.
- **Risks:** Complex lock/refcount invariants; pointer tagging and manual memory relocation are fragile; orphan cleanup races if lock policy misuse; assumptions around trivial copyability/relocatability are critical.
- **Study notes:** Trace `removeConnection`, `cleanOrphanedConnectionsImpl`, and emission path in `qobject.cpp`; map when `currentConnectionId` changes and how it gates activation during teardown.

## `sources/desktop/qtbase/src/corelib/kernel/qobjectcleanuphandler.cpp`
- **Purpose:** Implements `QObjectCleanupHandler`, a utility to track foreign-owned `QObject`s and delete them on handler clear/destruction.
- **Important symbols/config:** `add`, `remove`, `clear`, `isEmpty`, private slot `objectDestroyed`; uses old-style `SIGNAL`/`SLOT` macros.
- **Dependencies:** `QObject` signal `destroyed(QObject*)`, internal `QObjectList` container, moc-generated slot glue.
- **Integration role:** Higher-level lifetime helper in object model; complements `QPointer` by offering batch ownership cleanup semantics.
- **Risks:** `clear()` deletes tracked objects directly; reentrancy depends on `objectDestroyed` removing entries correctly; list is linear (`indexOf`/`removeAt` cost).
- **Study notes:** Verify behavior when an object is both externally deleted and still tracked; check whether duplicate `add()` is intentionally allowed (it appears to be).

## `sources/desktop/qtbase/src/corelib/kernel/qobjectcleanuphandler.h`
- **Purpose:** Public class declaration for cleanup handler API.
- **Important symbols/config:** `QObjectCleanupHandler : QObject`, `Q_OBJECT`, methods `add/remove/clear/isEmpty`, storage `QObjectList cleanupObjects`.
- **Dependencies:** Qt object system/moc.
- **Integration role:** Exposes a small lifecycle utility in QtCore objectmodel.
- **Risks:** No d-pointer yet (`### move into d pointer` comment), so ABI/layout pressure is visible.
- **Study notes:** Pair with cpp for signal hookup semantics; compare with `QPointer` docs for intended usage boundaries.

## `sources/desktop/qtbase/src/corelib/kernel/qobjectdefs.h`
- **Purpose:** Core meta-object declarations/macros (`SIGNAL`, `SLOT`, `QMetaObject`, invoke/connect templates).
- **Important symbols/config:** Meta macros (`QMETHOD_CODE/QSLOT_CODE/QSIGNAL_CODE`), `QMetaObject` API, old-style `QGenericArgument` compatibility (Qt < 7), templated `invokeMethod`, `QMetaObject::Connection`, `qReturnArg`.
- **Dependencies:** `qobjectdefs_impl.h`, metatype interfaces, `qtmetamacros.h`, template traits and callable plumbing.
- **Integration role:** Central header for compile-time and runtime signal/slot invocation and reflection APIs used across QtCore and user code.
- **Risks:** Heavy overload set/SFINAE complexity; subtle behavior differences across Qt version guards; callable allocation path (`new QCallableObject`) relies on later ownership transfer.
- **Study notes:** Follow `invokeMethodImpl` and `connectImpl` in implementation files; track overload resolution rules for functor vs string-based forms.

## `sources/desktop/qtbase/src/corelib/kernel/qobjectdefs_impl.h`
- **Purpose:** Internal template machinery for function traits, argument compatibility checks, callable slot wrappers, and slot-object lifetime.
- **Important symbols/config:** `FunctionPointer`, `Callable`, `CheckCompatibleArguments`, `countMatchingArguments`, `QSlotObjectBase`, `QCallableObject`, `ContextTypeForFunctor`, `makeCallableObject`.
- **Dependencies:** `qfunctionaltools_impl.h`, Qt atomics, C++ type traits/metaprogramming, QObject forward declarations.
- **Integration role:** Enables type-safe connect/invoke templates in `qobjectdefs.h`; bridges compile-time callable signatures to runtime slot dispatch.
- **Risks:** Template edge cases can yield hard-to-debug compile errors; narrowing-conversion checks gated by `QT_NO_NARROWING_CONVERSIONS_IN_CONNECT`; manual refcounted polymorphism without virtual methods is sensitive to ABI/call convention changes.
- **Study notes:** Start from `makeCallableObject` and `QSlotObjectBase::call/compare/destroyIfLastRef`; inspect noexcept-specific specializations and member-function pointer branches.

## `sources/desktop/qtbase/src/corelib/kernel/qpermissions.cpp`
- **Purpose:** Shared permission API docs plus common typed-permission implementations and fallback backend behavior.
- **Important symbols/config:** `QPermission::data`, macro `QT_PERMISSION_IMPL_COMMON`, typed classes (`QCameraPermission`, `QMicrophonePermission`, `QBluetoothPermission`, `QLocationPermission`, `QContactsPermission`, `QCalendarPermission`), logging category `lcPermissions`.
- **Dependencies:** `qpermissions.h`, private backend header, `QVariant`, metatype system, debug stream support.
- **Integration role:** Defines cross-platform API semantics and default data layout constraints (small-object inline storage).
- **Risks:** Layout static_asserts enforce strict size/alignment; behavioral differences across platforms are delegated to per-platform backends; default non-supported-platform backend grants permissions optimistically.
- **Study notes:** Correlate each typed permission’s fields with platform mappings in backend files; review warning path for invalid Bluetooth modes.

## `sources/desktop/qtbase/src/corelib/kernel/qpermissions.h`
- **Purpose:** Public permissions API types (`QPermission` wrapper plus typed permission classes).
- **Important symbols/config:** `QPermission` with `QVariant` payload and constrained template constructors/accessors; `QT_PERMISSION` macro generating value-semantic/pimpl-ready typed classes; typed enums for location/calendar/contacts/bluetooth.
- **Dependencies:** metatype/variant/shared-data headers, `QT_REQUIRE_CONFIG(permissions)`.
- **Integration role:** API boundary consumed by `QCoreApplication::checkPermission/requestPermission` and platform backends.
- **Risks:** Type-erasure via `QVariant` means runtime type checks; union `U` in typed classes requires strict copy/move behavior and compatibility with size asserts in cpp.
- **Study notes:** Track `is_permission_v` mechanism (`QtPermissionHelper`) and how private backends interpret `permission.type().id()`.

## `sources/desktop/qtbase/src/corelib/kernel/qpermissions_android.cpp`
- **Purpose:** Android backend mapping Qt typed permissions to Android manifest/runtime permission strings and async request flow.
- **Important symbols/config:** `nativeLocationPermission`, `nativeBluetoothPermission`, `nativeStringsFromPermission`, `getCombinedStatus`, `g_permissionStatusHash`, backend `checkPermission/requestPermission`.
- **Dependencies:** `QtAndroidPrivate` permission APIs/futures, SDK version checks, `qApp` event context.
- **Integration role:** Implements `QPermissions::Private` platform hooks for Android; handles multi-string permissions and API-level policy nuances.
- **Risks:** Cached undetermined/denied logic (`g_permissionStatusHash`) is subtle; multi-permission aggregation can mask partial grants; API-level behavior changes need continuous maintenance.
- **Study notes:** Pay attention to background location split (API 29/30+) and Bluetooth mode mapping (API <31 vs >=31).

## `sources/desktop/qtbase/src/corelib/kernel/qpermissions_darwin.mm`
- **Purpose:** Darwin backend using permission plugins discovered at runtime.
- **Important symbols/config:** global `QFactoryLoader` for `/permissions`, `permissionPlugin()` lookup by permission type name in plugin metadata, deny-on-missing-plugin behavior.
- **Dependencies:** plugin system (`qfactoryloader_p`), app lifecycle (`qcoreapplication_p`), logging category.
- **Integration role:** Delegates permission checks/requests to platform-specific plugin implementations instead of hardcoded logic.
- **Risks:** Plugin metadata mismatch causes hard deny; shutdown phase cannot query loader; mutex-protected global lookup may serialize calls.
- **Study notes:** Inspect plugin metadata schema (`Permissions` array) and actual Darwin permission plugin implementations for concrete status mapping.

## `sources/desktop/qtbase/src/corelib/kernel/qpermissions_harmony.cpp`
- **Purpose:** OpenHarmony (OHOS) backend mapping typed permissions to `ohos.permission.*` strings and helper-mediated request flow.
- **Important symbols/config:** global helper pointer `s_permissionsHelper`, `ohosPermissionStrings`, `requestPermissionsFromUser`, exported setter `qt_setQOhosPermissionsHelper`.
- **Dependencies:** `QOhosPermissionsHelper` private API, `QCoreApplication` instance, callback chaining.
- **Integration role:** Implements OHOS checks and two-stage request (dialog then settings if needed).
- **Risks:** Global raw helper pointer lifecycle/thread-safety assumptions; “Undetermined” handling may depend on helper semantics; contacts permission comment notes restricted privilege requirements.
- **Study notes:** Validate who initializes `s_permissionsHelper` and when; inspect helper contract for `dialogShown` and settings escalation behavior.

## `sources/desktop/qtbase/src/corelib/kernel/qpermissions_p.h`
- **Purpose:** Private interface for permission backends and permission plugins.
- **Important symbols/config:** `QPermissions::Private::PermissionCallback`, backend hook declarations, logging category export, `QPermissionPlugin` abstract base, interface IID macro.
- **Dependencies:** `qpermissions.h`, private global header, logging, `QObject`, `std::function`.
- **Integration role:** Shared contract used by platform-specific backend translation units and plugin loader path (Darwin).
- **Risks:** Private header is unstable by design; plugin IID versioning controls compatibility.
- **Study notes:** Treat as seam: public API above, backend implementations below.

## `sources/desktop/qtbase/src/corelib/kernel/qpermissions_wasm.cpp`
- **Purpose:** WebAssembly backend integrating browser Permissions/Media/Geolocation APIs via Emscripten bindings.
- **Important symbols/config:** permission name/state constants, bootstrap check (`Q_CONSTRUCTOR_FUNCTION`), `permissionStatuses` hash, media request path, geolocation request queue and async callbacks (`qtLocationSuccess/qtLocationError`).
- **Dependencies:** `qstdweb` promises, `emscripten::val/bind`, browser globals (`navigator.permissions`, `mediaDevices`, `geolocation`), Qt timers/logging.
- **Integration role:** Implements asynchronous permission checks/requests and internal status caching for WASM targets.
- **Risks:** Browser API differences and unsupported permissions; global queue/state (`processingLocationRequest`) for geolocation serialization; optimistic/derived status transitions from JS error codes.
- **Study notes:** Examine constraints passed to `getUserMedia` (camera path currently also sets audio); verify startup permission probing behavior across browsers.

## `sources/desktop/qtbase/src/corelib/kernel/qpointer.h`
- **Purpose:** `QPointer<T>` guarded pointer template that auto-nulls when tracked `QObject` is destroyed.
- **Important symbols/config:** wraps `QWeakPointer<QObjectType>`, conversion constructors/assignments (since 6.6+), pointer-like operators, equality-comparison helpers, `qPointerFromVariant`.
- **Dependencies:** `qsharedpointer.h`, QObject lifetime tracking internals, comparison macro utilities.
- **Integration role:** Safe non-owning pointer for QObject graphs where ownership is external.
- **Risks:** Not ownership-managing; dereference still unsafe without null check; semantics depend on QObject destruction phase timing.
- **Study notes:** Compare with `QObjectCleanupHandler` for bulk tracking/deletion use-cases; inspect QWidget-destruction nuance in qdoc.

## `sources/desktop/qtbase/src/corelib/kernel/qpointer.qdoc`
- **Purpose:** User-facing docs for `QPointer` behavior, API, and migration notes.
- **Important symbols/config:** documents equality compatibility rules, conversion ops, lifecycle guarantees, and QWidget behavior change since Qt5.
- **Dependencies:** qdoc system, snippets.
- **Integration role:** Clarifies intended usage: store over time, pass as raw pointer to APIs, no pointer arithmetic.
- **Risks:** Misuse risk if interpreted as smart ownership pointer; widget-destruction timing caveat can surprise legacy code.
- **Study notes:** Use as contract reference when reviewing code relying on destruction ordering.

## `sources/desktop/qtbase/src/corelib/kernel/qpoll.cpp`
- **Purpose:** Emulation of `poll()` semantics using `select()` for platforms/configurations without native poll.
- **Important symbols/config:** mask translation macros, helpers `qt_poll_prepare/sweep/examine_ready_read/is_bad_fd/mark_bad_fds`, public `qt_poll`.
- **Dependencies:** Unix socket/file APIs (`select`, `recv(MSG_PEEK)`, `fcntl`), `qcore_unix_p.h`, RTEMS conditional support.
- **Integration role:** Low-level event waiting utility in QtCore Unix plumbing.
- **Risks:** `FD_SETSIZE` limits, imperfect poll-vs-select semantic mapping, repeated EBADF recovery loop complexity, socket-read probing edge cases.
- **Study notes:** Review how HUP/ERR mapping is inferred from `recv` outcomes; inspect timeout mutation when bad fds are pre-marked.

## `sources/desktop/qtbase/src/corelib/kernel/qpoll_p.h`
- **Purpose:** Private compatibility declarations for `pollfd`, `nfds_t`, and constants when native poll is unavailable.
- **Important symbols/config:** `#ifdef QT_NO_NATIVE_POLL` fallback struct and macros.
- **Dependencies:** private global header, POSIX types (`unistd.h`, `time.h`).
- **Integration role:** Header shim consumed by Unix internals expecting poll-like types.
- **Risks:** Private API instability; constant/value mismatch risk if platform specifics diverge.
- **Study notes:** Read together with `qpoll.cpp`; ensure build config sets `QT_NO_NATIVE_POLL` correctly.

## `sources/desktop/qtbase/src/corelib/kernel/qproperty.cpp`
- **Purpose:** Core implementation of Qt bindable property runtime (binding storage, evaluation, observer graph, delayed notification groups, adaptors, diagnostics).
- **Important symbols/config:** `QPropertyDelayedNotifications`, TLS-ish `QBindingStatus` management via `QThreadData`, `Qt::beginPropertyUpdateGroup/endPropertyUpdateGroup`, `QPropertyBindingPrivate`, `QPropertyBindingData`, `QPropertyObserver`, `QBindingStorage` hash-table storage, `QUntypedBindable` adaptor logic.
- **Dependencies:** `qproperty.h/qproperty_p.h`, QObject private internals, thread primitives, metatype/metaobject, manual allocation and intrusive observer lists.
- **Integration role:** Runtime engine enabling C++ binding semantics for `QProperty`, `QObjectBindableProperty`, computed/compat properties, and generic bindable APIs.
- **Risks:** High complexity around lifetime, recursion, reentrancy, thread affinity, delayed updates, and observer list mutation during callbacks; any invariant break can cause subtle UAF or missed notifications.
- **Study notes:** Study in flows: (1) set binding, (2) dependency capture during evaluation, (3) notification dispatch, (4) grouped-update deferral, (5) QObject adaptor fallback for non-bindable `Q_PROPERTY`.

