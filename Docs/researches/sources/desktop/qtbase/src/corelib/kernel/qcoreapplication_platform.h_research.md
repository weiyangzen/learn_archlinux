# Research: sources/desktop/qtbase/src/corelib/kernel/qcoreapplication_platform.h

Source group: `group-014217-ca103e6db38c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qcoreapplication.cpp`
- **Purpose:** Main implementation of `QCoreApplication` lifecycle, event loop entry/exit, event dispatch/posting, startup/cleanup routines, app metadata, translation plumbing, permission request plumbing, and library-path management.
- **Important symbols/configuration:** `QCoreApplication::self` / `g_self`, `QCoreApplicationPrivate::{is_app_running,is_app_closing,eventDispatcher,theMainThread}`, `postEvent/sendPostedEvents/removePostedEvents`, `notify/notifyInternal2/notify_helper`, `qt_call_pre_routines/qt_call_post_routines`, `setuidAllowed`, `attribs` bitfield for `Qt::ApplicationAttribute`, `processEvents` overloads with `QDeadlineTimer`, many `#if` branches (`QT_NO_QOBJECT`, `QT_CONFIG(...)`, OS-specific blocks).
- **Dependencies:** `QThreadData`, `QAbstractEventDispatcher`, `QEventLoop`, `QObjectPrivate`, `QThreadPool`, `QTranslator`, `QPermissions`, `QFactoryLoader`, platform APIs (Win32, Darwin CF, Android JNI, Unix locale/syscalls, WASM).
- **Integration role:** Central runtime coordinator for all QtCore-based apps; bridges platform dispatchers and Qt event system; establishes global app singleton state used across Qt modules.
- **Risks:** Concurrency-sensitive shared state (`self`, posted-event queues, startup/cleanup lists), reentrancy around posted-event recursion, cross-thread event misuse, destruction-time races, security-sensitive setuid handling, behavior differences by platform/Qt version gates.
- **Study notes:** Focus first on call flow `QCoreApplication ctor -> QCoreApplicationPrivate::init() -> exec() -> exit()/quit() -> dtor`; then trace posted-event pipeline and deferred-delete rules; then review platform-specific app path/version and library path recomputation logic.

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qcoreapplication.h`
- **Purpose:** Public API surface for `QCoreApplication` (singleton access, event loop/event delivery, app metadata, translator/library path management, permissions, native interface hooks).
- **Important symbols/configuration:** `qApp` macro, `instance()/instanceExists()`, `exec/processEvents`, `sendEvent/postEvent/sendPostedEvents/removePostedEvents`, properties/signals (`applicationName`, `aboutToQuit`, etc.), `setAttribute/testAttribute`, permission templates, `Q_COREAPP_STARTUP_FUNCTION`, `Q_DECLARE_TR_FUNCTIONS`.
- **Dependencies:** `QObject`/`QEventLoop`/`QDeadlineTimer` (when enabled), `QNativeInterface`, `QPermission`, `QTranslator`, private friendship to GUI/application internals.
- **Integration role:** Contract consumed by nearly all Qt apps/libraries; defines what is stable API vs private internals.
- **Risks:** Heavy conditional API surface (`QT_NO_QOBJECT`, `QT_CONFIG(permission/library)`, Qt 7 behavior changes) can cause subtle source-compat issues.
- **Study notes:** Map each public method to implementation in `qcoreapplication.cpp`; pay attention to deprecated Qt 6 APIs removed in Qt 7 path.

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qcoreapplication_mac.cpp`
- **Purpose:** macOS-specific implementation of `qAppFileName()` using CoreFoundation bundle APIs.
- **Important symbols/configuration:** `CFBundleCopyExecutableURL`, `CFURLCopyFileSystemPath`, canonicalization via `QFileInfo::canonicalFilePath()`.
- **Dependencies:** CoreFoundation bridge utilities (`QCFType`, `QCFString`), filesystem helpers.
- **Integration role:** Supplies canonical executable path used by `QCoreApplication::applicationFilePath()` on Darwin.
- **Risks:** Bundle metadata/path resolution failures can return empty path and trigger fallback logic elsewhere.
- **Study notes:** Compare with Windows and Unix versions to understand platform path resolution hierarchy.

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qcoreapplication_p.h`
- **Purpose:** Private class definition for `QCoreApplicationPrivate`; internal state and helper APIs for lifecycle, dispatching, threading, translation, and argument handling.
- **Important symbols/configuration:** `Type {Tty, Gui}`, `argc/argv` references, `in_exec`, `aboutToQuitEmitted`, static globals (`eventDispatcher`, `theMainThread`, `attribs`, `setuidAllowed`), post-event locking helper struct, translator list + `translateMutex`.
- **Dependencies:** `QObjectPrivate`, `QThreadData`, `QPostEventList`, `QReadWriteLock`, `QTranslator`, optional command line parser and platform helpers.
- **Integration role:** Internal backbone used by `QCoreApplication` implementation and some friend internals.
- **Risks:** Not ABI/API stable; any direct consumer coupling is brittle across Qt versions.
- **Study notes:** Treat as internal map of mutable state; align members with code paths in `qcoreapplication.cpp`.

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qcoreapplication_platform.h`
- **Purpose:** Native-interface extension header for `QCoreApplication`, currently centered on Android (`QNativeInterface::QAndroidApplication`).
- **Important symbols/configuration:** `QT_DECLARE_NATIVE_INTERFACE(QAndroidApplication, 1, QCoreApplication)`, `context()`, `sdkVersion()`, `hideSplashScreen()`, optional `runOnAndroidMainThread()` returning `QFuture`.
- **Dependencies:** JNI types/wrappers (`qjnitypes.h`), optional `QFuture/QVariant`, `qnativeinterface.h`.
- **Integration role:** Platform-specific bridge API layer on top of core application object.
- **Risks:** Source/binary compatibility caveat explicitly documented; platform-gated APIs may disappear/change.
- **Study notes:** Pair with `QCoreApplication::resolveInterface()` in `qcoreapplication.cpp` to see dispatch path.

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qcoreapplication_win.cpp`
- **Purpose:** Windows-specific support for executable path/version extraction, debug console attach/allocation, posted timer event removal, and WM message decoding helpers.
- **Important symbols/configuration:** `QCoreApplicationPrivate::mainInstanceHandle`, `qAppFileName()`, `appVersion()` via `GetFileVersionInfo`, `initDebuggingConsole()/cleanupDebuggingConsole()`, `qt_decodeMSG()` and `QDebug << MSG`.
- **Dependencies:** Win32 APIs (`GetModuleFileName`, version APIs, console APIs), Qt string/dir helpers, event queue internals.
- **Integration role:** Supplies Windows behavior for app identity and diagnostics that core app code relies on.
- **Risks:** Windows API edge cases (path truncation, console attach semantics), large static WM mapping maintenance burden, debug-only paths with potential divergence.
- **Study notes:** Useful for debugging native event traffic and understanding Windows command-line/path handling differences.

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qcoreevent.cpp`
- **Purpose:** Implements base `QEvent` behavior, event tracing hooks, custom event type registration, and common event subclasses (`QTimerEvent`, `QChildEvent`, `QDynamicPropertyChangeEvent`, `QDeferredDeleteEvent`).
- **Important symbols/configuration:** `QEvent::~QEvent()` removing posted events via `QCoreApplicationPrivate::removePostedEvent`, `QBasicAtomicBitField` registry for `registerEventType`, tracing points `QEvent_ctor/QEvent_dtor`.
- **Dependencies:** `QCoreApplication` internals, atomics, chrono/limits, generated moc.
- **Integration role:** Core event object semantics used by the whole object/event system.
- **Risks:** Posted-event destruction path is sensitive to lifetime/races; user event-type registry can exhaust IDs (`-1`) in pathological cases.
- **Study notes:** Understand `m_posted` lifecycle and why event-copy semantics are intentionally constrained.

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qcoreevent.h`
- **Purpose:** Public definitions of `QEvent` and core subclasses, including the global `QEvent::Type` enum and event object API.
- **Important symbols/configuration:** Massive `QEvent::Type` enum (system + user range `User..MaxUser`), flags (`m_spont`, accepted state, input/pointer/single-point bits), clone/copy macros (`Q_DECL_EVENT_COMMON` / `Q_IMPL_EVENT_COMMON` pairing).
- **Dependencies:** Qt core basic types (`qnamespace`, `qbasictimer`, `qbytearray`, `qobjectdefs`).
- **Integration role:** Foundational interface for all Qt event propagation and custom event definitions.
- **Risks:** Enum evolution/deprecations across versions; reserved/internal event values can be misused by application code.
- **Study notes:** Separate public-safe event IDs from internal/reserved ones when auditing app code.

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qcoreevent_p.h`
- **Purpose:** Private event extension header containing `QDeferredDeleteEvent`.
- **Important symbols/configuration:** `QDeferredDeleteEvent(loopLevel, scopeLevel)` with accessors used by deferred-delete scheduling logic.
- **Dependencies:** `qcoreevent.h`.
- **Integration role:** Internal glue for deferred object destruction semantics in posted-event processing.
- **Risks:** Internal-only contract; external dependency on this header is fragile.
- **Study notes:** Read together with `QCoreApplicationPrivate::sendPostedEvents()` deferred-delete gating rules.

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qdeadlinetimer.cpp`
- **Purpose:** Implements `QDeadlineTimer` arithmetic, saturation behavior, expiration checks, deadline/remaining-time conversions, and chrono interoperability mechanics.
- **Important symbols/configuration:** `add_saturate(...)`, sentinel semantics (`min` for expired marker in some constructors, `max` for forever), `current()` from `steady_clock`, `setRemainingTime/setDeadline` families.
- **Dependencies:** `std::chrono`, numeric overflow helpers (`qAddOverflow/qMulOverflow/qSubOverflow`), `QElapsedTimer`-aligned reference-clock assumptions (documented).
- **Integration role:** Timeout/deadline primitive used throughout Qt wait/process APIs (including `QCoreApplication::processEvents(..., QDeadlineTimer)`).
- **Risks:** Sentinel-heavy logic can be misunderstood; coarse vs precise timer behavior is OS-dependent; cross-clock comparisons are documented as potentially imprecise.
- **Study notes:** Track three states explicitly when reading code: expired, finite deadline, forever.

### FILE: `sources/desktop/qtbase/src/corelib/kernel/qdeadlinetimer.h`
- **Purpose:** Public API declaration for deadline timers, arithmetic operators, strong ordering, chrono-based constructors/setters, and timer-type controls.
- **Important symbols/configuration:** `ForeverConstant`, `remainingTime()/deadline()` plus nanosecond variants, `setPrecise...`, chrono template overloads, `Q_DECLARE_STRONGLY_ORDERED`, `Q_DECLARE_SHARED`.
- **Dependencies:** `qmetatype`, `qnamespace`, `<chrono>`, `<limits>`.
- **Integration role:** Public timeout abstraction for APIs that need absolute deadlines rather than relative elapsed checks.
- **Risks:** Template overload resolution and chrono clock conversions can surprise users; warning in docs that comparing different timer types is not well-defined.
- **Study notes:** Prefer chrono overloads for modern code, but remember Qt’s internal steady-clock reference and saturation semantics.

