# Research: sources/desktop/qtbase/src/corelib/thread/qfutex_freebsd_p.h

Source group: `group-014249-036cf78c83a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/thread/qatomic.cpp`
- **Purpose:** QDoc-only implementation unit for `QAtomicInt`, `QAtomicInteger<T>`, and `QAtomicPointer<T>`; also enforces compile-time atomic capability assumptions.
- **Important symbols/config:**
  - Extensive API docs for memory orders (`Relaxed`, `Acquire`, `Release`, `Ordered`) and feature macros (`Q_ATOMIC_INTnn_*`, `Q_ATOMIC_POINTER_*`).
  - Static preprocessor checks require `Q_ATOMIC_INT8/16/32_IS_SUPPORTED`, and on 64-bit platforms also `Q_ATOMIC_INT64_IS_SUPPORTED`.
  - `static_assert(sizeof(QAtomicInteger<...>))` ensures required template instantiations exist for many integral types.
- **Dependencies:** Includes `qatomic.h`; relies on macros/types from lower-level atomic headers (`qbasicatomic.h`, `qatomic_cxx11.h` transitively).
- **Integration role:** Acts as the canonical documentation source and compile-time validation layer above backend atomic ops.
- **Risks:** Documentation/contract drift if backend semantics or macro names change without updating this doc file.
- **Study notes:** Treat this file as API contract + invariants, not runtime logic.

## `sources/desktop/qtbase/src/corelib/thread/qatomic.h`
- **Purpose:** Public high-level wrappers around `QBasicAtomicInteger`/`QBasicAtomicPointer` with copy/assign behavior and implicit-sharing helpers.
- **Important symbols/config:**
  - `QAtomicInteger<T>`, `QAtomicInt`, `QAtomicPointer<T>`.
  - Copy ctor/assignment perform `storeRelease(other.loadAcquire())`.
  - `qAtomicAssign(T*& d, T* x)` and `qAtomicDetach(T*& d)` implement implicit sharing refcount patterns.
  - `Q_QDOC` blocks expose API signatures for documentation.
- **Dependencies:** `qbasicatomic.h`; implicit-sharing expectations (`d->ref` members) for helper templates.
- **Integration role:** Primary public atomic API used by Qt containers/shared-data idioms.
- **Risks:** `qAtomicAssign/qAtomicDetach` assume compatible `ref` member semantics; misuse in custom types can cause lifetime races.
- **Study notes:** Public ergonomics live here; actual atomic semantics come from `QBasicAtomic*`/`QAtomicOps`.

## `sources/desktop/qtbase/src/corelib/thread/qatomic_cxx11.h`
- **Purpose:** C++11/std::atomic backend for Qt atomic ops and capability macro derivation.
- **Important symbols/config:**
  - `QAtomicTraits<N>::isLockFree()` specializations and `QAtomicOpsSupport<N>`.
  - Defines support/native macros from `ATOMIC_*_LOCK_FREE`.
  - `QAtomicOps<X>` maps all operations (`load/store/CAS/fetch_*`) to `std::atomic` with explicit memory orders.
  - `Q_BASIC_ATOMIC_INITIALIZER`.
  - 64-bit support gated by `!QT_BOOTSTRAPPED && QT_CONFIG(std_atomic64)`.
- **Dependencies:** `qgenericatomic.h`, `qyieldcpu.h`, `<atomic>`.
- **Integration role:** Core backend consumed by `QBasicAtomic*`; determines both behavior and compile-time feature macros.
- **Risks:**
  - Uses `*_IS_NEVER_NATIVE` naming, while docs elsewhere describe `*_IS_NOT_NATIVE`; check for aliasing/consistency across platform headers.
  - `QAtomicTraits<2>::isLockFree()` returns `false` even in `ATOMIC_SHORT_LOCK_FREE == 2` branch (likely intentional conservatism or typo).
  - One specialization (`QAtomicTraits<1>` in one branch) lacks `inline`, potential header ODR concern.
- **Study notes:** Key place to verify memory-order mapping correctness and macro contracts.

## `sources/desktop/qtbase/src/corelib/thread/qatomicwait.cpp`
- **Purpose:** Fallback implementation of atomic wait/notify using hashed mutex+condition_variable buckets when futex/std atomic_wait is unavailable.
- **Important symbols/config:**
  - `QAtomicWaitLocks` with 16 `Lock` buckets.
  - `watchedAddress` states: `nullptr`, exact address, or sentinel `contendedWatchAddress()`.
  - `_q_atomicWait` loops on predicate (`isEqual`) to handle spurious wakeups.
  - `_q_atomicWake` chooses `notify_one` only when safe, otherwise `notify_all`.
  - `checkFutexUse()` aborts if futex should have been used.
- **Dependencies:** `qatomicwait_p.h`, `qfutex_p.h`, `qwaitcondition_p.h`, `<condition_variable>`, `<mutex>`.
- **Integration role:** Internal slow-path backend used by `q20::atomic_wait/notify` fallback wrappers.
- **Risks:** Hash collisions force `notify_all`, causing thundering herd/perf degradation; only 1/2/4/8-byte exact-compare types supported.
- **Study notes:** Designed for correctness/simplicity, not throughput; good target for contention benchmarks.

## `sources/desktop/qtbase/src/corelib/thread/qatomicwait_p.h`
- **Purpose:** Internal API surface for atomic wait/wake plus C++20-like wrapper namespace selection.
- **Important symbols/config:**
  - `QtPrivate::WakeMode`.
  - Exported `_q_atomicWait` / `_q_atomicWake`.
  - `QtFallbackAtomicWait::{atomic_wait(_explicit), atomic_notify_one/all}` constrained by `has_unique_object_representations_v<T>`.
  - `q20` namespace aliases to `std::atomic_wait` when available, else fallback.
- **Dependencies:** `qbasicatomic.h`, private `qglobal_p.h`, `<atomic>` functionality.
- **Integration role:** Unifies callsites behind `q20::*` regardless of stdlib/OS support.
- **Risks:** Correctness depends on type representation uniqueness and caller’s memory-order expectations (`atomic_wait_explicit` fences after wait).
- **Study notes:** Entry point for code that wants portable atomic wait APIs in Qt internals.

## `sources/desktop/qtbase/src/corelib/thread/qbasicatomic.h`
- **Purpose:** Low-level typed atomic wrappers exposing full operation set for integral and pointer atomics.
- **Important symbols/config:**
  - `QBasicAtomicInteger<T>` with static checks (`is_integral`, `QAtomicOpsSupport<sizeof(T)>`).
  - `QBasicAtomicPointer<X>`.
  - All API methods delegate to `QAtomicOps<T>`/`QAtomicOps<X*>`.
  - Arithmetic/bitwise operators implemented via ordered fetch operations.
- **Dependencies:** `qatomic_cxx11.h` (or platform-selected backend through that include chain).
- **Integration role:** Mechanical bridge between backend atomics and public `QAtomic*` classes.
- **Risks:** Semantics tightly coupled to backend `QAtomicOps`; any backend inconsistency propagates globally.
- **Study notes:** Read alongside `qatomic_cxx11.h` to understand real memory-order behavior.

## `sources/desktop/qtbase/src/corelib/thread/qexception.cpp`
- **Purpose:** Runtime implementation of cross-thread exception transport support (`QException`, `QUnhandledException`, `ExceptionStore`).
- **Important symbols/config:**
  - `QException::raise/clone` default behavior.
  - `QUnhandledExceptionPrivate` (`QSharedData`) stores `std::exception_ptr`.
  - `QUnhandledException` copy/move/clone/raise/exception accessors.
  - `QtPrivate::ExceptionStore` captures, stores, tests, and rethrows exceptions.
  - Entire file compiled only when exceptions enabled or QDoc.
- **Dependencies:** `qexception.h`, `qshareddata.h`, `<exception>` runtime features.
- **Integration role:** Backbone for exception propagation in Qt Concurrent / `QFuture`.
- **Risks:** `QException::raise()` by-value copy can slice if subclass doesn’t override as documented.
- **Study notes:** Essential for understanding `QFuture` failure paths and `onFailed` behavior.

## `sources/desktop/qtbase/src/corelib/thread/qexception.h`
- **Purpose:** Public declarations for Qt exception transport types and internal exception storage.
- **Important symbols/config:**
  - `QException` base class contract (`raise`, `clone` virtuals).
  - `QUnhandledException` final wrapper around `std::exception_ptr`.
  - `QtPrivate::ExceptionStore` real implementation when exceptions enabled; stub no-op when disabled.
  - `QT_REQUIRE_CONFIG(future)` ties availability to future support.
- **Dependencies:** `qatomic.h`, `qshareddata.h`, optional `<exception>`.
- **Integration role:** Interface layer consumed by `QFuture` and concurrent infrastructure.
- **Risks:** Exception-disabled builds silently swap in no-op store; behavior expectations must account for build config.
- **Study notes:** Compare both `#if` branches to understand feature-degraded builds.

## `sources/desktop/qtbase/src/corelib/thread/qfutex_freebsd_p.h`
- **Purpose:** FreeBSD futex-like backend using `_umtx_op`.
- **Important symbols/config:**
  - `QT_ALWAYS_USE_FUTEX`.
  - `QtFreeBSDFutex::{futexWait,futexWakeOne,futexWakeAll}` and timed wait via `_umtx_time`.
  - Chooses `UMTX_OP_WAIT_UINT_PRIVATE` vs `UMTX_OP_WAIT` by size.
- **Dependencies:** `qcore_unix_p.h`, `qdeadlinetimer.h`, `<sys/umtx.h>`.
- **Integration role:** Platform implementation for `QtFutex` alias on FreeBSD.
- **Risks:** 64-bit wait path loses `_PRIVATE` optimization; timeout conversion correctness is critical.
- **Study notes:** No explicit TSAN acquire/release hooks here (commented rationale).

## `sources/desktop/qtbase/src/corelib/thread/qfutex_linux_p.h`
- **Purpose:** Linux futex backend via direct syscall.
- **Important symbols/config:**
  - `QT_ALWAYS_USE_FUTEX`.
  - `_q_futex()` wrapper with TSAN hooks (`futexRelease/futexAcquire`).
  - `addr()` adjusts address for big-endian larger-than-int atomics.
  - Wait/wake + `futexWakeOp`.
- **Dependencies:** Unix/private headers, `<linux/futex.h>`, `<sys/syscall.h>`, `qtsan_impl.h`.
- **Integration role:** Default Linux internal wait/wake primitive.
- **Risks:** ABI/syscall assumptions (`__NR_futex` fallback) and endian address adjustment are subtle correctness points.
- **Study notes:** Good reference for low-level wake/wait semantics and sanitizer integration.

## `sources/desktop/qtbase/src/corelib/thread/qfutex_mac_p.h`
- **Purpose:** Darwin futex-equivalent backend using `os_sync_wait_on_address`.
- **Important symbols/config:**
  - `QT_ALWAYS_USE_FUTEX`.
  - Wait/wake wrappers with TSAN hooks.
  - `static_assert` limits type sizes to 4 or 8 bytes.
- **Dependencies:** `os/os_sync_wait_on_address.h`, `qdeadlinetimer.h`, `qtsan_impl.h`.
- **Integration role:** `QtFutex` alias provider for macOS/iOS.
- **Risks:** Timeout path relies on `remainingTimeNSecs()` and OS clock mode; size constraints limit usable atomic types.
- **Study notes:** Behavior closely mirrors Windows WaitOnAddress style API.

## `sources/desktop/qtbase/src/corelib/thread/qfutex_p.h`
- **Purpose:** Platform selector for futex backend; provides dummy fallback namespace.
- **Important symbols/config:**
  - `QtDummyFutex` (`futexAvailable=false`, unreachable stubs).
  - `#if` platform dispatch to Darwin/FreeBSD/Linux/Windows headers.
- **Dependencies:** `qdeadlinetimer.h`, private `qglobal_p.h`, platform backend headers.
- **Integration role:** Single include point so callers use `QtFutex::*` uniformly.
- **Risks:** Unsupported platforms map to dummy unreachable calls; caller must gate usage properly.
- **Study notes:** Check this first when tracing platform-specific behavior.

## `sources/desktop/qtbase/src/corelib/thread/qfutex_win_p.h`
- **Purpose:** Windows futex-equivalent backend built on `WaitOnAddress`/`WakeByAddress*`.
- **Important symbols/config:**
  - `QT_ALWAYS_USE_FUTEX`.
  - `futexWait` overloads (infinite/timed), `futexWakeOne`, `futexWakeAll`.
  - TSAN hooks around infinite wait path.
- **Dependencies:** `qt_windows.h`, `qdeadlinetimer.h`, `qtsan_impl.h`.
- **Integration role:** `QtFutex` backend on Windows.
- **Risks:** Timed wait uses `DWORD(deadline.remainingTime())`; large/negative conversions must be handled by caller contract.
- **Study notes:** Straightforward wrapper, minimal policy logic.

## `sources/desktop/qtbase/src/corelib/thread/qfuture.h`
- **Purpose:** Public template API for asynchronous results, continuation chaining, cancellation/suspension, and aggregation helpers.
- **Important symbols/config:**
  - `QFuture<T>` state/query/result API.
  - Continuation APIs: `then`, `onFailed`, `onCanceled`, `unwrap`.
  - STL-like `const_iterator` with blocking `advanceIndex`.
  - `QtFuture::whenAll/whenAny` declarations and `Launch` policy support.
  - Compatibility/deprecation shims (`paused` APIs, `makeReadyFuture` deprecations).
- **Dependencies:** `qfutureinterface.h`, `qfuture_impl.h`, `qmetatype.h`, `qstring.h`, threadpool/context machinery.
- **Integration role:** Main user-facing async abstraction over `QFutureInterface*`.
- **Risks:** Many operations block (`result*`, iterator movement); invalid-future misuse yields UB per docs.
- **Study notes:** API façade; heavy behavior lives in `qfuture_impl.h` and `qfutureinterface` internals.

## `sources/desktop/qtbase/src/corelib/thread/qfuture.qdoc`
- **Purpose:** Authoritative QDoc narrative for `QFuture`, iterator semantics, continuation/error/cancel behavior, and QtFuture helpers.
- **Important symbols/config:** Documents contracts for `then/onFailed/onCanceled`, `whenAll/whenAny`, `makeReady*`, `makeExceptionalFuture`, deprecations, and threading caveats (work-stealing note).
- **Dependencies:** References snippets from `code/src_corelib_thread_qfuture.cpp`.
- **Integration role:** User contract/specification layer for behavior and guarantees.
- **Risks:** Minor doc typos exist (e.g., “undefiend”, “countinuations”); more importantly, drift risk versus evolving implementation.
- **Study notes:** Use as behavioral spec when reviewing regressions in `qfuture_impl.h`.

## `sources/desktop/qtbase/src/corelib/thread/qfuture_impl.h`
- **Purpose:** Template-heavy implementation of `QFuture` continuations, handlers, unwrapping, ready/make helpers, and `whenAll/whenAny`.
- **Important symbols/config:**
  - Type traits/resolution: `ResultTypeHelper`, `ArgResolver`, `EnableIfInvocable`, `isQFutureV`.
  - Continuation engine: `CompactContinuation` (sync/async/context execution).
  - Error/cancel handlers: `FailureHandler`, `CanceledHandler`.
  - Utilities: `UnwrapHandler`, `makeReady*`, `makeExceptionalFuture`.
  - Aggregation contexts: `WhenAllContext` (`QAtomicInteger<qsizetype> remaining`), `WhenAnyContext` (`QAtomicInt ready`).
- **Dependencies:** `qfutureinterface.h`, `qthreadpool.h`, `qexception.h`, `qpromise.h`, `qvariant.h`, atomics.
- **Integration role:** Core execution semantics behind most modern `QFuture` APIs.
- **Risks:**
  - Complex template/SFINAE pathways can create hard-to-diagnose compile errors.
  - Subtle lifecycle/threading behavior around context-bound continuations and cancellation propagation.
  - Exception-disabled vs enabled codepaths differ significantly.
- **Study notes:** Trace from `QFuture::then/onFailed/onCanceled` entrypoints to corresponding `create()` calls here; this file defines real chain semantics.

