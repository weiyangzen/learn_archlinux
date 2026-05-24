# Research: sources/desktop/qtbase/src/corelib/kernel/LICENSE.QEVENTDISPATCHER_CF.txt

Source group: `group-014216-2aad9043b64e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/kernel/LICENSE.QEVENTDISPATCHER_CF.txt`
- **Purpose:** Third-party license text (Apple, 2007–2008) for event-dispatcher-related CF code.
- **Important terms/config:** BSD-3-Clause-style conditions (retain notice, binary notice reproduction, no endorsement with Apple/contributor names).
- **Dependencies/integration role:** Legal dependency for redistribution of related source/binary artifacts.
- **Risks/study notes:** Compliance risk if notices are dropped from source/binary docs; track this file in packaging/license manifests.

## `sources/desktop/qtbase/src/corelib/kernel/qabstracteventdispatcher.cpp`
- **Purpose:** Core implementation for Qt event dispatcher base behavior: timer ID allocation, native event filter chain, and Qt6->Qt7 compatibility shims.
- **Important symbols/config:** `QtTimerIdFreeListConstants`, global `timerIdFreeList`, `fromDuration()`, `QAbstractEventDispatcherPrivate::allocateTimerId/releaseTimerId`, `installNativeEventFilter/removeNativeEventFilter/filterNativeEvent`, `QAbstractEventDispatcherV2` bridge for `QT_VERSION < 7`.
- **Dependencies:** `QThreadData`, `QCoreApplication` internals, `QFreeList`, `QAbstractNativeEventFilter`, chrono durations.
- **Integration role:** Base class used by platform dispatchers; central point for timer registration API evolution and native message filtering.
- **Risks/study notes:** Lifecycle edge cases around global static teardown are explicitly handled (returns timer ID `0` warning path). Native filter list uses `nullptr` tombstones, cleaned on install; reviewers should watch for long-lived filter churn and thread-affinity assumptions.

## `sources/desktop/qtbase/src/corelib/kernel/qabstracteventdispatcher.h`
- **Purpose:** Public API contract for event dispatchers.
- **Important symbols/config:** `Duration` (`std::chrono::nanoseconds`), timer APIs, socket notifier APIs, `aboutToBlock/awake` signals, Qt 6/7 version-gated API split, `QAbstractEventDispatcherV2` transitional class.
- **Dependencies:** `QObject`, `QEventLoop`, `QThread`, `QSocketNotifier`, Qt timer types/IDs.
- **Integration role:** Implemented by platform event dispatchers; consumed by `QObject` timer machinery and app/event-loop code.
- **Risks/study notes:** Dual API surface (int-based vs `Qt::TimerId`/chrono) can cause porting mistakes; watch compile-time `QT_VERSION` branches.

## `sources/desktop/qtbase/src/corelib/kernel/qabstracteventdispatcher_p.h`
- **Purpose:** Private storage/helpers for dispatcher internals.
- **Important symbols/config:** `QAbstractEventDispatcherPrivate` with `eventFilters`, `isV2`, static timer-ID alloc/release helpers.
- **Dependencies:** `QObjectPrivate`, internal Qt headers.
- **Integration role:** Backing d-pointer for public dispatcher classes and compatibility checks (`isV2`).
- **Risks/study notes:** Private header not API-stable; external consumers should avoid tight coupling.

## `sources/desktop/qtbase/src/corelib/kernel/qabstractnativeeventfilter.cpp`
- **Purpose:** Base class implementation for native event filters; destructor auto-unregisters from current dispatcher.
- **Important symbols/config:** `QAbstractNativeEventFilter::~QAbstractNativeEventFilter()` safety check for legacy `d` usage in Qt < 7.
- **Dependencies:** `QAbstractEventDispatcher::instance()`.
- **Integration role:** Hook point for platform-native message interception (MSG/XCB/NSEvent).
- **Risks/study notes:** Destruction-time unregister assumes dispatcher availability; behavior depends on shutdown phase/thread context.

## `sources/desktop/qtbase/src/corelib/kernel/qabstractnativeeventfilter.h`
- **Purpose:** Public abstract interface for native event filtering.
- **Important symbols/config:** pure virtual `nativeEventFilter(const QByteArray&, void*, qintptr*)`; Qt<7 private-member compatibility slot.
- **Dependencies:** Qt namespace types.
- **Integration role:** Implemented by apps/framework layers; installed into dispatcher.
- **Risks/study notes:** API is low-level and platform-typed via `void*`; misuse/casting errors are easy.

## `sources/desktop/qtbase/src/corelib/kernel/qapplicationstatic.h`
- **Purpose:** Defines `Q_APPLICATION_STATIC` macro and holder logic for app-lifetime-bound statics.
- **Important symbols/config:** `QtGlobalStatic::ApplicationHolder`, per-object `guard`/`mutex`, `reset()` on `QCoreApplication::destroyed`, placement-new storage.
- **Dependencies:** `QCoreApplication`, `QGlobalStatic`, atomics/mutex.
- **Integration role:** Enables lazily initialized pseudo-globals that reset with app lifetime (not only process lifetime).
- **Risks/study notes:** Construction occurs under mutex; reentrant initialization can deadlock. Destruction is not fully race-safe by design; callers must avoid access during app teardown.

## `sources/desktop/qtbase/src/corelib/kernel/qapplicationstatic.qdoc`
- **Purpose:** User-facing documentation for `Q_APPLICATION_STATIC`.
- **Important symbols/config:** Threading guarantees, recreation behavior after new `QCoreApplication`, contrast with `Q_GLOBAL_STATIC`.
- **Dependencies:** Documentation references runtime behavior from `qapplicationstatic.h`.
- **Integration role:** Defines expected semantics for library/app developers using app-bound statics.
- **Risks/study notes:** Explicitly warns that access before app creation/after destruction is unsafe; highlights non-thread-safe destruction window.

## `sources/desktop/qtbase/src/corelib/kernel/qassociativeiterable.cpp`
- **Purpose:** Deprecated `QAssociativeIterable`/iterator behavior implementation over QVariant-backed associative containers.
- **Important symbols/config:** key/value retrieval through `QMetaAssociation`, coercion via `QVariantTypeCoercer`, mutation helpers (`setValue`, `insertKey`, `removeKey`).
- **Dependencies:** `qiterable_impl`, `QVariant`, `QMetaAssociation`.
- **Integration role:** Legacy bridge for reflective associative iteration.
- **Risks/study notes:** Deprecated since 6.15; random-access semantics are known broken. Prefer `QMetaAssociation::Iterable`.

## `sources/desktop/qtbase/src/corelib/kernel/qassociativeiterable.h`
- **Purpose:** Declarations/templates for deprecated associative iterable types and iterator adapters.
- **Important symbols/config:** `QAssociativeIterator`, `QAssociativeConstIterator`, `QAssociativeIterable`, specialized `QVariantRef` conversions/assignment, deprecation attributes.
- **Dependencies:** `qiterable.h`, `qvariant.h`, meta-association reflection APIs.
- **Integration role:** Header-only adapter layer for old API consumers.
- **Risks/study notes:** Deprecated path maintained for compatibility; conversion/coercion behavior may hide type mismatches.

## `sources/desktop/qtbase/src/corelib/kernel/qbasictimer.cpp`
- **Purpose:** Low-level repeating timer implementation for `QBasicTimer`.
- **Important symbols/config:** `start(Duration, Qt::TimerType, QObject*)`, `stop()`, negative interval clamping to `1ms`, thread-affinity checks, dispatcher existence checks.
- **Dependencies:** `QAbstractEventDispatcher`, `QThreadData`, `QObjectPrivate`.
- **Integration role:** Lightweight timer primitive used by Qt internals and performance-sensitive code.
- **Risks/study notes:** Starting/stopping from wrong thread warns/fails; stop path releases global timer ID and can warn on unregister failure.

## `sources/desktop/qtbase/src/corelib/kernel/qbasictimer.h`
- **Purpose:** Public `QBasicTimer` API and inline overloads.
- **Important symbols/config:** move-only semantics, `id()` (`Qt::TimerId`), obsolete `timerId()`, chrono/int overloads with version guards.
- **Dependencies:** `QAbstractEventDispatcher::Duration`, Qt timer types.
- **Integration role:** Simple RAII-ish timer handle over QObject timer events.
- **Risks/study notes:** Destructor auto-stops active timer; API migration from int/ms to chrono/ns can trip older code.

## `sources/desktop/qtbase/src/corelib/kernel/qbindingstorage.h`
- **Purpose:** Internal storage surface for Qt property binding metadata/dependency tracking.
- **Important symbols/config:** `QBindingStatus`, `QBindingStorage`, `registerDependency`, `bindingData(...)`, thread/batch-update fields in status.
- **Dependencies:** Qt property internals (`QPropertyBindingData`, `QUntypedPropertyData`, `QObjectPrivate`).
- **Integration role:** Core infra for binding evaluation state and dependency registration in QObject/property system.
- **Risks/study notes:** Header declares complex lifecycle/thread behavior without implementation here; thread-move/reset correctness should be validated in corresponding `.cpp`.

## `sources/desktop/qtbase/src/corelib/kernel/qcfsocketnotifier.cpp`
- **Purpose:** CoreFoundation-backed socket notifier implementation for Apple run loops.
- **Important symbols/config:** `qt_mac_socket_callback`, runloop source add/remove helpers, `QCFSocketNotifier::register/unregister/removeSocketNotifiers`, `enableSocketNotifiers` observer.
- **Dependencies:** CoreFoundation (`CFSocket`, `CFRunLoop`), `QSocketNotifier`, `QCoreApplication`, `QThread`.
- **Integration role:** Platform backend used by event dispatchers on macOS/iOS for socket readiness integration.
- **Risks/study notes:** Explicit race handling when callbacks arrive after disabling; strict same-thread checks; unsupported `QSocketNotifier::Exception` on iOS.

## `sources/desktop/qtbase/src/corelib/kernel/qcfsocketnotifier_p.h`
- **Purpose:** Private declarations/data structures for CF socket notifier backend.
- **Important symbols/config:** `MacSocketInfo`, `MacSocketHash`, callback typedef `MaybeCancelWaitForMoreEventsFn`, `QCFSocketNotifier` internals.
- **Dependencies:** CoreFoundation, `QAbstractEventDispatcher`, `QHash`.
- **Integration role:** Internal contract shared with platform event dispatcher implementation.
- **Risks/study notes:** Private ABI only; raw pointer ownership (`MacSocketInfo*`) requires careful cleanup sequencing.

## `sources/desktop/qtbase/src/corelib/kernel/qchronotimer.cpp`
- **Purpose:** High-level chrono-native timer class (`QChronoTimer`) implementation.
- **Important symbols/config:** `start/stop`, `timerEvent`, bindable properties (`active`, `interval`, `singleShot`, `timerType`), negative interval clamp to `1ms`, restart behavior on interval change.
- **Dependencies:** `QTimerPrivate`, `QObject` timer API, `QAbstractEventDispatcher::remainingTime`, `QProperty` infrastructure.
- **Integration role:** Modern alternative to `QTimer` with nanosecond API and large range.
- **Risks/study notes:** Must start/stop in owning thread; restart on interval change changes timer ID; remaining time depends on dispatcher availability.

## `sources/desktop/qtbase/src/corelib/kernel/qchronotimer.h`
- **Purpose:** Public `QChronoTimer` declaration and properties.
- **Important symbols/config:** chrono-based properties, `callOnTimeout` templated convenience, deleted inherited `startTimer/killTimer` overloads to enforce API.
- **Dependencies:** `QObject`, `QProperty`, `QTimerPrivate`.
- **Integration role:** User-facing timer object tied to event loop and QObject signaling.
- **Risks/study notes:** Deleted low-level APIs prevent misuse but can surprise subclass/legacy patterns.

## `sources/desktop/qtbase/src/corelib/kernel/qcore_foundation.mm`
- **Purpose:** Apple platform conversion glue between Qt types and CF/NS types.
- **Important symbols/config:** converters for `QByteArray`, `QString/QStringView`, `QUuid`, `QUrl`, `QDateTime`, `QTimeZone`, and geometry types (`QRectF/QPointF/QSizeF`).
- **Dependencies:** CoreFoundation/Foundation, optional timezone private backend.
- **Integration role:** Shared interoperability layer for Apple-specific integrations.
- **Risks/study notes:** Several “raw/no-copy” converters transfer lifetime responsibility to caller; misuse can create dangling data views.

## `sources/desktop/qtbase/src/corelib/kernel/qcore_mac.mm`
- **Purpose:** Broad macOS/iOS runtime utilities: logging, ObjC bridging, autorelease pools, OS version checks, Mach-O version parsing, sandbox/entitlement helpers.
- **Important symbols/config:** `AppleUnifiedLogger`, `QMacAutoReleasePool`, `qt_apple_sharedApplication`, `qt_mac_sipConfiguration`, `qt_apple_isSandboxed`, `QMacVersion`, KVO/notification observer helpers.
- **Dependencies:** AppKit/UIKit, CoreFoundation/Foundation, os_log/activity, dyld/mach/sysctl/objc runtime, Qt internals.
- **Integration role:** Central Apple runtime support used across QtCore and higher modules.
- **Risks/study notes:** Heavy conditional compilation and weak-import private API paths increase portability complexity; behavior varies by OS version, sandbox, and build flags.

## `sources/desktop/qtbase/src/corelib/kernel/qcore_mac_p.h`
- **Purpose:** Private declarations/macros/templates backing `qcore_mac.mm` and Apple integration.
- **Important symbols/config:** `QCFType`, `QCFString`, `QObjCWeakPointer`, `QMacAutoReleasePool`, logging/activity macros, `QMacNotificationObserver`, `QMacKeyValueObserver`, `QMacVersion`.
- **Dependencies:** Objective-C/CoreFoundation headers, Qt private global APIs.
- **Integration role:** Reusable private utilities for Apple-specific code paths in Qt.
- **Risks/study notes:** Private header, unstable; mixes C++/ObjC bridging and ownership templates, so misuse can cause retain/release bugs.

## `sources/desktop/qtbase/src/corelib/kernel/qcore_ohos.cpp`
- **Purpose:** OpenHarmony (OHOS) bridge runtime for JS-thread/Qt-thread coordination and thread-safe QObject referencing.
- **Important symbols/config:** `QOhosJsThreadOps` singleton registration, `PreQueuingTasksExecutor`, `QtStateImpl`, `QObjectThreadSafeRef`, `invokeInQtThread`, JS callback error logging helpers.
- **Dependencies:** N-API wrappers (`QNapi`), Qt threading/meta-object (`QMetaObject::invokeMethod`), pthread, mutex/deque/shared_ptr.
- **Integration role:** Core infra for async task dispatch and object lifetime-safe cross-thread interactions in OHOS integration layer.
- **Risks/study notes:** Singleton must be registered before use; `QObjectThreadSafeRef::data()` enforces creator-thread access and logs errors on misuse.

## `sources/desktop/qtbase/src/corelib/kernel/qcore_ohos_p.h`
- **Purpose:** Private OHOS API declarations/templates for JS evaluation, enum mapping, thread gateways, and typed thread-safe QObject refs.
- **Important symbols/config:** `QOhosJsState` template helpers (`eval`, enum mappers), `QOhosJsThreadGateway`, `QThreadSafeRef<T>`, `makeProxyWithJsThreadDeleter`.
- **Dependencies:** `qnapi_p.h`, OHOS private common headers, Qt object/thread primitives, STL templates.
- **Integration role:** Contract layer used by OHOS backend components to safely cross JS/Qt boundaries.
- **Risks/study notes:** Template static assertions block leaking N-API values off JS thread; caller must honor ownership/thread assumptions for proxy deleter semantics.

## `sources/desktop/qtbase/src/corelib/kernel/qcore_unix.cpp`
- **Purpose:** Unix-specific utility implementations for signal handling, robust `readlink`, and safe polling with deadlines.
- **Important symbols/config:** `qt_ignore_sigpipe()`, `qt_readlink()`, optional x86/glibc `qt_open64` workaround, `qt_safe_poll()` with EINTR/deadline loop.
- **Dependencies:** POSIX syscalls (`sigaction`, `readlink`, `ppoll/poll/select`), `QDeadlineTimer`, chrono helpers.
- **Integration role:** Low-level reliability helpers used across Unix QtCore code.
- **Risks/study notes:** Timeout recomputation on EINTR is correct but subtle; platform feature matrix (`ppoll/pollts/poll/select`) affects behavior.

## `sources/desktop/qtbase/src/corelib/kernel/qcore_unix_p.h`
- **Purpose:** Private Unix portability header with safe syscall wrappers and time conversion utilities.
- **Important symbols/config:** `QT_EINTR_LOOP`, safe wrappers (`qt_safe_open/pipe/dup/read/write/close/exec*`), `durationToTimespec`, `deadlineToAbstime`, clock-id selection constants.
- **Dependencies:** POSIX headers/APIs, Qt private global config, `QDeadlineTimer`.
- **Integration role:** Canonical internal layer to normalize Unix behavior and avoid FD-leak/signal pitfalls.
- **Risks/study notes:** Wrapper macros redefine common calls (`QT_OPEN/QT_READ/...`); code reviewers should verify call sites use wrappers consistently.

## `sources/desktop/qtbase/src/corelib/kernel/qcore_wasm.cpp`
- **Purpose:** WASM-only conversions between Qt types and JavaScript/Web platform types.
- **Important symbols/config:** `QRectF::fromDOMRect/toDOMRect`, `QString::fromEcmaString/toEcmaString`, wasm32/wasm64 conditional code paths.
- **Dependencies:** Emscripten `val`, DOM/ECMAScript runtime helpers (`stringToUTF16`, `UTF16ToString`).
- **Integration role:** Interop layer for Qt on WebAssembly when bridging DOM/JS APIs.
- **Risks/study notes:** Assertions assume valid JS object types; wasm32 string path uses raw-memory conversion and depends on precise length handling.

