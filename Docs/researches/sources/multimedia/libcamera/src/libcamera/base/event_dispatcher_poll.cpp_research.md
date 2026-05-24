# Research: sources/multimedia/libcamera/src/libcamera/base/event_dispatcher_poll.cpp

Source group: `group-025435-251d6f243d31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/libcamera/base/backtrace.cpp`
- **Purpose:** Captures call stacks and renders them as human-readable text.
- **Key symbols/config:** `Backtrace`, `Backtrace::unwindTrace()`, `Backtrace::backtraceTrace()`, `Backtrace::toString()`, internal `DwflParser`; build flags `HAVE_UNWIND`, `HAVE_BACKTRACE`, `HAVE_DW`.
- **Dependencies:** `libunwind`, `execinfo`, `elfutils/libdwfl`, `cxxabi` demangling, `utils::hex`, `utils::join`, `Span`.
- **Integration role:** Used by logging (`LogFatal`) to print stack traces; backend selection is runtime/fallback based on what was compiled in.
- **Risks:** Platform-dependent output/availability; `skipLevels += 2` assumes fixed frame layout; symbol/line info quality depends on debug info and backend.
- **Study notes:** Constructor prefers libunwind for frame capture, then uses libdw/backtrace for symbolization in `toString()`.

## `sources/multimedia/libcamera/src/libcamera/base/bound_method.cpp`
- **Purpose:** Executes bound slot/method calls with direct, queued, or blocking cross-thread semantics.
- **Key symbols/config:** `BoundMethodBase::activatePack()`, `ConnectionType{Auto,Direct,Queued,Blocking}`.
- **Dependencies:** `Thread::current()`, `Object::thread()`, `Object::postMessage()`, `InvokeMessage`, `Semaphore`.
- **Integration role:** Core bridge between signal emission / `invokeMethod()` and thread message queues.
- **Risks:** `ConnectionTypeBlocking` can deadlock if receiver thread event loop is stalled; `deleteMethod` ownership is subtle.
- **Study notes:** `Auto` resolves by thread affinity; blocking mode downgrades to direct when sender/receiver are same thread.

## `sources/multimedia/libcamera/src/libcamera/base/class.cpp`
- **Purpose:** Implements the `Extensible` d-pointer/pImpl ABI-stability helper.
- **Key symbols/config:** `Extensible`, `Extensible::Private`, macros documented in header (`LIBCAMERA_DECLARE_PRIVATE`, etc.).
- **Dependencies:** `std::unique_ptr` ownership for private data.
- **Integration role:** Foundation for ABI-safe public class evolution across libcamera.
- **Risks:** Back-pointer write (`const_cast` to set `Private::o_`) relies on correct construction discipline.
- **Study notes:** Mostly documentation-heavy TU; runtime logic is intentionally minimal.

## `sources/multimedia/libcamera/src/libcamera/base/event_dispatcher.cpp`
- **Purpose:** Abstract interface for event notifier and timer dispatch.
- **Key symbols/config:** `EventDispatcher` virtual API (`register/unregister`, `processEvents()`, `interrupt()`).
- **Dependencies:** Logging category `Event`.
- **Integration role:** Contract implemented by concrete dispatchers (here `EventDispatcherPoll`) and consumed by `Thread`.
- **Risks:** Undefined behavior documented for duplicate notifier/timer registration.
- **Study notes:** This file is interface/docs only; behavior lives in implementation backends.

## `sources/multimedia/libcamera/src/libcamera/base/event_dispatcher_poll.cpp`
- **Purpose:** `ppoll`-based event loop backend with interrupt support.
- **Key symbols/config:** `EventDispatcherPoll`, `EventNotifierSetPoll::events()`, `processEvents()`, `processNotifiers()`, `processTimers()`, `eventfd_`, `processingEvents_`.
- **Dependencies:** Linux `eventfd`, `ppoll`, `pollfd`; `EventNotifier`, `Timer`, `Thread::dispatchMessages()`, `utils::clock`.
- **Integration role:** Default dispatcher created by `Thread::eventDispatcher()`.
- **Risks:** Linux-specific APIs; ordering/fairness implications (messages dispatched before polling, timers processed after notifier handling); unregister during callback handled via `processingEvents_` guard.
- **Study notes:** Timers are kept ordered by deadline in a deque/list and poll timeout is derived from the earliest timer.

## `sources/multimedia/libcamera/src/libcamera/base/event_notifier.cpp`
- **Purpose:** Thread-bound wrapper for fd readiness notifications.
- **Key symbols/config:** `EventNotifier(fd,type,parent)`, `setEnabled()`, `activated` signal, `message()` thread-move handling.
- **Dependencies:** `EventDispatcher`, `Object`, `Thread`, `Message::ThreadMoveMessage`.
- **Integration role:** Registers/unregisters itself with the thread’s dispatcher; used by event-driven subsystems.
- **Risks:** Must be enabled/disabled on bound thread (`assertThreadBound`); duplicate same-fd+type registration is undefined system-wide.
- **Study notes:** On thread move, it disables and queued re-enables to rebind in target thread safely.

## `sources/multimedia/libcamera/src/libcamera/base/file.cpp`
- **Purpose:** RAII file I/O + mmap utility with internal map tracking.
- **Key symbols/config:** `File::open/close/read/write/seek/size/map/unmap`, `MapFlag::Private`, `OpenModeFlag`, `error_`.
- **Dependencies:** POSIX file APIs (`open`, `read`, `write`, `mmap`, `munmap`, `fstat`, `stat`), `UniqueFD`, `Span`, logging.
- **Integration role:** Common low-level file helper across base and internal components.
- **Risks:** `setFileName()` on open file is explicitly invalid; partial read/write semantics; map lifetime independent of fd open state may surprise callers.
- **Study notes:** `map(size<0)` maps to EOF; mapping bookkeeping in `maps_` allows targeted unmap and destructor cleanup.

## `sources/multimedia/libcamera/src/libcamera/base/flags.cpp`
- **Purpose:** Documentation TU for type-safe enum bitfield helper `Flags<>`.
- **Key symbols/config:** `Flags` operators and `LIBCAMERA_FLAGS_ENABLE_OPERATORS`.
- **Dependencies:** Template definitions are in headers.
- **Integration role:** Shared typed bitmask pattern used by multiple APIs (e.g., mode/seal flags).
- **Risks:** No runtime logic here; misuse risks are at call sites/header usage.
- **Study notes:** Emphasizes preventing unsafe integer mixing across unrelated enums.

## `sources/multimedia/libcamera/src/libcamera/base/log.cpp`
- **Purpose:** Full logging subsystem: categories, severity filtering, output routing, fatal handling.
- **Key symbols/config:** `Logger` singleton, `LogOutput`, `LogCategory`, `LogMessage`, `logSetFile/Stream/Target/Level`, env vars `LIBCAMERA_LOG_COLOR`, `LIBCAMERA_LOG_FILE`, `LIBCAMERA_LOG_LEVELS`.
- **Dependencies:** `Backtrace`, `Thread::currentId()`, `Mutex`, `utils::{secure_getenv,time_point_to_string,basename}`, `fnmatch`, `syslog`.
- **Integration role:** Central observability layer used by `LOG()`/`ASSERT()` macros across all base modules.
- **Risks:** Global lifecycle caveat (logging from global destructors is documented undefined); category level config is pattern-based and order-sensitive in practice; fatal logs abort process.
- **Study notes:** Output is atomically swapped via `std::atomic_load/store(shared_ptr)` to avoid heavy locking on hot log path.

## `sources/multimedia/libcamera/src/libcamera/base/memfd.cpp`
- **Purpose:** Creates anonymous RAM-backed files with optional size and seals.
- **Key symbols/config:** `MemFd::create(name,size,seals)`, `Seal::{Shrink,Grow}`, compatibility macros for missing libc constants/syscall wrapper.
- **Dependencies:** `memfd_create` syscall (or libc), `ftruncate`, `fcntl(F_ADD_SEALS)`, logging category `File`.
- **Integration role:** Utility for temporary shared memory/file-like storage without filesystem persistence.
- **Risks:** Linux-specific behavior; seal support and constants depend on toolchain/libc feature detection.
- **Study notes:** Function returns invalid `UniqueFD` on any failure and logs errno-derived reason.

## `sources/multimedia/libcamera/src/libcamera/base/meson.build`
- **Purpose:** Build graph for `libcamera-base` library sources, dependencies, and feature probes.
- **Key symbols/config:** `libcamera_base_public_sources`, `libcamera_base_internal_sources`, probes `HAVE_BACKTRACE`, `HAVE_DW`, `HAVE_UNWIND`; private compile arg `-DLIBCAMERA_BASE_PRIVATE`.
- **Dependencies:** `libatomic`, `libthreads`, optional `libdw`, optional `libunwind`.
- **Integration role:** Controls which backtrace/symbolization paths compile and exposes public/private dependency objects.
- **Risks:** Feature-matrix differences change runtime capabilities silently (especially backtrace quality).
- **Study notes:** `libcamera_base_private` is required for internal components that include private headers.

## `sources/multimedia/libcamera/src/libcamera/base/message.cpp`
- **Purpose:** Message types and invoke-message transport for cross-thread object communication.
- **Key symbols/config:** `Message`, `Message::registerMessageType()`, atomic `nextUserType_`, `InvokeMessage`.
- **Dependencies:** `BoundMethodBase`, `BoundMethodPackBase`, `Semaphore`, logging category `Message`.
- **Integration role:** Queue payload used by `Thread::postMessage()` and `Object::message()` dispatch.
- **Risks:** Ownership-sensitive (`deleteMethod_` may delete bound method in destructor); message payload must not reference ephemeral data.
- **Study notes:** User-defined message types are allocated monotonically from `Message::UserMessage`.

## `sources/multimedia/libcamera/src/libcamera/base/mutex.cpp`
- **Purpose:** Documentation TU for thread-safety-annotated wrappers around std sync primitives.
- **Key symbols/config:** `Mutex`, `MutexLocker`, `ConditionVariable`.
- **Dependencies:** Header implementations + clang thread safety annotations.
- **Integration role:** Standard lock primitives used throughout base (`Logger`, `Thread`, `Semaphore`, signals).
- **Risks:** Runtime behavior equals std primitives; annotation correctness matters for static analysis coverage.
- **Study notes:** No executable logic in this TU.

## `sources/multimedia/libcamera/src/libcamera/base/object.cpp`
- **Purpose:** Thread-aware base object with parent/child graph, signal auto-disconnect, and message handling.
- **Key symbols/config:** `Object::~Object()`, `deleteLater()`, `postMessage()`, `message()`, `moveToThread()`, `assertThreadBound()`, `pendingMessages_`.
- **Dependencies:** `Thread`, `Message/InvokeMessage`, `Semaphore`, `SignalBase`, logging/ASSERT.
- **Integration role:** Core runtime object model for signals/slots and message delivery semantics.
- **Risks:** Destruction from wrong thread is dangerous unless strict stopped-thread conditions hold; `DeferredDelete` depends on event-loop progress; thread move forbidden when parented.
- **Study notes:** `message()` handles built-ins (`InvokeMessage`, `DeferredDelete`) and is extensibility point for custom message types.

## `sources/multimedia/libcamera/src/libcamera/base/semaphore.cpp`
- **Purpose:** Counting semaphore abstraction built on mutex + condition variable.
- **Key symbols/config:** `available()`, `acquire()`, `tryAcquire()`, `release()`.
- **Dependencies:** `Mutex`, `MutexLocker`, `ConditionVariable`.
- **Integration role:** Used for blocking cross-thread method invocation synchronization.
- **Risks:** `release()` wakes all waiters (`notify_all`), potential thundering herd under contention.
- **Study notes:** `acquire()` uses predicate wait, so spurious wakeups are handled correctly.

## `sources/multimedia/libcamera/src/libcamera/base/shared_fd.cpp`
- **Purpose:** Shared-ownership RAII fd wrapper with explicit dup semantics.
- **Key symbols/config:** `SharedFD`, internal `Descriptor`, constructors (dup vs takeover), `dup()`.
- **Dependencies:** `dup`, `close`, `UniqueFD`, logging category `SharedFD`.
- **Integration role:** Safe fd sharing across objects/components without manual refcounting.
- **Risks:** Descriptor duplication failure in constructor is treated as `Fatal` abort; equality compares numeric fd, not inode identity.
- **Study notes:** Copy shares ownership; `dup()` intentionally creates independent `UniqueFD`.

## `sources/multimedia/libcamera/src/libcamera/base/signal.cpp`
- **Purpose:** Core signal/slot connection list management and disconnection mechanics.
- **Key symbols/config:** `SignalBase::connect()`, `disconnect(...)`, `slots()`, global `signalsLock`.
- **Dependencies:** `BoundMethodBase`, `Object` signal tracking hooks, `Mutex`.
- **Integration role:** Backbone for type-safe templated `Signal<>` API (template parts in header).
- **Risks:** Global lock can become contention point in signal-heavy multithreaded paths.
- **Study notes:** `slots()` returns a copy of slot list, enabling emit iteration without holding lock during callback execution.

## `sources/multimedia/libcamera/src/libcamera/base/thread.cpp`
- **Purpose:** Thread abstraction with event loop, message queue, object migration, and lifecycle control.
- **Key symbols/config:** `Thread`, `ThreadData`, `MessageQueue`, static `mainThread`, `exec()`, `exit()`, `dispatchMessages()`, `moveObject()`, `eventDispatcher()`.
- **Dependencies:** `std::thread`, pthread APIs (name/affinity), Linux `gettid` syscall, `EventDispatcherPoll`, `Object`, `Message`, `Mutex/CV`.
- **Integration role:** Central scheduler for object messages, timers, notifier events, and cross-thread invocation.
- **Risks:** Stopping threads does not guarantee processing of queued messages; `eventDispatcher()` asserts current-thread use; recursive dispatch complexity handled via null-marking + recursion counter.
- **Study notes:** Thread exit path explicitly dispatches deferred deletes before marking stopped.

## `sources/multimedia/libcamera/src/libcamera/base/timer.cpp`
- **Purpose:** Single-shot, thread-bound timer integrated with event dispatcher.
- **Key symbols/config:** `Timer::start(duration/deadline)`, `stop()`, `registerTimer()`, `unregisterTimer()`, `timeout` signal.
- **Dependencies:** `Object`, `EventDispatcher`, `Thread`, `utils::clock`, `Message::ThreadMoveMessage`.
- **Integration role:** Scheduling primitive for delayed work in object thread context.
- **Risks:** Start/stop from wrong thread rejected and potentially undefined; timer delivery depends on event loop running.
- **Study notes:** On thread move, running timers are unregistered then re-registered asynchronously in destination thread.

## `sources/multimedia/libcamera/src/libcamera/base/unique_fd.cpp`
- **Purpose:** Move-only RAII fd owner (unique ownership semantics).
- **Key symbols/config:** `UniqueFD::reset(int fd)`; rest mostly inline/documented in header.
- **Dependencies:** `close`, logging/ASSERT.
- **Integration role:** Fundamental fd lifetime primitive used by `File`, `MemFd`, `Thread` dispatcher internals, etc.
- **Risks:** Self-reset is undefined and guarded by `ASSERT`; close failure only logs (cannot recover).
- **Study notes:** `reset()` swap-then-close pattern is exception-safe and handles replacing current fd cleanly.

## `sources/multimedia/libcamera/src/libcamera/base/utils.cpp`
- **Purpose:** Misc utility implementations (path/env helpers, time formatting, string helpers, scope-exit cleanup, locale-stable parsing).
- **Key symbols/config:** `basename`, `secure_getenv`, `dirname`, `duration_to_timespec`, `time_point_to_string`, `strlcpy`, `split`, `toAscii`, `strtod`, `ScopeExitActions`.
- **Dependencies:** libc locale APIs (`newlocale/strtod_l` when available), chrono/iostream utilities.
- **Integration role:** Cross-cutting helpers used by logging, event/timer timeout conversion, parsing, and formatting.
- **Risks:** Some behavior is platform-conditional (`HAVE_SECURE_GETENV`, `HAVE_LOCALE_T`); `split` currently copies inputs (noted TODO).
- **Study notes:** `ScopeExitActions` executes in reverse registration order, enabling structured cleanup without `goto`.

