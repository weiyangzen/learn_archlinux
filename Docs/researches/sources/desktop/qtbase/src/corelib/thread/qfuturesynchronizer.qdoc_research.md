# Research: sources/desktop/qtbase/src/corelib/thread/qfuturesynchronizer.qdoc

Source group: `group-014250-6f4e182aa7ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qfutureinterface.cpp`
- **Purpose:** Main implementation of `QFutureInterfaceBase` state machine: lifecycle, cancellation, suspension, progress, result notification, waiting, and continuation execution.
- **Important symbols/config:** `MaxProgressEmitsPerSecond=25`; atomic helpers `switch_on/switch_off/switch_from_to`; `ThreadPoolThreadReleaser`; continuation states (`Then/OnFailed/OnCanceled`); `cancelImpl()` modes (`CancelOnly`, `CancelAndFinish`).
- **Dependencies:** `qfutureinterface_p.h` private storage/locks, `QThreadPool` (including private `stealAndRunRunnable`), `QObject`/event system for watcher callbacks, `QException`/`exception_ptr`.
- **Integration role:** Core bridge between producers (`QPromise`, Qt Concurrent runnables) and consumers (`QFuture`, `QFutureWatcher`) via `QFutureCallOutEvent`.
- **Risks:** Complex lock/atomic interactions (mostly relaxed atomics + explicit mutexes); continuation-chain cancellation/unlinking correctness; subtle lifetime/race handling for QObject-context continuations.
- **Study notes:** Trace `reportStarted/reportResultsReady/reportFinished`, then `setContinuation/runContinuation/cleanContinuation`, then wait paths (`waitForResult`, `waitForFinished`) and thread-pool stealing behavior.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qfutureinterface.h`
- **Purpose:** Public and templated API for future back-end (`QFutureInterfaceBase`, `QFutureInterface<T>`), including result reporting, progress, cancel/suspend, waiting, and continuation hooks.
- **Important symbols/config:** state flags (`Running/Started/Finished/Canceled/Suspending/Suspended/Throttled/Pending`); `CancelMode`; typed APIs `reportAndEmplaceResult`, `takeResult`, `results`.
- **Dependencies:** `QMutex`, `ResultStoreBase`, exceptions, `QFuture` (defined in `qfuture.h`), `QPromise` friend access.
- **Integration role:** Shared engine object used by `QFuture`, `QPromise`, and continuation handlers; template wrapper owns typed result cleanup through `refT/derefT`.
- **Risks:** Misuse around cancellation and post-finish reporting; template lifetime semantics are subtle (typed result store cleared only when typed refs drop to zero).
- **Study notes:** Compare base vs template specialization (`void`), especially destructor behavior and continuation trigger in `reportFinished()`.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qfutureinterface_p.h`
- **Purpose:** Private internals for `QFutureInterface`: callout event type, callout interface, and `QFutureInterfaceBasePrivate` storage/synchronization.
- **Important symbols/config:** `QFutureCallOutEvent::CallOutType`; union `Data` (`ResultStoreBase` vs `ExceptionStore`); dual refcount (`ref` and `refT`); `ContinuationState` atomics.
- **Dependencies:** QtCore private/global internals, wait conditions, thread pool, runnable, public future interface.
- **Integration role:** Data backbone for all future/promise/watcher behavior; maintains watcher connections and continuation chain links.
- **Risks:** Union manual lifetime handling; mixed atomic/mutex protocols; private ABI not stable (header explicitly warns).
- **Study notes:** Understand `cancelImpl` contract and `pool()` fallback (`globalInstance`), then inspect how watchers connect/disconnect via `outputConnections`.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qfuturesynchronizer.h`
- **Purpose:** Small RAII helper to wait on multiple `QFuture<T>` objects.
- **Important symbols/config:** `m_futures`, `m_cancelOnWait`; destructor calls `waitForFinished()`.
- **Dependencies:** `QFuture<T>`, `QList`.
- **Integration role:** Convenience utility for scope-based synchronization in user code.
- **Risks:** Destructor can block; with `cancelOnWait` it triggers cancellation before waiting, which changes semantics.
- **Study notes:** Behavior is intentionally simple; no threading primitives here beyond delegating to each future.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qfuturesynchronizer.qdoc`
- **Purpose:** Documentation for `QFutureSynchronizer` API and usage patterns.
- **Important symbols/config:** Emphasizes `setCancelOnWait(true)` behavior and destructor wait guarantee.
- **Dependencies:** References `QFuture`, `QFutureWatcher`, Qt Concurrent.
- **Integration role:** Clarifies expected lifecycle semantics for higher-level users.
- **Risks:** Users may overlook blocking destructor/cancel behavior; docs call this out.
- **Study notes:** Pair with header to confirm implementation matches documented order (`wait`, `clear`, `add`).

## FILE: `sources/desktop/qtbase/src/corelib/thread/qfuturewatcher.cpp`
- **Purpose:** Runtime side of `QFutureWatcherBase`: maps future callout events into Qt signals and applies pending-results throttling.
- **Important symbols/config:** `QFutureWatcherBasePrivate::maximumPendingResultsReady` default `idealThreadCount()*2`; `pendingResultsReady` and `resultAtConnected` atomics.
- **Dependencies:** `QFutureCallOutEvent`/`QFutureCallOutInterface`, event loop (`QCoreApplication::postEvent`), `QMetaMethod`, `QThread`.
- **Integration role:** Observer layer for UI/event-driven code consuming `QFuture` state, progress, and results.
- **Risks:** Signal-connection timing race (`connectNotify` warning after `setFuture()`); cancellation suppresses multiple signal types by design.
- **Study notes:** Follow `event()` -> `sendCallOutEvent()` dispatch; inspect throttling path in `postCallOutEvent` and `ResultsReady` handling.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qfuturewatcher.h`
- **Purpose:** Public watcher API (`QFutureWatcherBase` + template `QFutureWatcher<T>`), exposing slots/signals and convenience query methods.
- **Important symbols/config:** `setFuture()` template swaps watched future and reconnects output interface; result access APIs only on non-void template.
- **Dependencies:** `QObject`, `QFuture`, private implementation in `qfuturewatcher_p.h`.
- **Integration role:** Standard Qt signal/slot front-end for futures.
- **Risks:** `setFuture()` disconnect/reconnect sequencing matters; user must connect signals before setting future to avoid missed events/races.
- **Study notes:** Template overrides `futureInterface()` by referencing `m_future.d`.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qfuturewatcher_p.h`
- **Purpose:** Private watcher backend class implementing `QFutureCallOutInterface`.
- **Important symbols/config:** `postCallOutEvent`, `callOutInterfaceDisconnected`, `sendCallOutEvent`; atomic counters for pending results and `resultReadyAt` subscribers.
- **Dependencies:** `QObjectPrivate`, `qfutureinterface_p.h`.
- **Integration role:** Plumbing between future callout stream and watcher QObject event delivery.
- **Risks:** Private/non-stable API; correctness depends on atomic counter updates matching throttling logic in `.cpp`.
- **Study notes:** Read with `qfuturewatcher.cpp` together; this header is mostly contract and fields.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qgenericatomic.h`
- **Purpose:** Small generic atomic traits helpers.
- **Important symbols/config:** `QAtomicOpsSupport<Size>`; `QAtomicAdditiveType<T>` and pointer specialization with `AddScale=sizeof(T)`.
- **Dependencies:** compiler/config/type macros.
- **Integration role:** Utility traits used by atomic templates elsewhere in QtCore.
- **Risks:** Minimal; mostly compile-time behavior.
- **Study notes:** Useful for understanding pointer arithmetic semantics in Qt atomic abstractions.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qlatch.cpp`
- **Purpose:** Internal implementation of `QLatch` (std::latch-like one-shot synchronization).
- **Important symbols/config:** Futex vs fallback atomic-wait selection (`QATOMICWAIT_USE_FALLBACK`); `waitInternal()` waiter-bit protocol; `wakeUp()` wakes all.
- **Dependencies:** `qfutex_p.h`, `qatomicwait_p.h`, `qlatch_p.h`.
- **Integration role:** Low-level primitive for thread coordination inside Qt internals.
- **Risks:** Bit-level protocol correctness (`NoWaiters` bit + counter) is subtle; portability path split (futex/fallback) needs equal semantics.
- **Study notes:** First understand counter encoding in header, then `waitInternal` transitions and wake conditions.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qlatch_p.h`
- **Purpose:** Private `QLatch` definition and inline API.
- **Important symbols/config:** `counter` packs count + `NoWaiters` bit; methods `countDown`, `wait`, `arriveAndWait`, C++20-compatible aliases.
- **Dependencies:** `QBasicAtomicInt`, TSAN hooks (`QtTsan`), private global macros.
- **Integration role:** Header-only core semantics; `.cpp` provides platform wait/wake.
- **Risks:** Undefined behavior for invalid `countDown(n)` (documented); private API stability warning applies.
- **Study notes:** Verify memory ordering comments: release on countdown, acquire on wait/tryWait.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qlocking_p.h`
- **Purpose:** Transitional lock helper wrappers (`qt_scoped_lock`, `qt_unique_lock`) to bridge pre/post C++17.
- **Important symbols/config:** Pointer overload for `qt_unique_lock(Mutex*)` explicitly allowed for nullable cases.
- **Dependencies:** `QMutex`, `<mutex>`, private globals.
- **Integration role:** Used by lock implementations (`QReadWriteLock`, `QSemaphore`) for concise and portable lock management.
- **Risks:** Pointer overload misuse can hide bugs; comments explicitly warn against casual replacement of `QMutexLocker`.
- **Study notes:** This is design-policy scaffolding for eventual mechanical migration to std lock types.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qmutex.cpp`
- **Purpose:** Core implementation of `QBasicMutex`, `QMutex`, and `QRecursiveMutex` internals (fast-path atomics, futex path, fallback path).
- **Important symbols/config:** sentinel pointer states (`0`, `1`, `3`), `dummyFutexValue()`, fallback `QMutexPrivate` free-list, waiter/timeout bookkeeping (`possiblyUnlocked`, `BigNumber`).
- **Dependencies:** `qfutex_p.h`, `qmutex_p.h`, `qthread`, TSAN hooks, platform-specific tail include (`qmutex_mac.cpp` or `qmutex_unix.cpp`).
- **Integration role:** Fundamental lock primitive used across QtCore threading and synchronization types.
- **Risks:** Highly subtle lock-free + blocking hybrid algorithm; timeout races and waiter-count transitions are correctness-critical.
- **Study notes:** Read comments on state model first, then follow `lockInternal(QDeadlineTimer)` and `unlockInternal` branches (futex vs non-futex).

## FILE: `sources/desktop/qtbase/src/corelib/thread/qmutex.h`
- **Purpose:** Public API and inline fast paths for `QBasicMutex`, `QMutex`, `QRecursiveMutex`, and `QMutexLocker`.
- **Important symbols/config:** `FutexAlwaysAvailable` compile-time platform switch; inline `lock/unlock/tryLock`; no-thread stubs when `!QT_CONFIG(thread)`.
- **Dependencies:** atomics, deadline timer, TSAN hooks, chrono.
- **Integration role:** Main user-facing mutex interface and RAII locker.
- **Risks:** Behavior differs by thread-config build; misuse like destroying locked mutex remains UB.
- **Study notes:** Map inline API to `.cpp` slow paths to understand when contended code is entered.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qmutex_mac.cpp`
- **Purpose:** Darwin-specific `QMutexPrivate` wait/wake backend using Mach semaphores.
- **Important symbols/config:** `semaphore_create/destroy`, `semaphore_wait`, `semaphore_timedwait`, `semaphore_signal`.
- **Dependencies:** Mach APIs, `qcore_unix_p.h` time conversion helper.
- **Integration role:** Platform backend used when non-futex/private path needs semaphore operations on macOS.
- **Risks:** OS call failure paths log warnings; timed wait conversion correctness matters.
- **Study notes:** Compare with Unix backend to see shared contract (`wait()` returns success/timeout, `wakeUp()` posts one).

## FILE: `sources/desktop/qtbase/src/corelib/thread/qmutex_p.h`
- **Purpose:** Private storage type for contended/non-futex `QMutex`.
- **Important symbols/config:** refcount lifecycle (`allocate/release`), waiter count, `possiblyUnlocked`, platform semaphore member.
- **Dependencies:** deadline timer, atomics, platform semaphore headers.
- **Integration role:** Enables pooled allocation and blocking behavior for mutex fallback/contended modes.
- **Risks:** Internal-only ABI; incorrect ref/waiter handling would cause leaks or reuse races.
- **Study notes:** Understand invariants asserted before `release()` and around `derefWaiters()`.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qmutex_unix.cpp`
- **Purpose:** Unix/POSIX semaphore backend for `QMutexPrivate`.
- **Important symbols/config:** `sem_init/sem_destroy`, `sem_wait`, `sem_timedwait`, `sem_post`, EINTR retry loops.
- **Dependencies:** POSIX semaphore/time APIs and `durationToTimespec`.
- **Integration role:** Non-Darwin Unix implementation of wait/wake contract for mutex private backend.
- **Risks:** System-call failures logged but not recoverable here; timeout clock conversion precision impacts behavior.
- **Study notes:** Straightforward adapter layer; most algorithmic complexity lives in `qmutex.cpp`.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qorderedmutexlocker_p.h`
- **Purpose:** Private helper to lock two `QBasicMutex*` in deterministic order, avoiding deadlock and self-recursive double-lock.
- **Important symbols/config:** pointer-order sorting via `std::less`; `dismiss()` for manual unlock handoff; static `relock(m1,m2)` helper.
- **Dependencies:** `QBasicMutex`, private globals.
- **Integration role:** Utility used by internals that must hold two mutexes safely.
- **Risks:** `dismiss()` has UB if preconditions violated; private API only.
- **Study notes:** Pay attention to same-mutex handling (`mtx2=nullptr`) and unlock order symmetry.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qpromise.h`
- **Purpose:** Public move-only producer API that writes results/progress/exceptions into `QFuture`.
- **Important symbols/config:** destructor auto `cancelAndFinish()` + `runContinuation()` if unfinished; `emplaceResult*`, `addResult*`, `suspendIfRequested`.
- **Dependencies:** `QFutureInterface<T>`, type traits, Qt future config.
- **Integration role:** Primary producer endpoint for asynchronous workflows consumed via `QFuture`/`QFutureWatcher`.
- **Risks:** Forgetting `start()/finish()` causes surprising states; destructor cancellation semantics may surprise users if promise is dropped early.
- **Study notes:** Compare with `QFutureInterface<T>` methods to see thin forwarding design.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qpromise.qdoc`
- **Purpose:** User documentation for `QPromise`.
- **Important symbols/config:** move-only rationale, destructor-cancel note, multi-thread usage guidance, suspension workflow.
- **Dependencies:** references `QFuture`, Qt Concurrent positioning.
- **Integration role:** Defines expected API contract and usage patterns.
- **Risks:** Docs highlight dangling-risk when sharing via raw pointers/references.
- **Study notes:** Good companion to understand intentional semantics around cancellation and staged result reporting.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qreadwritelock.cpp`
- **Purpose:** Implementation of `QReadWriteLock` fast paths and contended/recursive behavior.
- **Important symbols/config:** pointer-encoded uncontended states (`0`, read-bit + count, write marker); `QReadWriteLockPrivate` with mutex+CV; writer-priority behavior.
- **Dependencies:** private freelist, `qlocking_p.h`, thread ID (`QThread::currentThreadId`), private header.
- **Integration role:** Shared read/write synchronization primitive for Qt and user code.
- **Risks:** Pointer-state encoding and transitions are subtle; recursive mode requires careful per-thread bookkeeping.
- **Study notes:** Start with state comment block, then `contendedTryLockForRead/Write`, then `recursive*` methods and unlock wake policy.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qreadwritelock.h`
- **Purpose:** Public API + inline fast path for read/write locks and locker helpers (`QReadLocker`, `QWriteLocker`).
- **Important symbols/config:** `QBasicReadWriteLock` internal state constants; TSAN annotations; std::shared_mutex-like aliases.
- **Dependencies:** deadline timers, TSAN hooks, private impl pointer.
- **Integration role:** Front-end used directly by applications and other Qt internals.
- **Risks:** Unlock precondition strict (assert if unlocked); recursion mode affects semantics/perf.
- **Study notes:** Review inline `tryLock*Internal` and `unlock` to see when slow-path export functions are invoked.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qreadwritelock_p.h`
- **Purpose:** Private data structure and helpers for contended/recursive read-write lock behavior.
- **Important symbols/config:** counters (`readerCount/writerCount/waitingReaders/waitingWriters`), condition variables, recursive owner tracking (`currentWriter`, `currentReaders`).
- **Dependencies:** `qlocking_p.h`, wait-condition private utilities, var-length array.
- **Integration role:** Backing object for contended or recursive lock states.
- **Risks:** Private ABI and mutable invariants; wake policy mistakes can cause starvation/deadlocks.
- **Study notes:** `stateForWaitCondition()` is key bridge used by wait-condition internals.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qresultstore.cpp`
- **Purpose:** Implementation of indexed result storage used by futures.
- **Important symbols/config:** `findResult()` over `QMap<int, ResultItem>`; `insertIndex/resultCount`; filter mode with `pendingResults` and `filteredResults`.
- **Dependencies:** `qresultstore.h` and `QMap` behavior.
- **Integration role:** Stores out-of-order/batched results for `QFutureInterface`, supports iteration and random access.
- **Risks:** Complex filtered/pending index bookkeeping; correctness relies on `syncResultCount()` and `syncPendingResults()`.
- **Study notes:** Follow insert path (`insertResultItem`) and how logical vs visible indices are handled in filter mode.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qresultstore.h`
- **Purpose:** Result storage API/types (`ResultItem`, `ResultIteratorBase`, `ResultStoreBase`) with typed templated insertion/clear helpers.
- **Important symbols/config:** `ResultItem` can represent single result or QList batch; `containsValidResultItem` rejection of duplicate indices; clear/delete ownership semantics.
- **Dependencies:** `QMap`, Qt export/equality macros.
- **Integration role:** Generic container abstraction used by future/promise internals for typed result transport.
- **Risks:** Raw `void*` ownership and reinterpret-cast typing require strict discipline; private-ish internal contract despite export.
- **Study notes:** Track where memory is allocated (`new T`, `new QList<T>`) and where it is reclaimed (`clear<T>` via `QFutureInterface<T>` lifecycle).

## FILE: `sources/desktop/qtbase/src/corelib/thread/qrunnable.cpp`
- **Purpose:** Runtime definitions for `QRunnable` and callable-wrapper runnable.
- **Important symbols/config:** `warnNullCallable()` warning path; `QGenericRunnable` delegates to helper type-erasure object.
- **Dependencies:** `qrunnable.h`, logging.
- **Integration role:** Core task abstraction for `QThreadPool`.
- **Risks:** Null callable creation only warns/returns nullptr; caller must handle.
- **Study notes:** Most logic is in header templates; `.cpp` mainly destructors and warning helper.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qrunnable.h`
- **Purpose:** Public `QRunnable` interface plus templated `create()` factory for arbitrary callables.
- **Important symbols/config:** `m_autoDelete`; `QGenericRunnable` type erasure (`HelperBase` + templated `Helper`); null checks for `std::function`/function pointers.
- **Dependencies:** functional/type-trait helpers (`qfunctionaltools_impl.h`, `CompactStorage`).
- **Integration role:** Standard unit of execution submitted to `QThreadPool`.
- **Risks:** `autoDelete` misuse can create ownership races if same runnable reused incorrectly.
- **Study notes:** Factory supports move-only callables (newer behavior); check documentation note in `.cpp`.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qsemaphore.cpp`
- **Purpose:** Implementation of counting semaphore with futex-optimized path and mutex/CV fallback.
- **Important symbols/config:** futex value encoding (available tokens + waiter metadata/bit), `futexSemaphoreTryAcquire*` loops, `release()` wake strategy (`wake one/all` / `FUTEX_WAKE_OP` path), no-thread stubs.
- **Dependencies:** `qfutex_p.h`, `qwaitcondition_p.h`, `qlocking_p.h`, deadline timer/chrono.
- **Integration role:** Core synchronization primitive used across producer/consumer and resource gating patterns.
- **Risks:** Bitfield/waiter-count encoding complexity on 32/64-bit; fairness is unspecified by design; overflow checks for waiter count.
- **Study notes:** Read the large “futex operation” comment first; then inspect `tryAcquire` and `release` branches for futex vs fallback.

## FILE: `sources/desktop/qtbase/src/corelib/thread/qsemaphore.h`
- **Purpose:** Public `QSemaphore` API plus `QSemaphoreReleaser` RAII helper.
- **Important symbols/config:** `acquire/release/available/tryAcquire`; chrono/deadline overloads; union storage (`d` or atomic futex word).
- **Dependencies:** deadline timer, chrono.
- **Integration role:** User-facing synchronization interface wrapping optimized internals.
- **Risks:** Destroying in-use semaphore is UB; `QSemaphoreReleaser` auto-release semantics must match ownership expectations.
- **Study notes:** `QSemaphoreReleaser::cancel()` is key for transferring or suppressing deferred release.

