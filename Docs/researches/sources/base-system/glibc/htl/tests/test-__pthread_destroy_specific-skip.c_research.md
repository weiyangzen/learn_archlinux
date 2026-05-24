# Research: sources/base-system/glibc/htl/tests/test-__pthread_destroy_specific-skip.c

Source group: `group-002294-63a9622da7e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/htl/tests/Makefile`
- **Purpose:** Builds and runs HTL `libpthread` C tests as dynamic and static binaries.
- **Important symbols/config:** `INSTALL_ROOT_CPPFLAGS/LDFLAGS` (tests against installed tree), `CHECK_SRC`, derived `CHECK_OBJS`/`CHECK_PROGS`, `LDLIBS=-lpthread`, `CFLAGS=-Wall -g`.
- **Dependencies:** `CC`, pthread library, optional installed headers/libs under `INSTALL_ROOT`.
- **Integration role:** Primary harness for `make check` in this directory.
- **Risks/study notes:** `check` prints failures but does not propagate them as a make failure; static builds may fail on some setups; `test-4.c`/`test-5.c` exist but are not in `CHECK_SRC`.

## `sources/base-system/glibc/htl/tests/README`
- **Purpose:** Documents how to run tests against an installed `libpthread` package.
- **Important symbols/config:** `INSTALL_ROOT` passed to `make -C .../tests`.
- **Dependencies:** Prior configure/build/install of `libpthread`.
- **Integration role:** Operator instructions for out-of-tree validation.
- **Risks/study notes:** Assumes path/layout and manual workflow; no mention of expected pass/fail reporting behavior.

## `sources/base-system/glibc/htl/tests/test-1.c`
- **Purpose:** Stress basic mutex lock/unlock and thread join behavior.
- **Important symbols/config:** `THREADS=500`, `foo()` locks/unlocks per-thread mutex and returns mutex pointer.
- **Dependencies:** `pthread_create/join`, `pthread_mutex_*`, `sched_yield`.
- **Integration role:** Regression for high-count thread+mutex interactions.
- **Risks/study notes:** Heavy thread count can be resource-sensitive and scheduler-dependent.

## `sources/base-system/glibc/htl/tests/test-10.c`
- **Purpose:** Verifies `PTHREAD_MUTEX_ERRORCHECK` semantics.
- **Important symbols/config:** Expects `EDEADLK` on relock by owner and `EPERM` on extra unlock.
- **Dependencies:** `pthread_mutexattr_*`, `pthread_mutex_*`, `errno` constants.
- **Integration role:** Behavioral conformance test for error-checking mutex type.
- **Risks/study notes:** Narrow API path coverage; no multithread contention scenario.

## `sources/base-system/glibc/htl/tests/test-11.c`
- **Purpose:** Tests rwlock attrs/defaults and lock state transitions.
- **Important symbols/config:** Checks default `PTHREAD_PROCESS_PRIVATE`; exercises `rdlock/wrlock/try*` and `EBUSY`.
- **Dependencies:** `pthread_rwlock*`, `pthread_create/join`, globals `a/b` guarded by rwlock.
- **Integration role:** Core rwlock correctness and attribute sanity.
- **Risks/study notes:** `THREADS=1` gives limited concurrent-reader stress; relies on yields for interleaving.

## `sources/base-system/glibc/htl/tests/test-12.c`
- **Purpose:** Tests `pthread_getconcurrency`/`pthread_setconcurrency`.
- **Important symbols/config:** Expects initial `0`, `EINVAL` for `-1`, and successful set/readback of `4`.
- **Dependencies:** pthread concurrency APIs and errno values.
- **Integration role:** Validates legacy concurrency-level interface behavior.
- **Risks/study notes:** API is often advisory; strict value expectations may vary by implementation policy.

## `sources/base-system/glibc/htl/tests/test-13.c`
- **Purpose:** Tests condition variable attributes plus `pthread_cond_timedwait` timeout behavior.
- **Important symbols/config:** Builds absolute timeout from `gettimeofday`; accepts ~0.9s–1.1s wait window.
- **Dependencies:** `pthread_cond*`, mutex, wall-clock time APIs.
- **Integration role:** Timeout-path correctness and default condattr behavior.
- **Risks/study notes:** Wall-clock/scheduling jitter and time adjustments can make timing-based assertions flaky.

## `sources/base-system/glibc/htl/tests/test-14.c`
- **Purpose:** Tests `pthread_mutex_timedlock` timeout on self-deadlock with default mutex.
- **Important symbols/config:** Locks mutex, then timedlocks same mutex; expects `ETIMEDOUT` near 1 second.
- **Dependencies:** `pthread_mutex_*`, timed lock, wall-clock time.
- **Integration role:** Validates timed mutex wait path without second thread.
- **Risks/study notes:** Assumes default mutex re-lock blocks (non-recursive behavior); timing window can be noisy.

## `sources/base-system/glibc/htl/tests/test-15.c`
- **Purpose:** Tests `pthread_rwlock_timedrdlock` and `pthread_rwlock_timedwrlock` under contention.
- **Important symbols/config:** Global `rwlock` held as writer; `THREADS=10` each times out after ~1 second.
- **Dependencies:** rwlock timed APIs, thread creation/join, timing APIs.
- **Integration role:** Multi-thread timeout regression for both read/write timed paths.
- **Risks/study notes:** Non-portable casts/prints (`void*`/`pthread_t` with `%d`); timing-based flake potential.

## `sources/base-system/glibc/htl/tests/test-16.c`
- **Purpose:** Tests thread-directed signal delivery via `pthread_kill`.
- **Important symbols/config:** Worker sends `SIGINFO` to self; handler asserts running on `testthread` and flips global `i`.
- **Dependencies:** `pthread_kill`, `sigaction`, `hurd/signal.h` (`SIGINFO` availability).
- **Integration role:** Hurd/HTL-specific signal-thread routing check.
- **Risks/study notes:** Highly platform-specific (`SIGINFO`, Hurd headers); busy-wait sync via `sched_yield`.

## `sources/base-system/glibc/htl/tests/test-17.c`
- **Purpose:** Ensures key reuse does not leak stale thread-specific values.
- **Important symbols/config:** Repeated `pthread_key_create`/`setspecific`/`getspecific`/`key_delete` in `work(iter)`.
- **Dependencies:** TSD key APIs and assert-based checks.
- **Integration role:** Regression for internal key slot reuse hygiene.
- **Risks/study notes:** Integer-to-pointer value encoding is non-portable but common in tests.

## `sources/base-system/glibc/htl/tests/test-2.c`
- **Purpose:** Tests detach semantics and invalid operations on detached threads.
- **Important symbols/config:** Second `pthread_detach` and `pthread_join` expected to return `EINVAL`.
- **Dependencies:** `pthread_create/detach/join`, infinite-yield worker.
- **Integration role:** Validates thread lifecycle state transitions.
- **Risks/study notes:** Worker never exits; process-level test may leave runtime activity until program termination.

## `sources/base-system/glibc/htl/tests/test-3.c`
- **Purpose:** Smoke-tests pthread attribute getters/setters.
- **Important symbols/config:** Macro-driven `pthread_attr_get*` then `set*` with fetched values; also `getstack/setstack`.
- **Dependencies:** `pthread_attr_*`, scheduler param structures.
- **Integration role:** Broad API surface sanity check for attr plumbing.
- **Risks/study notes:** Mostly round-trip checks; does not validate semantic effects on created threads.

## `sources/base-system/glibc/htl/tests/test-4.c`
- **Purpose:** Tests stack guard behavior by provoking stack overflow in child process.
- **Important symbols/config:** `fork`, guard size set to half stack, thread `alloca(3/4 stacksize)`, parent expects child non-zero exit.
- **Dependencies:** pthread attrs, process control (`fork`, `waitpid`), guard support.
- **Integration role:** Crash/isolation test for guard-page protection.
- **Risks/study notes:** Not in `CHECK_SRC`; behavior is platform/resource dependent; writes via `sizeof foo` (pointer size) make overflow trigger mechanism subtle.

## `sources/base-system/glibc/htl/tests/test-5.c`
- **Purpose:** Tests process behavior when a thread segfaults.
- **Important symbols/config:** Child creates thread that writes to null; parent expects abnormal child status.
- **Dependencies:** pthreads, `fork`/`waitpid`, `setrlimit(RLIMIT_CORE)`.
- **Integration role:** Signal/fatal-thread handling regression at process level.
- **Risks/study notes:** Not in `CHECK_SRC`; platform signal/core-dump semantics may vary.

## `sources/base-system/glibc/htl/tests/test-6.c`
- **Purpose:** Tests barrier functionality and serial-thread return value.
- **Important symbols/config:** `THREADS=500`, `WAITS=3`, barrier count `THREADS+1`, checks exactly one `PTHREAD_BARRIER_SERIAL_THREAD`.
- **Dependencies:** barrier APIs, mass thread create/join.
- **Integration role:** Synchronization primitive stress and correctness.
- **Risks/study notes:** High thread count and verbose output can stress runtime and logs.

## `sources/base-system/glibc/htl/tests/test-7.c`
- **Purpose:** Tests thread-specific data creation/use/destructors at scale.
- **Important symbols/config:** `THREADS=10`, `KEYS=400`; each thread sets all keys; destructor validates stored `pthread_self`.
- **Dependencies:** `pthread_key_create/getspecific/setspecific`, destructor callbacks.
- **Integration role:** TSD capacity and cleanup behavior regression.
- **Risks/study notes:** Very chatty output; assumes key `0` is invalid (`EINVAL`), which is implementation-dependent.

## `sources/base-system/glibc/htl/tests/test-8.c`
- **Purpose:** Tests `pthread_once` one-time initialization under concurrency.
- **Important symbols/config:** `inc_var_once`, 10 worker threads plus main-thread loop call `pthread_once`; final `var==1`.
- **Dependencies:** `pthread_once`, pthread create/join.
- **Integration role:** One-time init race safety check.
- **Risks/study notes:** Does not check return code from `pthread_once`; relies on assert of final side effect.

## `sources/base-system/glibc/htl/tests/test-9.c`
- **Purpose:** Tests recursive mutex behavior.
- **Important symbols/config:** Mutex type `PTHREAD_MUTEX_RECURSIVE`; repeated nested lock/unlock (500 depth) per thread.
- **Dependencies:** mutex attr/type APIs, thread create/join.
- **Integration role:** Recursive lock semantics and ownership consistency regression.
- **Risks/study notes:** Stores `pthread_self()` in `int` (`foo`), which is non-portable on wider `pthread_t`.

## `sources/base-system/glibc/htl/tests/test-__pthread_destroy_specific-skip.c`
- **Purpose:** Verifies internal TSD cleanup (`__pthread_destroy_specific`) correctly skips deleted key slots.
- **Important symbols/config:** `N_k=42`; create/set all keys, delete even keys, exit thread; destructor `d()` checks odd-key destruction sequence via volatile `v`.
- **Dependencies:** pthread keys/destructors, thread exit/join, `error()` reporting.
- **Integration role:** Targeted regression for internal key-table iteration behavior after sparse deletions.
- **Risks/study notes:** Encodes expectation of destructor traversal order; intentionally implementation-specific to HTL internals.

