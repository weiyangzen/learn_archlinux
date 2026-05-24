# Research: sources/desktop/qtbase/src/corelib/thread/qwaitcondition_unix.cpp

Source group: `group-014251-42d2152f419a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/thread/qthread.cpp`
- **Purpose:** Core `QThread` lifecycle/event-loop implementation plus shared logic (`QThreadData`, adopted main-thread wrapper, binding-status handoff, event posting order).
- **Important symbols/config:** `QThread`, `QThreadPrivate`, `QThreadData`, `QAdoptedThread`, `QPostEventList::addEvent()`, `QtPrivate::BindingStatusOrList`; heavy `#if QT_CONFIG(thread)` split with no-thread stubs.
- **Dependencies:** `QCoreApplicationPrivate` (main-thread bookkeeping), `QEventLoop`, `QAbstractEventDispatcher`, `QMutexLocker`, `QBindingStatus` internals.
- **Integration role:** Defines cross-platform API semantics (start/stop/wait/interrupt/priority/QoS/event dispatcher) while deferring OS-specific thread ops to `qthread_unix.cpp` / `qthread_win.cpp`.
- **Risks:** destruction-time races (`QThread` deleted while running => fatal), deferred cleanups after `finished()`, adopted-thread ownership subtleties, event queue ordering correctness, binding-status transition synchronization.
- **Study notes:** Trace state machine (`NotStarted/Running/Finishing/Finished`) and lock boundaries around `threadState`; compare semantics with platform files for `start()`, `wait()`, `terminate()`.

### `sources/desktop/qtbase/src/corelib/thread/qthread.h`
- **Purpose:** Public `QThread` API contract (thread control, interruption, waiting, sleep, priorities, QoS, `create()` helper).
- **Important symbols/config:** `Priority`, `QualityOfService`, `create(Function, Args...)`, `currentThreadId()` fast-path inline asm/ABI branches (`QT_HAS_FAST_CURRENT_THREAD_ID`).
- **Dependencies:** `QObject`, `QDeadlineTimer`, `<future>/<functional>` for deferred callable packaging.
- **Integration role:** Stable frontend API; most behavior implemented in `.cpp` + OS backends; template `create()` funnels into `createThreadImpl`.
- **Risks:** inline thread-id ABI assumptions per architecture/OS; misuse of `QThread` affinity model by users (object lives in creating thread).
- **Study notes:** Fast-id path is performance-critical and intentionally opaque; fallback is `currentThreadIdImpl()`.

### `sources/desktop/qtbase/src/corelib/thread/qthread_p.h`
- **Purpose:** Private internals for thread runtime structures and synchronization.
- **Important symbols/config:** `QPostEvent`, sorted `QPostEventList`; `QtPrivate::BindingStatusOrList` tagged-pointer state machine; `QThreadPrivate` fields/state; `QThreadData`.
- **Dependencies:** `QObjectPrivate`, `QMutex`, `QWaitCondition` (thread-enabled builds), `QThreadStoragePrivate`.
- **Integration role:** Shared contract between platform backends and generic `QThread` logic (event dispatcher creation, join/wait signaling, TLS + posted event data ownership).
- **Risks:** manual lifetime/refcount interactions (`QThreadData::_ref`), ABA-style pointer reuse comments, tagged-pointer correctness in `BindingStatusOrList`.
- **Study notes:** This header is the key map for lock ownership and state transitions; read alongside platform `start/finish/cleanup/wait`.

### `sources/desktop/qtbase/src/corelib/thread/qthread_unix.cpp`
- **Purpose:** Unix/POSIX implementation of `QThread` ops (create/start/join/terminate/priority/QoS/sleep/thread-data TLS teardown).
- **Important symbols/config:** `UsingPThreadTimedJoin`, `QThreadPrivate::start/finish/cleanup/wait`, `setCancellationEnabled`, pthread-key destroy flow, `calculateUnixPriority`.
- **Dependencies:** pthreads, sched/affinity APIs, OS-specific event dispatchers (UNIX/Glib/CoreFoundation/Wasm), `QThreadStoragePrivate::finish`.
- **Integration role:** Realizes Unix semantics promised by `QThread` API; coordinates staged teardown and event-dispatcher shutdown.
- **Risks:** cancellation-unwinding complexity, join responsibility handoff (`HasJoinerBit`), thread-local destructor ordering on problematic runtimes, priority-setting fallback behavior.
- **Study notes:** Critical file for race analysis; especially teardown path (`finish` vs `cleanup` vs TLS destructor) and timeout behavior in `wait()`.

### `sources/desktop/qtbase/src/corelib/thread/qthread_win.cpp`
- **Purpose:** Windows implementation of `QThread` lifecycle, wait/terminate behavior, thread naming, QoS/power throttling, high-res sleep.
- **Important symbols/config:** `QThreadPrivate::start/finish/wait`, `TerminateThread` path, `SetThreadDescription`, `SetThreadInformation(ThreadPowerThrottling)`.
- **Dependencies:** Win32 threading APIs (`CreateThread`, `_beginthreadex`, `WaitForSingleObject`, `SetThreadPriority`, etc.), Win event dispatcher.
- **Integration role:** Windows backend matching the shared `QThread` contract while handling Windows-specific handle lifecycle and termination model.
- **Risks:** forced termination (`TerminateThread`) hazards, handle close timing with `waiters`, version-gated QoS support, adopted-thread cleanup races.
- **Study notes:** Compare to Unix: Windows has more explicit external `finish(false)` paths when thread is terminated by others.

### `sources/desktop/qtbase/src/corelib/thread/qthreadpool.cpp`
- **Purpose:** `QThreadPool` scheduler/worker execution engine with queueing, worker reuse, expiration, and ownership rules.
- **Important symbols/config:** `QThreadPoolThread::run()`, `QThreadPoolPrivate::tryStart/enqueueTask/startThread/waitForDone/clear`, `QueuePage` priority paging.
- **Dependencies:** `QThread`, `QRunnable`, `QWaitCondition`, `QMutex`, `QCoreApplication` (global instance shutdown guard).
- **Integration role:** High-level task execution layer built on `QThread`; bridges app code (`QRunnable`/callables) to managed worker threads.
- **Risks:** ABA caveat in `tryTake()` for auto-deleting runnables, exception propagation warning path, races acknowledged in `waitForDone/reset`.
- **Study notes:** Scheduler policy is “reuse waiting, restart expired, else create”; `reservedThreads` intentionally allows active count > max.

### `sources/desktop/qtbase/src/corelib/thread/qthreadpool.h`
- **Purpose:** Public `QThreadPool` API and properties.
- **Important symbols/config:** properties (`expiryTimeout`, `maxThreadCount`, `activeThreadCount`, `stackSize`, `threadPriority`), callable overload templates, `waitForDone`.
- **Dependencies:** `QThread`, `QRunnable`, `QDeadlineTimer`.
- **Integration role:** User-facing interface for pooled execution; templates wrap callables into `QRunnable::create`.
- **Risks:** ownership/autoDelete semantics easy to misuse; `startOnReservedThread` requires correct reserve/release discipline.
- **Study notes:** API is thin; operational semantics come from private impl in `.cpp/.p.h`.

### `sources/desktop/qtbase/src/corelib/thread/qthreadpool_p.h`
- **Purpose:** Private queue/thread bookkeeping structures for `QThreadPool`.
- **Important symbols/config:** `QueuePage` fixed-capacity page (`MaxPageSize=256`), `QThreadPoolPrivate` sets/queues/counters and policy helpers.
- **Dependencies:** `QMutex`, `QWaitCondition`, `QSet`, `QQueue`, `QObjectPrivate`.
- **Integration role:** Encapsulates scheduling state and lock-protected invariants used by public pool methods and worker threads.
- **Risks:** pointer-based runnable identity (ABA possibility), manual queue-page lifecycle, counter consistency (`activeThreads`, `reservedThreads`).
- **Study notes:** Read with `qthreadpool.cpp` to understand invariants around waiting/expired/allThreads containers.

### `sources/desktop/qtbase/src/corelib/thread/qthreadstorage.cpp`
- **Purpose:** Runtime for per-thread storage slots and destructor dispatch (`QThreadStorageData` + private finish hooks).
- **Important symbols/config:** global destructor map (`Q_GLOBAL_STATIC`), `trivialDestruction` sentinel, `QThreadStoragePrivate::finish`.
- **Dependencies:** `QThreadData::tls`, `QCoreApplication` instance checks, `QMutexLocker`.
- **Integration role:** Supports `QThreadStorage<T>` template by mapping storage IDs to per-thread values and invoking cleanup at thread exit.
- **Risks:** late/global-destruction edge cases (destructor map gone), warning suppression behavior, destructor re-entrancy recreating TLS entries.
- **Study notes:** Cleanup loop intentionally handles mutation during destructor calls; strong source for shutdown-order assumptions.

### `sources/desktop/qtbase/src/corelib/thread/qthreadstorage.h`
- **Purpose:** Public template API for thread-local storage abstraction.
- **Important symbols/config:** `QThreadStorage<T>`, pointer vs value specializations via helper templates, trivial-type deprecation warning trait.
- **Dependencies:** `QThreadStorageData` in thread-enabled builds; `std::unique_ptr` fallback in no-thread builds.
- **Integration role:** Type-safe frontend over slot-based runtime in `qthreadstorage.cpp`.
- **Risks:** users may expect destructor of `QThreadStorage` to free per-thread data (it does not); trivial-type usage better served by `thread_local`.
- **Study notes:** Deleter selection (`nullptr` for trivially destructible non-pointer) is an optimization and behavior signal.

### `sources/desktop/qtbase/src/corelib/thread/qthreadstorage_p.h`
- **Purpose:** Private declarations for thread-storage runtime hooks.
- **Important symbols/config:** `QThreadStoragePrivate::init()` and `finish(QList<void*>*, bool)`.
- **Dependencies:** `QList`, private global macros.
- **Integration role:** Called by thread teardown paths in `QThread` backends to run TLS destructors in controlled order.
- **Risks:** Minimal logic here; correctness depends on callers invoking `finish()` at the right teardown phase.
- **Study notes:** Useful as interface marker tying `QThread` teardown to storage cleanup.

### `sources/desktop/qtbase/src/corelib/thread/qtsan_impl.h`
- **Purpose:** TSAN adapter layer for Qt synchronization primitives.
- **Important symbols/config:** `QT_BUILDING_UNDER_TSAN`, wrappers (`futexAcquire/Release`, mutex pre/post lock/unlock, latch helpers), no-op fallbacks.
- **Dependencies:** optional `<sanitizer/tsan_interface.h>`.
- **Integration role:** Injects sanitizer happens-before metadata without changing non-TSAN runtime behavior.
- **Risks:** missing instrumentation if build flags/headers absent; wrapper misuse could mask or fabricate races.
- **Study notes:** Central compatibility shim; inspect callers in mutex/futex code when analyzing race reports.

### `sources/desktop/qtbase/src/corelib/thread/qwaitcondition.h`
- **Purpose:** Public condition variable API.
- **Important symbols/config:** `wait()` overloads for `QMutex`/`QReadWriteLock` with `QDeadlineTimer` and `unsigned long`; `wakeOne/wakeAll`; threadless stubs.
- **Dependencies:** `QDeadlineTimer`, lock types.
- **Integration role:** Common synchronization primitive consumed by thread pool and other core threading code.
- **Risks:** undefined/invalid behavior if lock preconditions are violated (documented in qdoc, enforced partly in impl).
- **Study notes:** Interface is minimal; platform semantics diverge in implementation details (spurious wakeups, priority handling).

### `sources/desktop/qtbase/src/corelib/thread/qwaitcondition.qdoc`
- **Purpose:** User-facing behavioral documentation for `QWaitCondition`.
- **Important symbols/config:** semantics of `wakeOne/wakeAll`, timed/deadline waits, lock requirements, recursive write-lock caveat.
- **Dependencies:** references `QMutex`, `QSemaphore`, `QThread`, producer/consumer example docs.
- **Integration role:** Defines expected contract that unix/win implementations must honor.
- **Risks:** Misuse risk highlighted: missed signals without predicate/counter discipline.
- **Study notes:** Good for verifying API intent vs implementation quirks during bug triage.

### `sources/desktop/qtbase/src/corelib/thread/qwaitcondition_p.h`
- **Purpose:** Private utility constants used by mutex/wait-condition internals.
- **Important symbols/config:** `QtPrivate::IdealMutexAlignment` heuristic (cache-line vs pointer alignment).
- **Dependencies:** STL `std::mutex`, `std::condition_variable`.
- **Integration role:** Helps low-level lock/condvar storage layout decisions to reduce false sharing.
- **Risks:** Heuristic may not match all architectures; still safer than hardcoded assumptions.
- **Study notes:** Tiny but performance-oriented; relevant when investigating lock contention regressions.

### `sources/desktop/qtbase/src/corelib/thread/qwaitcondition_unix.cpp`
- **Purpose:** POSIX `QWaitCondition` implementation with pthread condvar + internal waiter/wakeup counters.
- **Important symbols/config:** `QWaitConditionPrivate::{waiters,wakeups}`, timed wait using `deadlineToAbstime<QWaitConditionClockId>`, condattr clock setup.
- **Dependencies:** pthread mutex/cond APIs, `QMutex`, `QReadWriteLockPrivate::stateForWaitCondition`.
- **Integration role:** Implements core wait/wake semantics for Unix targets, including spurious wakeup handling.
- **Risks:** correctness depends on internal counter protocol; improper lock usage by callers still fails; recursive write-lock wait explicitly rejected.
- **Study notes:** `wakeups` counter is key to avoid lost wakeups/spurious wakeup confusion.

### `sources/desktop/qtbase/src/corelib/thread/qwaitcondition_win.cpp`
- **Purpose:** Windows `QWaitCondition` implementation using per-waiter manual-reset events and priority-ordered queue.
- **Important symbols/config:** `QWaitConditionEvent`, `pre()/wait()/post()` flow, `wokenUp` forwarding when timeout races with late wake.
- **Dependencies:** Win32 event waits, `QMutex`, `QReadWriteLock`.
- **Integration role:** Windows-specific wait/wake mechanism emulating condition-variable behavior with ordering control.
- **Risks:** object destruction while waiters exist warns; queue/event bookkeeping errors would cause lost wakeups or leaks.
- **Study notes:** Unlike Unix condvar path, this implementation explicitly ranks waiters by thread priority.

### `sources/desktop/qtbase/src/corelib/thread/qyieldcpu.h`
- **Purpose:** Portable CPU “pause/yield hint” primitive for tight spin loops (`qYieldCpu()`).
- **Important symbols/config:** compiler/arch feature branches (`__builtin_ia32_pause`, ARM `yield`, RISC-V pause encoding, MSVC intrinsics).
- **Dependencies:** compiler/processor detection headers, optional intrinsics.
- **Integration role:** Low-level performance helper for atomic wait/spin patterns; distinct from OS scheduler yield.
- **Risks:** no-op on unsupported platforms; misuse as general sleep can waste CPU.
- **Study notes:** Intended for contention mitigation and pipeline/coherency friendliness in lock-free loops.

### `sources/desktop/qtbase/src/corelib/thread/qyieldcpu.qdoc`
- **Purpose:** Documentation for `qYieldCpu()` usage and semantics.
- **Important symbols/config:** contrasts hardware pause vs `QThread::yieldCurrentThread()`, suggests two-level spin strategy.
- **Dependencies:** relates to `QAtomicInteger` docs/concurrency guidance.
- **Integration role:** Defines best-practice intent for consumers of `qYieldCpu`.
- **Risks:** users may confuse it with blocking/yield-to-OS primitive; docs explicitly caution by comparison.
- **Study notes:** Helpful when reviewing custom spinlocks or atomic polling loops in Qt-adjacent code.

