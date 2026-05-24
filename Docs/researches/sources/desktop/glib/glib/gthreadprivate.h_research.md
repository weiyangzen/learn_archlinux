# Research: sources/desktop/glib/glib/gthreadprivate.h

Source group: `group-009847-0572c8842da4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/gtestutils.h`
- **Purpose:** Public test framework header for GLib: assertions, test registration/execution APIs, subprocess trap helpers, logging hooks, random helpers, and test environment options.
- **Important symbols/config:**
  - Assertion macros: `g_assert_*`, `g_assert_cmp*`, `g_assert_no_error`, `g_assert_error`, `g_assert_not_reached`.
  - Test lifecycle: `g_test_init()`, `g_test_run()`, `g_test_add_func()`, `g_test_add()`, `g_test_fail/skip/incomplete`.
  - Options: `G_TEST_OPTION_ISOLATE_DIRS`, `G_TEST_OPTION_NO_PRGNAME`, `G_TEST_OPTION_NONFATAL_ASSERTIONS`.
  - Version-gated behavior (`GLIB_VERSION_MIN_REQUIRED`) changes integer/memory assertion backends (`cmpint` vs `cmpnum`).
- **Dependencies:** GLib core headers (`gmessages`, `gstring`, `gerror`, `gslist`) plus C runtime (`errno`, `memcmp`, `strerror`).
- **Integration role:** Shared testing surface used across GLib modules and downstream projects; also exposes semi-internal stable-ABI test-suite builders (`g_test_create_case/suite`).
- **Risks:** `G_DISABLE_ASSERT` can neuter plain `g_assert()`; header mitigates by redefining `g_test_init()` to abort in that configuration. Many APIs are version/deprecation-sensitive (`trap_fork` deprecated).
- **Study notes:** Distinguish fatal assertion APIs (noreturn) vs nonfatal mode (`g_test_set_nonfatal_assertions`); understand trap migration path (`g_test_trap_subprocess*` + `GTestSubprocessFlags`).

## `sources/desktop/glib/glib/gthread-posix.c`
- **Purpose:** POSIX backend for GLib threading primitives and thread lifecycle.
- **Important symbols/config:**
  - Dual mutex/cond strategy: pthread-based path vs futex/native path (`USE_NATIVE_MUTEX` when futex + atomics available).
  - Lazy allocation patterns for `GMutex`, `GRecMutex`, `GRWLock`, `GCond`, `GPrivate` using atomic CAS.
  - Thread object `GThreadPosix` and system hooks: `g_system_thread_new/wait/exit/set_name/get_name`.
  - Futex lock state machine (`EMPTY/OWNED/CONTENDED`) and timed wait handling with `futex_time64` fallback logic.
- **Dependencies:** `pthread`, `sched`, `syscall/futex`, GLib atomics, slice allocator, logging/assert utilities.
- **Integration role:** Included directly by `gthread.c`; provides `_impl` functions that public APIs delegate to.
- **Risks:** Lowest-level primitives are intended to avoid higher-level GLib recursion, but this file still emits some GLib logging in places (`g_critical`, `g_error`); timed wait correctness depends on platform clock/futex ABI nuances.
- **Study notes:** Focus on memory-ordering macros (`exchange_acquire/release`, compare_exchange) and lock wakeup guarantees; review handling of `pthread_key_t` size mismatch for TLS portability.

## `sources/desktop/glib/glib/gthread-win32.c`
- **Purpose:** Windows backend for GLib threading primitives and thread lifecycle.
- **Important symbols/config:**
  - Uses SRW locks + condition variables for `GMutex`/`GRWLock`/`GCond`.
  - `GRecMutex` backed by `CRITICAL_SECTION` with lazy init.
  - TLS via `TlsAlloc/TlsGetValue/TlsSetValue` and destructor list replay on thread detach.
  - Thread naming via `SetThreadDescription` (preferred) with debugger exception fallback.
- **Dependencies:** Win32 API (`windows.h`, `_beginthreadex`, SRW/CondVar APIs), GLib atomics/slice/helpers.
- **Integration role:** Platform `_impl` provider included by `gthread.c` when `THREADS_WIN32`.
- **Risks:** TLS index `0` special-case workaround indicates subtle platform edge case; destructor list is lock-free read + atomic prepend, so ordering assumptions matter; `g_system_thread_get_name()` is unimplemented (returns empty).
- **Study notes:** Understand why non-MSVC path installs vectored exception handler and why it’s ordered after ASAN handlers.

## `sources/desktop/glib/glib/gthread.c`
- **Purpose:** Public threading API implementation and cross-platform coordination layer.
- **Important symbols/config:**
  - Includes backend C file directly (`gthread-posix.c` or `gthread-win32.c`) for inlineable `_impl` calls.
  - One-time init machinery: `g_once_impl`, `g_once_init_enter/leave`, pointer variants.
  - Thread object lifecycle: `g_thread_new/try_new/join/exit/self/ref/unref`, `g_thread_proxy`.
  - Processor count probing with platform-specific affinity/perf-core logic (`g_get_num_processors`).
- **Dependencies:** `gthreadprivate.h`, atomics, condition/mutex APIs, trace hooks, backend implementation.
- **Integration role:** Central API façade consumed by all GLib users; ties internal `GRealThread` to platform threads.
- **Risks:** `g_once_*` misuse can deadlock (recursive same-once); `g_thread_join()` on same thread from multiple joiners is UB by contract; external threads get synthetic `GRealThread` with limited operations.
- **Study notes:** The `g_once` fast path depends on atomic acquire/release compile-time feature tests; this affects performance and visibility semantics.

## `sources/desktop/glib/glib/gthread.h`
- **Purpose:** Public thread/synchronization API declarations and key inline macros.
- **Important symbols/config:**
  - Opaque-ish storage structs/unions for `GMutex`, `GCond`, `GRWLock`, `GRecMutex`, `GPrivate`, `GOnce`.
  - Lock convenience macros: `G_LOCK_DEFINE`, `G_LOCK/G_UNLOCK/G_TRYLOCK`.
  - One-time init macros and fast-path `g_once` macro with atomic checks.
  - RAII-style lock helpers (`g_mutex_locker_new/free`, `G_MUTEX_AUTO_LOCK`, and rec/rw variants) under `g_autoptr`.
- **Dependencies:** `gatomic.h`, `gerror.h`, `gutils.h`.
- **Integration role:** Contract surface for `gthread.c` and all client code; ABI layout constraints are critical.
- **Risks:** Some macros are compiler-specific (`__GNUC__`, `g_autoptr`); misuse of static-vs-dynamic init semantics leads to UB.
- **Study notes:** Pay attention to API availability/deprecation tags and macro-overloaded function names (`g_once_init_enter` macro calling symbol of same name).

## `sources/desktop/glib/glib/gthreadpool.c`
- **Purpose:** GLib thread pool implementation with exclusive and shared (global) worker models.
- **Important symbols/config:**
  - Internal `GRealThreadPool` state (`queue`, `cond`, `max_threads`, `num_threads`, flags).
  - Global idle-thread management: `unused_thread_queue`, `max_unused_threads`, `max_idle_time`, wakeup marker protocol.
  - Non-exclusive pool spawn helper thread (`pool-spawner`) to stabilize inherited scheduler settings.
  - Lifecycle APIs: `new/new_full`, `push`, `set_max_threads`, `free`, idle-thread controls, queue sorting/move-to-front.
- **Dependencies:** `GAsyncQueue` (plus private queue mutex accessor), `GThread`, `GCond`, atomics, utilities.
- **Integration role:** Higher-level concurrency primitive built on `gthread`; shared by subsystems needing bounded async work.
- **Risks:** Complex coordination around shutdown (`immediate`, `waiting`, dummy wake items) is error-prone; fairness and ordering are best-effort when multiple workers run; global shared-thread policy can affect latency across pools.
- **Study notes:** Trace queue length semantics (`g_async_queue_length_unlocked` negative values indicate waiting threads) and why dummy item cleanup in `g_thread_pool_free_internal()` is mandatory.

## `sources/desktop/glib/glib/gthreadpool.h`
- **Purpose:** Public thread pool API declaration.
- **Important symbols/config:**
  - Public `GThreadPool` struct fields: `func`, `user_data`, `exclusive`.
  - APIs for pool creation, push/free, sizing, queue ordering, and global idle-thread policy.
  - `g_thread_pool_new_full()` adds `item_free_func` for unprocessed-task cleanup.
- **Dependencies:** `gthread.h`.
- **Integration role:** External contract over `gthreadpool.c`; lets consumers configure throughput and resource usage.
- **Risks:** API allows powerful global tuning (`set_max_unused_threads`, idle time) that can unintentionally impact unrelated pools in-process.
- **Study notes:** Distinguish per-pool max threads from global unused-thread limits.

## `sources/desktop/glib/glib/gthreadprivate.h`
- **Purpose:** Internal thread subsystem declarations and platform syscall helpers.
- **Important symbols/config:**
  - Internal `GRealThread` layout (public `GThread` header + refcount/ownership/name/retval).
  - Platform bridge prototypes (`g_system_thread_*`) used by `gthread.c`.
  - `g_futex_simple` macro family handling `futex_time64`/`futex`, `ENOSYS` fallback, Android API guard, and `EAGAIN` errno restoration.
- **Dependencies:** `deprecated/gthread.h`, kernel futex headers/syscalls when enabled.
- **Integration role:** Shared internal boundary between generic thread logic and backend implementations.
- **Risks:** ABI expectations for `GRealThread` and futex syscall signatures are fragile; timeout-bearing futex calls intentionally excluded from `g_futex_simple`.
- **Study notes:** The errno-preservation behavior is deliberate to avoid polluting caller state on expected futex races.

## `sources/desktop/glib/glib/gtimer.c`
- **Purpose:** Timer/sleep/time-conversion implementation utilities.
- **Important symbols/config:**
  - `GTimer` tracks monotonic `start/end` plus `active` bit.
  - Core APIs: `g_timer_new/start/stop/reset/continue/elapsed/is_active`.
  - `g_usleep()` cross-platform sleep (`Sleep` vs `nanosleep` loop on `EINTR`).
  - Deprecated `GTimeVal` helpers: add and ISO8601 parse/format conversion.
- **Dependencies:** `g_get_monotonic_time()` from main time APIs, libc time functions, platform sleep APIs.
- **Integration role:** Used by tests and runtime code for elapsed measurements and coarse waiting.
- **Risks:** Deprecated `GTimeVal` APIs are not Y2038-safe on 32-bit; `g_timer_reset()` intentionally redundant; sleep precision is OS-dependent.
- **Study notes:** ISO8601 parser accepts multiple forms and leap-second range up to `61`, but behavior depends on `mktime`/`timegm` platform semantics.

## `sources/desktop/glib/glib/gtimer.h`
- **Purpose:** Public timer/time helper declarations and constants.
- **Important symbols/config:**
  - `GTimer` API declarations.
  - Constants: `G_USEC_PER_SEC`, `G_NSEC_PER_SEC` (since 2.88).
  - Declares deprecated `GTimeVal` helpers with replacement guidance via deprecation annotations.
- **Dependencies:** `gtypes.h`.
- **Integration role:** Public contract for timing and legacy time-value conversion APIs.
- **Risks:** Consumers may still use deprecated conversion functions; portability depends on respecting deprecation and moving to `GDateTime`/64-bit time APIs.
- **Study notes:** Availability macros are useful when auditing cross-version compatibility in downstream projects.

