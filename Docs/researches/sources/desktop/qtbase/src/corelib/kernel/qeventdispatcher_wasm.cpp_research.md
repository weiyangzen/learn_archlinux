# Research: sources/desktop/qtbase/src/corelib/kernel/qeventdispatcher_wasm.cpp

Source group: `group-014218-ad60cc8e70d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/kernel/qelapsedtimer.cpp`
- **Purpose:** Implements `QElapsedTimer` runtime behavior using `std::chrono::steady_clock` (Qt 6.6+), providing monotonic elapsed-time measurement and timer comparison helpers.
- **Important symbols/config:** `clockType() -> MonotonicClock`, `isMonotonic() -> true`, `start()`, `restart()`, `durationElapsed()`, `elapsed()`, `nsecsElapsed()`, `msecsSinceReference()`, `durationTo()/msecsTo()/secsTo()`, `hasExpired()`, `invalidData`.
- **Dependencies:** `<chrono>`, `qelapsedtimer.h`, Qt integer/utility macros (`Q_INT64_C`, `QT6_ONLY`).
- **Integration role:** Core timing primitive used by higher-level APIs (timeouts, wait loops, diagnostics) and by platform-specific waiting code.
- **Risks:** Many methods state undefined behavior for invalid timers; serialization of reference-based values is unsafe across reboot/machine; implicit cast assumptions between `TimePoint` and internal rep rely on clock granularity expectations.
- **Study notes:** `t2` is now mostly compatibility/state ballast; logic is effectively single-clock monotonic nanosecond storage.

### `sources/desktop/qtbase/src/corelib/kernel/qelapsedtimer.h`
- **Purpose:** Public API and inline comparison surface for elapsed timers.
- **Important symbols/config:** `ClockType` enum (legacy values retained), `Duration = nanoseconds`, `TimePoint`, strong ordering/equality helpers (`Q_DECLARE_EQUALITY_COMPARABLE`, `compareThreeWay`, optional `<=>`).
- **Dependencies:** `qcompare.h`, `qglobal.h`, `<chrono>`.
- **Integration role:** Stable QtCore API contract consumed broadly in Qt and apps.
- **Risks:** Default invalid sentinel state (`t1/t2 = min int64`) means misuse can silently yield undefined semantics.
- **Study notes:** API still exposes historical clock taxonomy even though implementation is now always steady/monotonic.

### `sources/desktop/qtbase/src/corelib/kernel/qeventdispatcher_cf.mm`
- **Purpose:** Apple CoreFoundation event dispatcher implementation (including UIKit runloop mode tracking workaround).
- **Important symbols/config:** `RunLoopModeTracker` ObjC helper; `QEventDispatcherCoreFoundation::processEvents`; posted-events runloop source; timer scheduling (`updateTimers`, `processTimers`); interrupt/wakeup handling; runloop activity observer.
- **Dependencies:** CoreFoundation, AppKit/UIKit/WatchKit, Qt thread/core internals, `qeventdispatcher_cf_p.h`.
- **Integration role:** Bridges Qt event loop semantics to CFRunLoop behavior on Apple platforms, including nested loops, timers, socket notifier backend, posted events.
- **Risks:** Complex recursion state (`m_blockedRunLoopTimer`, deferred flags) can cause subtle reentrancy bugs; runloop-mode push/pop mismatch warnings indicate fragile reliance on private notification naming; overdue timer workaround hints platform nondeterminism.
- **Study notes:** Good file to trace Qt guarantees vs native loop constraints (`WaitForMoreEvents`, single-source pass, nested `exec()` behavior).

### `sources/desktop/qtbase/src/corelib/kernel/qeventdispatcher_cf_p.h`
- **Purpose:** Private declarations/templates for CF dispatcher.
- **Important symbols/config:** `RunLoopSource<T>`, `RunLoopObserver<T>`, `QEventDispatcherCoreFoundation` class layout, `ProcessEventsState` atomics.
- **Dependencies:** Qt private timer/socket/mac headers, CoreFoundation.
- **Integration role:** Defines infrastructure used by `.mm` implementation and moc.
- **Risks:** Private API; direct CF lifecycle calls require strict ownership discipline; atomic state copying logic is subtle.
- **Study notes:** `ProcessEventsState` documents the dispatcher’s internal finite-state model.

### `sources/desktop/qtbase/src/corelib/kernel/qeventdispatcher_glib.cpp`
- **Purpose:** GLib-based Qt event dispatcher for Unix-like environments using `GMainContext`/`GSource`.
- **Important symbols/config:** custom sources: `GPostEventSource`, `GSocketNotifierSource`, `GTimerSource`, `GIdleTimerSource`; `processEvents`; wakeup serial; timer priority flipping (`runWithIdlePriority`).
- **Dependencies:** GLib C API, Qt core/thread/socket/timer internals.
- **Integration role:** Integrates Qt posted events/timers/socket notifiers into GLib main loop without losing Qt semantics.
- **Risks:** Known quadratic behavior on invalid socket notifiers (`QTBUG-143853` comment); manual placement-new/destructor patterns are error-prone; behavior depends on GLib version/thread defaults.
- **Study notes:** Understand source `prepare/check/dispatch` triad to debug starvation/ordering issues.

### `sources/desktop/qtbase/src/corelib/kernel/qeventdispatcher_glib_p.h`
- **Purpose:** Private interface for GLib dispatcher and private data holder.
- **Important symbols/config:** `QEventDispatcherGlib`, `QEventDispatcherGlibPrivate`, pointers to source structs, `wakeUpCalled`.
- **Dependencies:** Qt abstract dispatcher public/private headers; GLib forward type.
- **Integration role:** ABI boundary between public dispatcher object and GLib implementation internals.
- **Risks:** Lifetime correctness depends on explicit teardown ordering in `.cpp`.
- **Study notes:** Small but essential map of runtime-owned source objects.

### `sources/desktop/qtbase/src/corelib/kernel/qeventdispatcher_unix.cpp`
- **Purpose:** Poll-based Unix dispatcher (non-GLib path), including thread wakeup pipe/eventfd, timers, socket notifiers.
- **Important symbols/config:** `QThreadPipe` (`eventfd` or pipe fallback), `processEvents`, `activateSocketNotifiers`, `activateTimers`, notifier registration maps.
- **Dependencies:** POSIX polling/FD APIs, Qt Unix private helpers, thread/core internals.
- **Integration role:** Baseline Unix event loop backend used where platform-specific alternatives are absent.
- **Risks:** FD lifecycle and cross-thread restrictions are strict; poll error path can abort if configured; pending notifier queues can hide ordering bugs.
- **Study notes:** `threadPipe` is central to `wakeUp()/interrupt()` semantics and responsiveness.

### `sources/desktop/qtbase/src/corelib/kernel/qeventdispatcher_unix_p.h`
- **Purpose:** Private declarations for Unix dispatcher.
- **Important symbols/config:** `QSocketNotifierSetUNIX`, `QThreadPipe`, `QEventDispatcherUNIXPrivate` data members (`pollfds`, notifier hash, pending list, timer list, interrupt flags).
- **Dependencies:** Qt private Unix/timer headers, `pollfd` types.
- **Integration role:** Shared structure for dispatcher logic and moc.
- **Risks:** Tagged as implementation detail; binary/source compatibility not guaranteed.
- **Study notes:** Inline `events()` mapping clarifies notifier type to poll flags.

### `sources/desktop/qtbase/src/corelib/kernel/qeventdispatcher_wasm.cpp`
- **Purpose:** WebAssembly event dispatcher supporting main-thread browser integration and secondary-thread blocking mode.
- **Important symbols/config:** global dispatcher pointers, asyncify detection, suspend/resume control, `processEvents`, `sendAllEvents`, `sendNativeEvents`, timer bridging (`updateNativeTimer`), thread wait condition.
- **Dependencies:** Emscripten APIs, `QWasmSuspendResumeControl`, `QWasmSocket`, Qt timer/event/thread internals.
- **Integration role:** Adapts Qt event-loop contract to browser/event-loop constraints (cannot block main thread without asyncify).
- **Risks:** Global static state + async callbacks can race with destruction; behavior bifurcates heavily by asyncify/thread mode; explicit `qFatal` paths for unsupported exec/wait modes.
- **Study notes:** Key to understanding Qt WASM limitations and why some synchronous APIs are disallowed.

### `sources/desktop/qtbase/src/corelib/kernel/qeventdispatcher_wasm_p.h`
- **Purpose:** Private declaration of WASM dispatcher state/methods.
- **Important symbols/config:** main/secondary dispatcher tracking statics, timers (`m_nativeTimer`, `m_wakeupTimer`, `m_suspendTimer`), wait primitives, socket select bridge.
- **Dependencies:** Qt private wasm/timer headers, `<mutex>/<condition_variable>/<optional>`.
- **Integration role:** Defines cross-thread and suspend/resume control surface for `.cpp`.
- **Risks:** Lock ordering note (`g_staticDataMutex` then `m_mutex`) must be preserved to avoid deadlocks.
- **Study notes:** Helpful blueprint of mode-specific control flow.

### `sources/desktop/qtbase/src/corelib/kernel/qeventdispatcher_win.cpp`
- **Purpose:** Windows dispatcher integrating Win32 message loop, timers, and `WSAAsyncSelect` socket notifications.
- **Important symbols/config:** internal message window/proc (`qt_internal_proc`), custom messages (`WM_QT_*`), posted-event timer strategy, `WinTimerInfo` registration and coalescing, notifier activation deferral.
- **Dependencies:** Win32 APIs (`CreateWindow`, timers, message pump), Winsock async select, Qt core internals, `QElapsedTimer` include.
- **Integration role:** Canonical Windows backend implementing `QAbstractEventDispatcherV2` semantics over message queues.
- **Risks:** Message-queue reentrancy and deferred activation logic are delicate; timer precision/fallback path complexity; stale socket messages explicitly handled but still subtle.
- **Study notes:** Study both `processEvents()` and `qt_internal_proc` together; behavior spans both call sites.

### `sources/desktop/qtbase/src/corelib/kernel/qeventdispatcher_win_p.h`
- **Purpose:** Private types and class declarations for Windows dispatcher.
- **Important symbols/config:** `QEventDispatcherWin32`, `QEventDispatcherWin32Private`, notifier dicts (`QSNDict`, `QSFDict`), `WinTimerInfo`, `QZeroTimerEvent`.
- **Dependencies:** `qt_windows.h`, Qt atomic/hash/dispatcher private APIs.
- **Integration role:** Shared data model for the Win32 implementation.
- **Risks:** Raw-pointer ownership for notifier/timer entries requires strict cleanup ordering.
- **Study notes:** `WinTimerInfo` fields explain extended-interval behavior for large durations.

### `sources/desktop/qtbase/src/corelib/kernel/qeventloop.cpp`
- **Purpose:** Implements `QEventLoop` control flow (`exec`, `processEvents`, `exit`, `wakeUp`) and `QEventLoopLocker`.
- **Important symbols/config:** `QEventLoop::ProcessEventsFlags`, nested loop tracking via `QThreadData::eventLoops`, `LoopReference` RAII, exception warning boundary, deadline-based processing overload.
- **Dependencies:** `QAbstractEventDispatcher`, `QCoreApplication` internals, `QDeadlineTimer`, thread private mutex.
- **Integration role:** High-level loop API above platform dispatchers; central for nested modal loops and cooperative pumping.
- **Risks:** Exceptions escaping event handlers are unsupported; nested loops can create hard-to-debug control flow; quit-lock logic depends on correct ref/deref usage.
- **Study notes:** `exec()` loop adds `WaitForMoreEvents|EventLoopExec` regardless of caller flags.

### `sources/desktop/qtbase/src/corelib/kernel/qeventloop.h`
- **Purpose:** Public API declarations for `QEventLoop` and `QEventLoopLocker`.
- **Important symbols/config:** event processing flags; overloaded `processEvents`; `exec/exit/quit`; locker move-only tagged-pointer internals.
- **Dependencies:** `QObject`, `QDeadlineTimer`.
- **Integration role:** User-facing contract for event loop control.
- **Risks:** Exposes internal flags (`X11ExcludeTimers`, `EventLoopExec`, etc.) mainly for backend use; misuse can produce non-intuitive behavior.
- **Study notes:** Locker stores pointer+type bits (`TypeMask`), requiring pointer alignment assumptions.

### `sources/desktop/qtbase/src/corelib/kernel/qeventloop_p.h`
- **Purpose:** Private state for `QEventLoop`.
- **Important symbols/config:** `quitLockRef`, atomic `exit` and `returnCode`, `inExec`, `ref()/deref()` behavior posting `QEvent::Quit`.
- **Dependencies:** QObject private, `qApp`.
- **Integration role:** Supports `QEventLoopLocker` and internal exec lifecycle.
- **Risks:** Quit-event posting in `deref()` depends on running loop and valid app object.
- **Study notes:** Constructor initializes loop as “not running” (`exit=true`, `returnCode=-1`).

### `sources/desktop/qtbase/src/corelib/kernel/qfunctions_p.h`
- **Purpose:** Minimal private umbrella header for qfunctions implementation files.
- **Important symbols/config:** includes `qglobal_p.h` only.
- **Dependencies:** Qt private global header.
- **Integration role:** Internal include anchor.
- **Risks:** None substantial; purely structural.
- **Study notes:** Marker file for layering, not logic.

### `sources/desktop/qtbase/src/corelib/kernel/qfunctions_win.cpp`
- **Purpose:** Windows helper implementations: COM apartment init RAII and package identity detection.
- **Important symbols/config:** `QComHelper` ctor/dtor (`CoInitializeEx`/`CoUninitialize`), `qt_win_ensureComInitializedOnThisThread()`, `qt_win_hasPackageIdentity()`.
- **Dependencies:** COM APIs, optional `appmodel.h`, Qt logging.
- **Integration role:** Shared utility for Windows subsystems requiring COM and modern Windows API capability checks.
- **Risks:** Thread affinity is enforced in destructor; package-identity result cached statically (process-lifetime assumption).
- **Study notes:** `COINIT_DISABLE_OLE1DDE` is always OR’d to reduce obsolete overhead.

### `sources/desktop/qtbase/src/corelib/kernel/qfunctions_win_p.h`
- **Purpose:** Private declarations for Windows helper functions and `QComHelper`.
- **Important symbols/config:** conditional inclusion (`Q_OS_WIN`, non-bootstrapped include of `qfunctions_winrt_p.h`), helper function declarations.
- **Dependencies:** Windows headers, Qt private globals.
- **Integration role:** Internal API surface for Windows-specific kernel helpers.
- **Risks:** Platform-guarded; unavailable outside Windows/QDoc paths.
- **Study notes:** `QComHelper` explicitly non-copyable/non-movable to preserve thread ownership semantics.

### `sources/desktop/qtbase/src/corelib/kernel/qfunctions_winrt_p.h`
- **Purpose:** WinRT async helper templates/macros for awaiting COM async operations.
- **Important symbols/config:** `QWinRTFunctions::await`, `_await_impl`, `AwaitStyle` enum (`YieldThread`, `ProcessThreadEvents`, `ProcessMainThreadEvents`), error-handling macros (`RETURN_*_IF_FAILED`).
- **Dependencies:** MSVC + Windows Runtime (`windows.foundation.h`), Qt core/thread/event dispatcher, `QElapsedTimer`, `QComPtr`.
- **Integration role:** Provides synchronous-style waiting wrappers with optional event processing and timeout/early-exit.
- **Risks:** Busy-wait/yield modes can affect responsiveness; event-processing wait modes can re-enter application code; macros may obscure control flow.
- **Study notes:** Timeout uses `QElapsedTimer::hasExpired(timeout)`; failure path returns async error code after `Close()`.

### `sources/desktop/qtbase/src/corelib/kernel/qiterable.cpp`
- **Purpose:** Documentation-heavy TU plus runtime warning helper for synthesized iterable access.
- **Important symbols/config:** logging category `qt.iterable.synthesized`, `QtPrivate::warnSynthesizedIterableAccess`.
- **Dependencies:** `qiterable.h`, Qt logging.
- **Integration role:** Emits deprecation/performance warnings when meta-container operations fall back to synthesized slow paths.
- **Risks:** Runtime warning only; callers may still rely on soon-to-be-removed synthesized behavior.
- **Study notes:** Reinforces Qt 7 direction: remove implicit synthesized size/index access paths.

### `sources/desktop/qtbase/src/corelib/kernel/qiterable.h`
- **Purpose:** Generic meta-container iterable framework (`QIterable`, mutable/const iterators, tagged iterators).
- **Important symbols/config:** `QConstPreservingPointer`, `QBaseIterator`, `QIterator`, `QConstIterator`, `QTaggedIterator`, `QIterable::size()/clear()/begin/end`.
- **Dependencies:** Qt meta-container traits exposed via `Container` concept-like API, `QTaggedPointer`, Qt compare/order helpers.
- **Integration role:** Allows QVariant/meta-type container iteration with runtime capability checks while exposing STL-like interfaces.
- **Risks:** Iterator operations can be UB if underlying container lacks capability; size synthesis is deprecated (Qt 7 path changes behavior).
- **Study notes:** Good file to understand Qt’s type-erased container abstraction and const-preserving pointer tagging.

### `sources/desktop/qtbase/src/corelib/kernel/qiterable_impl.h`
- **Purpose:** Small helper for extracting container elements into `QVariant`.
- **Important symbols/config:** `QtIterablePrivate::retrieveElement(QMetaType, Callback)`.
- **Dependencies:** `QVariant`, `QMetaType`.
- **Integration role:** Utility used by iterable/meta-container machinery to materialize typed values.
- **Risks:** Callback must write correctly typed data into provided storage; variant-in-variant special-cased.
- **Study notes:** Minimal but important bridge from erased accessors to typed `QVariant` outputs.

### `sources/desktop/qtbase/src/corelib/kernel/qjniarray.h`
- **Purpose:** Android/JNI array wrapper templates (`QJniArray`) with typed conversion, iterators, and container interop.
- **Important symbols/config:** `QJniArrayBase`, `QJniArray<T>`, random-access iterators/mutable proxy refs, `fromContainer`, `toContainer`, `makeArray/makeObjectArray`, `QtJniTypes::Traits` specializations.
- **Dependencies:** Android/JNI (`JNIEnv`, array APIs), `QJniObject`, `QJniEnvironment`, Qt type traits/utilities, container APIs.
- **Integration role:** Central convenience layer for moving data between Qt containers/types and Java arrays safely-ish and idiomatically.
- **Risks:** Heavy template complexity; runtime JNI exceptions/local-ref handling pitfalls; mutable iterator writes are proxy-based and can surprise users; large container size truncation warning only.
- **Study notes:** Key design pattern is compile-time dispatch by JNI-compatible element type plus explicit object/primitive array handling and conversion traits.

