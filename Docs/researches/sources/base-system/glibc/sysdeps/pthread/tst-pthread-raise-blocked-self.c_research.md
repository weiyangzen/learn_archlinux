# Research: sources/base-system/glibc/sysdeps/pthread/tst-pthread-raise-blocked-self.c

Source group: `group-002981-268a8225ce7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-mtx-timedlock.c`
- **Purpose/role:** C11 `mtx_timedlock` race test with parent/child threads sharing one timed mutex; validates both success and timeout outcomes.
- **Key symbols/config + deps:** `mutex`, `shrd_counter`, `wait_time`, `choose_action`; uses `<threads.h>`, `clock_gettime`, glibc `support/check.h` + `support/test-driver.c`.
- **Risks + study notes:** Uses near-immediate timeout (`tv_nsec += 1`), so outcome is intentionally nondeterministic (`shrd_counter` in `{1,2}`); good reference for tolerant concurrency assertions.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-mtx-trylock.c`
- **Purpose/role:** C11 `mtx_trylock` counterpart of timedlock test; verifies busy vs success race behavior.
- **Key symbols/config + deps:** `choose_action` handles `thrd_success`, `thrd_busy`, `thrd_error`; uses `mtx_init(..., mtx_timed)` and C11 thread APIs.
- **Risks + study notes:** Also race-tolerant (`shrd_counter` must be `1` or `2`); useful for validating non-blocking lock semantics under contention.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-mutex-errorcheck.c`
- **Purpose/role:** Confirms error-checking pthread mutex returns `EDEADLK` when same thread timed-locks twice.
- **Key symbols/config + deps:** `PTHREAD_MUTEX_ERRORCHECK`, `pthread_mutex_timedlock`, `TEST_COMPARE`; `timespec tms={0}`.
- **Risks + study notes:** Tight, deterministic API-contract test for self-deadlock detection path.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-mutex1.c`
- **Purpose/role:** Baseline mutex init/lock/unlock/destroy validation with optional external `ATTR`.
- **Key symbols/config + deps:** Macros `ATTR`, `ATTR_NULL`; diagnostic suppression around `pthread_mutexattr_destroy(NULL)` warning path.
- **Risks + study notes:** Template-friendly test; behavior depends on compile-time `ATTR` injection and may return success when unsupported mutex types (`ENOTSUP`).

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-mutex11.c`
- **Purpose/role:** Verifies `pthread_mutex_clocklock` rejects invalid/unsupported clocks with `EINVAL`.
- **Key symbols/config + deps:** `test_bad_clockid`, `NOT_A_VALID_CLOCK`; conditional `CLOCK_*` feature macros.
- **Risks + study notes:** Has a likely typo (`CLOCK_THREAD_CPUTIME_ID` block tests `CLOCK_PROCESS_CPUTIME_ID` again); still checks broad invalid-clock matrix.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-mutex2.c`
- **Purpose/role:** Error-check mutex semantics across two threads: `EPERM`, `EBUSY`, `EDEADLK`, ownership transitions.
- **Key symbols/config + deps:** Global `m`, barrier `b`, worker `tf`; optional `ENABLE_PI` with priority inheritance.
- **Risks + study notes:** Strong sequencing via barriers; good specimen for owner-check behavior under thread handoff.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-mutex3.c`
- **Purpose/role:** Recursive mutex behavior test across same-thread recursion and cross-thread ownership checks.
- **Key symbols/config + deps:** `PTHREAD_MUTEX_RECURSIVE`, barrier synchronization, child `trylock/unlock` checks.
- **Risks + study notes:** Validates recursion depth unlock requirements and `EPERM` on non-owner unlocks.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-mutex4.c`
- **Purpose/role:** Process-shared mutex + barrier test across `fork`, including pshared attribute checks.
- **Key symbols/config + deps:** `mmap` shared page, aligned `pthread_mutex_t`/`pthread_barrier_t`, `PTHREAD_PROCESS_SHARED`.
- **Risks + study notes:** Exercises cross-process lock ownership correctness; manual shared-memory layout/alignment is critical.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-mutex5.c`
- **Purpose/role:** Timed/clock mutex lock timeout and argument-validation test (`timedlock` and `clocklock`).
- **Key symbols/config + deps:** `do_test_clock`, `CLOCK_USE_TIMEDLOCK` sentinel, `support/timespec.h`, optional PI/PP protocol setup.
- **Risks + study notes:** Checks timing bounds and invalid `tv_nsec`; includes monotonic result split for PI (`ETIMEDOUT` vs `EINVAL`).

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-mutex6.c`
- **Purpose/role:** Deadlock-hang test: second lock on same mutex should block forever (guarded by delayed exit).
- **Key symbols/config + deps:** `delayed_exit(1)`, `xpthread_mutex_lock`; compile-time `ATTR`.
- **Risks + study notes:** Negative-progress test; correctness is “does not return,” so harness timeout behavior is central.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-mutex7.c`
- **Purpose/role:** High-contention mutex stress template with configurable mutex type/robustness and many threads/rounds.
- **Key symbols/config + deps:** Macros `TYPE`, `ROBUST`, `DELAY_NSEC`, `ROUNDS`, `N`; per-thread lock/unlock loop.
- **Risks + study notes:** Template reused by robust variants; timing-sensitive contention coverage rather than strict deterministic ordering.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-mutex9.c`
- **Purpose/role:** Cross-process recursive+pshared mutex timedlock/clocklock behavior during owner death/blocked states.
- **Key symbols/config + deps:** shared `mmap` mutex, fork, child `alarm(1)` + blocking `pthread_mutex_lock`.
- **Risks + study notes:** Ensures timeout path is hit before forced signal termination; validates robust behavior of timed waits around process boundaries.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-once1.c`
- **Purpose/role:** Basic `pthread_once` idempotency check in single thread.
- **Key symbols/config + deps:** `once`, `global`, `once_handler`.
- **Risks + study notes:** Minimal contract test (`global` must be exactly 1).

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-once2.c`
- **Purpose/role:** Multi-thread `pthread_once` serialization test with slow initializer.
- **Key symbols/config + deps:** `N=100`, `once_handler` sleeps 2s, each thread verifies `global==1`.
- **Risks + study notes:** Detects duplicate initialization under contention.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-once3.c`
- **Purpose/role:** Cancellation during `pthread_once` init should allow future successful re-run of init routine.
- **Key symbols/config + deps:** `once_handler1` blocks on condvar; thread is canceled; cleanup handler `cl`; then `once_handler2` must run.
- **Risks + study notes:** Sensitive cancellation-state test; validates once-control reset semantics after canceled initializer.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-once4.c`
- **Purpose/role:** Variant of once-cancellation test with second thread also waiting to call `pthread_once`.
- **Key symbols/config + deps:** threads `tf1`/`tf2`, barrier choreography, cancel first thread then ensure second completes once.
- **Risks + study notes:** Tests waiter handoff correctness when initializing thread is canceled.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-oncex3.c`
- **Purpose/role:** Build variant wrapper including `tst-once3.c`.
- **Key symbols/config + deps:** Single `#include` composition.
- **Risks + study notes:** Behavior fully inherited; variant likely used for alt build/ABI configs.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-oncex4.c`
- **Purpose/role:** Wrapper variant including `tst-once4.c`.
- **Key symbols/config + deps:** Include-only file.
- **Risks + study notes:** Same logic as base; integration value is matrix expansion.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-oncey3.c`
- **Purpose/role:** Additional wrapper variant of `tst-once3.c`.
- **Key symbols/config + deps:** Include-only.
- **Risks + study notes:** Maintains multi-configuration coverage without duplicating logic.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-oncey4.c`
- **Purpose/role:** Additional wrapper variant of `tst-once4.c`.
- **Key symbols/config + deps:** Include-only.
- **Risks + study notes:** Same as above; focus is test-matrix reuse.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pt-align.c`
- **Purpose/role:** Verifies stack alignment in main and created pthread.
- **Key symbols/config + deps:** `TEST_STACK_ALIGN()` from `<tst-stack-align.h>`, thread `tf`.
- **Risks + study notes:** Architecture-sensitive; catches ABI stack alignment regressions.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pt-align3.c`
- **Purpose/role:** Same stack-alignment check inside `pthread_once` callback.
- **Key symbols/config + deps:** global `once`, `once_test`, `TEST_STACK_ALIGN`.
- **Risks + study notes:** Targets call-path-specific alignment (once trampoline/internal call frames).

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pt-popen1.c`
- **Purpose/role:** Regression-style sanity: `popen/pclose` then pthread create/join in same process.
- **Key symbols/config + deps:** command `echo something`, `dummy` thread.
- **Risks + study notes:** Looks for stdio/process/thread interaction regressions.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pt-sysconf.c`
- **Purpose/role:** Checks no fixed thread-count limit is advertised.
- **Key symbols/config + deps:** `PTHREAD_THREADS_MAX` header macro and `sysconf(_SC_THREAD_THREADS_MAX)`.
- **Risks + study notes:** Validates API reporting contract, not runtime scaling.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pt-tls1.c`
- **Purpose/role:** TLS alignment and per-thread initialization test for `__thread` struct with strict alignments.
- **Key symbols/config + deps:** `__thread struct test_s s` (`initial-exec`), `check_alignment`, `xpthread_*` wrappers.
- **Risks + study notes:** Includes custom misaligned user stack case; strong coverage for TLS layout correctness.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pt-tls2.c`
- **Purpose/role:** Validates thread-local function-pointer TLS (`local-exec`) under signal handler execution.
- **Key symbols/config + deps:** per-thread `fp`, signal `SIGUSR1`, semaphore `s`, barriers, callback table `cb0..cb9`.
- **Risks + study notes:** Async-signal + TLS interaction is subtle; test stresses correct per-thread TLS access from handler context.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pt-tls4.c`
- **Purpose/role:** Stress TLS in dlopen/dlclose modules under concurrent thread execution.
- **Key symbols/config + deps:** modules `tst-tls4moda.so`/`tst-tls4modb.so`, dynamic `dlsym(test1/test2)`, barriers `b2/b3`.
- **Risks + study notes:** Exercises loader + TLS lifecycle synchronization; good integration test for dynamic TLS correctness.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pt-vfork1.c`
- **Purpose/role:** pthread-scoped wrapper around `posix/tst-vfork1.c`.
- **Key symbols/config + deps:** include-only reuse.
- **Risks + study notes:** Behavior defined in POSIX source; this file extends pthread build coverage.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pt-vfork2.c`
- **Purpose/role:** pthread-scoped wrapper around `posix/tst-vfork2.c`.
- **Key symbols/config + deps:** include-only reuse.
- **Risks + study notes:** Same integration role as `tst-pt-vfork1.c`.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pthread-exit-signal.c`
- **Purpose/role:** Regression test for bug 28607: blocked pending signal must not fire during thread exit.
- **Key symbols/config + deps:** `threadfunc` blocks all signals, sends `SIGUSR1` to self, exits.
- **Risks + study notes:** Compact but high-value exit-path signal-mask restoration check.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pthread-exited.c`
- **Purpose/role:** Ensures certain pthread ops return `ESRCH` on terminated joinable threads; contrasts detached-running threads.
- **Key symbols/config + deps:** `do_test_default`, `do_test_detached`, `support_wait_for_thread_exit`, UID drop from root to nobody.
- **Risks + study notes:** Privilege-dependent branch and scheduler calls (`SCHED_FIFO`) may vary by environment.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pthread-mutexattr-2.c`
- **Purpose/role:** Valid/invalid `pthread_mutexattr_settype/gettype` coverage.
- **Key symbols/config + deps:** `do_test_kind`, tests `NORMAL/ERRORCHECK/RECURSIVE/DEFAULT` + invalid `123456789`.
- **Risks + study notes:** Good strict API conformance check for error handling (`EINVAL`).

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pthread-mutexattr.c`
- **Purpose/role:** Sanity that `pthread_mutexattr_gettype` returns a value accepted by `settype`.
- **Key symbols/config + deps:** simple init/set/get/set roundtrip using `PTHREAD_MUTEX_DEFAULT`.
- **Risks + study notes:** Older style error-reporting; low concurrency complexity.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pthread-raise-blocked-self.c`
- **Purpose/role:** Verifies `raise` targets current thread and deferred delivery while blocked.
- **Key symbols/config + deps:** signal handler stores `signal_thread`, blocked mask/unblock flow, helper thread for distinct thread ID.
- **Risks + study notes:** Race mitigated with barrier + delay; checks bug 28407-like behavior.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pthread-setuid-loop.c`
- **Purpose/role:** Deadlock regression (bug 28361) around repeated `setuid` with thread create/exit.
- **Key symbols/config + deps:** `threads=4`, `iterations=5000`, per-thread `setuid(uid)`.
- **Risks + study notes:** Primarily liveness/stress; failures may be intermittent timing deadlocks.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pthread_cancel-exited.c`
- **Purpose/role:** Verifies cancel path on kernel-exited thread succeeds (no spurious failure).
- **Key symbols/config + deps:** create noop thread, `support_wait_for_thread_exit`, `xpthread_cancel`, join.
- **Risks + study notes:** Depends on helper’s notion of “kernel-exited but joinable”.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pthread_cancel-select-loop.c`
- **Purpose/role:** Stress race in cancellation during thread exit (`select` cancellation window, bug 12889 lineage).
- **Key symbols/config + deps:** timeout thread sets global flag after 5s; loop create/cancel/join blocked-select threads.
- **Risks + study notes:** probabilistic stress test; validates no spurious ESRCH-like cancel failures.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pthread_kill-exited.c`
- **Purpose/role:** Confirms default `pthread_kill` succeeds for exited thread; compatibility symbol may still return `ESRCH`.
- **Key symbols/config + deps:** `compat_symbol_reference` for `GLIBC_2_0` `pthread_kill`, `xpthread_kill`.
- **Risks + study notes:** ABI-compat split is key study point (new vs old symbol behavior).

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-pthread_kill-exiting.c`
- **Purpose/role:** Stresses `pthread_kill` while target thread is in exit window.
- **Key symbols/config + deps:** sender threads, target thread, two barriers, timeout-driven loop, ignored `SIGUSR1`.
- **Risks + study notes:** Highly concurrency-sensitive liveness check; success criterion is no failure/hang.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-raise1.c`
- **Purpose/role:** Simple `raise(SIGUSR1)` handler invocation count test.
- **Key symbols/config + deps:** global `count`, handler `sh`, two raises.
- **Risks + study notes:** Standalone `main`-style test (not `test-skeleton`); basic signal delivery sanity.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-robust1.c`
- **Purpose/role:** Core robust-mutex recovery test template (owner death, `EOWNERDEAD`, consistency restoration).
- **Key symbols/config + deps:** mutexes `m1/m2`, barrier `b`, macros `LOCK`, `NOT_CONSISTENT`, `AFTER_JOIN`, `PREPARE_TMO`, optional PI.
- **Risks + study notes:** Central parametrized base for multiple robust variants; compile-time macro matrix drives semantics.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-robust10.c`
- **Purpose/role:** Ensures robust `pthread_mutex_timedlock` returns `ETIMEDOUT` when mutex is held.
- **Key symbols/config + deps:** thread `thr` waits 1s absolute timeout; robust attr init.
- **Risks + study notes:** Focused timeout-path regression; no consistency-recovery path exercised.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-robust11.c`
- **Purpose/role:** Bug 21778 stress variant via `tst-mutex7.c` with robust normal mutex settings.
- **Key symbols/config + deps:** macro overrides (`TYPE`, `ROBUST`, `N=32`, etc.) then include template.
- **Risks + study notes:** Template inheritance; bug context is lock acquisition under robust settings.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-robust2.c`
- **Purpose/role:** Robust variant of base test using `trylock` and delayed join ordering.
- **Key symbols/config + deps:** `AFTER_JOIN=1`, `LOCK= pthread_mutex_trylock`, includes `tst-robust1.c`.
- **Risks + study notes:** Emphasizes nonblocking acquisition semantics in robust recovery flow.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-robust3.c`
- **Purpose/role:** Robust variant using far-future timeout lock operation.
- **Key symbols/config + deps:** `PREPARE_TMO` builds `tmo` (1h ahead), `LOCK= pthread_mutex_timedlock`.
- **Risks + study notes:** Tests timed robust path while avoiding real timeout during normal flow.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-robust4.c`
- **Purpose/role:** Base robust test variant where mutexes are intentionally left inconsistent.
- **Key symbols/config + deps:** `NOT_CONSISTENT=1` + include `tst-robust1.c`.
- **Risks + study notes:** Validates transition to `ENOTRECOVERABLE` after unlock without `pthread_mutex_consistent`.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-robust5.c`
- **Purpose/role:** `trylock` + not-consistent robust variant.
- **Key symbols/config + deps:** `NOT_CONSISTENT=1`, includes `tst-robust2.c`.
- **Risks + study notes:** Combines nonblocking acquire with irrecoverable-state expectations.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-robust6.c`
- **Purpose/role:** `timedlock` + not-consistent robust variant.
- **Key symbols/config + deps:** `NOT_CONSISTENT=1`, includes `tst-robust3.c`.
- **Risks + study notes:** Exercises timed robust-lock path into unrecoverable mutex state.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-robust7.c`
- **Purpose/role:** Robust mutex interaction with `pthread_cond_wait` and canceled waiters.
- **Key symbols/config + deps:** barrier, condvar `c`, robust mutex `m`, `first` flag controlling expected wait result.
- **Risks + study notes:** Subtle expectation: first waiter gets `0`, later waiter gets `EOWNERDEAD`; cancellation cleanup effects are central.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-robust8.c`
- **Purpose/role:** Heavy cross-process robust-pshared stress with random lock/trylock/timedlock activity and forced `SIGKILL`.
- **Key symbols/config + deps:** shared array `map[N=100]`, `THREADS=9`, `ROUNDS=5`, includes internal `<pthreadP.h>` for debug print.
- **Risks + study notes:** Long-running stress; intentionally chaotic schedule to detect leaked users/robust list issues after abrupt death.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-robust9.c`
- **Purpose/role:** Sequential owner-death recovery across three threads on one robust mutex.
- **Key symbols/config + deps:** worker locks, handles `EOWNERDEAD` via `pthread_mutex_consistent`, exits without unlock.
- **Risks + study notes:** Demonstrates repeated recovery chain; intentionally leaves mutex locked at thread exit.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-rwlock-tryrdlock-stall.c`
- **Purpose/role:** Regression stress for bug 23844 (`pthread_rwlock_tryrdlock` waiter stall).
- **Key symbols/config + deps:** `NTHREADS=32`, mixed writer/read-try/read-lock loop, `do_exit` atomic flag, 20s run.
- **Risks + study notes:** Probabilistic detection (comments note non-100% repro); timeout/joins detect stuck readers.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-rwlock-trywrlock-stall.c`
- **Purpose/role:** Companion bug 23844 regression for `pthread_rwlock_trywrlock` stall case.
- **Key symbols/config + deps:** same structure as tryrdlock test but with trywrlock/wrlock fallback, 10s run.
- **Risks + study notes:** Easier-to-trigger stall path; ensures no futex-used-bit loss in write-phase handoff.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-rwlock1.c`
- **Purpose/role:** Basic rwlock API sequence smoke test (rdlock nesting, wrlock, unlock, destroy).
- **Key symbols/config + deps:** local `pthread_rwlock_t r`; verbose success prints.
- **Risks + study notes:** Fundamental contract test; no multithread contention.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-rwlock12.c`
- **Purpose/role:** Process-shared rwlock timed try/lock behavior across fork.
- **Key symbols/config + deps:** shared mmap holds rwlock + mutex gate; child tests `try*lock` and timed*lock returning busy/timeout.
- **Risks + study notes:** Uses short timespec `{0,500000000}` without clock read; focuses on blocked-call error codes.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-rwlock13.c`
- **Purpose/role:** rwlock initialization robustness from non-zeroed memory (`0xaa` pattern).
- **Key symbols/config + deps:** `memset` then normal lock/unlock/destroy sequence.
- **Risks + study notes:** Catches init routines that incorrectly assume zero-initialized storage.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-rwlock14-time64.c`
- **Purpose/role:** time64 build wrapper for `tst-rwlock14.c`.
- **Key symbols/config + deps:** include-only.
- **Risks + study notes:** Ensures identical invalid-timespec behavior under time64 ABI/config.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-rwlock14.c`
- **Purpose/role:** Validates `EINVAL` for invalid `timespec` in timed/clock rwlock APIs (rd/wr, realtime/monotonic).
- **Key symbols/config + deps:** helper thread permanently holds `r` write lock; tests `tv_nsec=-1`, `1e9`, oversized values.
- **Risks + study notes:** Argument-validation regression guard; lock contention ensures call paths actually parse timeout args.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-rwlock16.c`
- **Purpose/role:** Tests reader-preferring rwlock wakeup behavior when reader steals ownership from blocked writer.
- **Key symbols/config + deps:** writers + producer/consumer readers, condvar signaling, semaphore-based stop.
- **Risks + study notes:** Liveness/fairness style test; depends on non-strict-writer-preference default rwlock type.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-rwlock4.c`
- **Purpose/role:** Cross-process rwlock pshared behavior with parent/child lock ping-pong.
- **Key symbols/config + deps:** shared mmap rwlock, pshared attr checks, fork, control byte `*p`.
- **Risks + study notes:** Tests ownership transfer across process boundary and trywrlock busy semantics.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-rwlock5.c`
- **Purpose/role:** Deadlock/hang negative test for rwlock writer contention.
- **Key symbols/config + deps:** main holds wrlock, child attempts wrlock and should block; guarded via `delayed_exit`.
- **Risks + study notes:** Success is non-return before timeout; good for catching accidental lock stealing.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem1.c`
- **Purpose/role:** Basic unnamed semaphore API behavior (`wait`, `post`, `trywait`, `EAGAIN`, destroy).
- **Key symbols/config + deps:** local `sem_t s`, `TEMP_FAILURE_RETRY`.
- **Risks + study notes:** Straight contract test for single-thread semantics.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem10.c`
- **Purpose/role:** Ensures `sem_timedwait` timeout and cancellation type preservation.
- **Key symbols/config + deps:** absolute timeout set to “yesterday,” checks `errno==ETIMEDOUT`, `pthread_setcanceltype`.
- **Risks + study notes:** Validates no side-effect on thread cancellation mode.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem14.c`
- **Purpose/role:** Race stress for `sem_post` bug 14532.
- **Key symbols/config + deps:** `NTHREADS=10`, `NITER=100000`, shared `c` increment under semaphore guard.
- **Risks + study notes:** High-iteration contention test; checks both API errors and final count integrity.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem15.c`
- **Purpose/role:** `SEM_VALUE_MAX` overflow detection (`EOVERFLOW`) regression.
- **Key symbols/config + deps:** init at `SEM_VALUE_MAX`, `sem_post` expected failure, `sem_getvalue` consistency checks.
- **Risks + study notes:** Good boundary-value test for semaphore counter saturation.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem16.c`
- **Purpose/role:** Tests cancellation handling around `sem_unlink`/`sem_open` (BZ 15765).
- **Key symbols/config + deps:** thread toggles cancel state, sync semaphore `sem`, named semaphore `/glibc-tst-sem16`.
- **Risks + study notes:** Ensures these operations do not act as cancellation points in this flow.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem18.c`
- **Purpose/role:** Verifies `sem_open` without create on missing name fails with `ENOENT`.
- **Key symbols/config + deps:** `sem_unlink` cleanup + `TEST_COMPARE(errno, ENOENT)`.
- **Risks + study notes:** Focused recent regression/sanity case.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem19.c`
- **Purpose/role:** Threaded `sem_trywait` behavior before and after another thread posts.
- **Key symbols/config + deps:** mutex gate `lock`, sem `sem`, worker posts while holding lock.
- **Risks + study notes:** Busy-loop polling for eventual success; could be timeout-sensitive under extreme scheduler delays.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem2.c`
- **Purpose/role:** Blocking `sem_wait` should not return (timeout-guarded negative test).
- **Key symbols/config + deps:** `sem_init(...,0)`, `delayed_exit(1)`, wait on empty semaphore.
- **Risks + study notes:** Harness timing drives pass/fail semantics.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem3.c`
- **Purpose/role:** Process-shared unnamed semaphore behavior across fork with shared memory.
- **Key symbols/config + deps:** mmap-backed `sem_t`, parent consumes initial token, child posts, parent waits.
- **Risks + study notes:** Includes `trywait` `EAGAIN` check pre-fork; validates interprocess wakeup.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem4.c`
- **Purpose/role:** Named semaphore create/exclusive/open/value semantics across fork.
- **Key symbols/config + deps:** `sem_open` with `O_CREAT` and `O_EXCL`, `sem_getvalue`, `sem_wait/post`.
- **Risks + study notes:** Handles unsupported/permission environments (`ENOSYS`, `EACCES`) gracefully.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem5-time64.c`
- **Purpose/role:** time64 wrapper for semaphore timed-wait/clock-wait test.
- **Key symbols/config + deps:** include-only `tst-sem5.c`.
- **Risks + study notes:** Extends same semantics to time64 build paths.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem5.c`
- **Purpose/role:** Tests `sem_timedwait`/`sem_clockwait` timeout behavior for realtime and monotonic clocks.
- **Key symbols/config + deps:** `CLOCK_USE_TIMEDWAIT` sentinel, support timespec helpers, `TEST_TIMESPEC_NOW_OR_AFTER`.
- **Risks + study notes:** Validates both timeout errno and temporal ordering.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem6.c`
- **Purpose/role:** `sem_wait` interruption test; expects `EINTR` after `SIGALRM`.
- **Key symbols/config + deps:** alarm handler rearms timer then resets default action.
- **Risks + study notes:** Signal-delivery timing-sensitive but targeted to interruption contract.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem7.c`
- **Purpose/role:** Named semaphore handle identity/caching test across repeated `sem_open`.
- **Key symbols/config + deps:** expects same pointer for same named semaphore in process; close all handles.
- **Risks + study notes:** Assumes glibc internal mapping semantics (same-address expectation).

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem8.c`
- **Purpose/role:** Repeated open/close cycle for named semaphore.
- **Key symbols/config + deps:** loop 3 times `sem_open` + `sem_close`, with cleanup `on_exit`.
- **Risks + study notes:** Lightweight lifecycle regression check.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-sem9.c`
- **Purpose/role:** Repeated create/open/close/unlink lifecycle test for named semaphores.
- **Key symbols/config + deps:** per-iteration `sem_open`, `sem_close`, `sem_unlink`.
- **Risks + study notes:** Ensures no stale-name or unlink reuse issues.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-setuid3.c`
- **Purpose/role:** Multi-thread setuid permission behavior test under non-root UID.
- **Key symbols/config + deps:** barriers for thread sync, helper `setuid_failure` expecting `EPERM` on `setuid(0)`.
- **Risks + study notes:** Environment-dependent (`uid 1`, root/non-root start) but guarded with explicit checks.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-signal1.c`
- **Purpose/role:** Validates process termination by unblocked default `SIGINT` despite thread `sigwait` configuration.
- **Key symbols/config + deps:** shared-process barrier via mmap, child thread unblocks SIGINT then `sigwait` on set.
- **Risks + study notes:** Asserts signal is not consumed by `sigwait` in this setup; parent expects child killed by SIGINT.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-signal2.c`
- **Purpose/role:** Positive `sigwait` test: blocked `SIGINT` should be received by waiting thread.
- **Key symbols/config + deps:** child process blocks all signals, thread calls `sigwait`, parent sends SIGINT.
- **Risks + study notes:** Complements `tst-signal1.c` by validating expected successful wait path.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-signal4.c`
- **Purpose/role:** Fuzz-like invalid-`how` test for `pthread_sigmask`.
- **Key symbols/config + deps:** random values excluding valid `SIG_BLOCK/SETMASK/UNBLOCK`; expect `EINVAL`.
- **Risks + study notes:** Pure argument-validation stress with many iterations.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-signal5.c`
- **Purpose/role:** Confirms new threads inherit creator’s signal mask.
- **Key symbols/config + deps:** parent sets mask twice (different signals), child compares via `pthread_sigmask(...,NULL,&ss2)`.
- **Risks + study notes:** Important inheritance contract test.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-signal6.c`
- **Purpose/role:** Checks alternate signal stack use in threads with thread-specific masked RT signals.
- **Key symbols/config + deps:** `SIGRTMIN`-based handlers, per-thread `sigaltstack`, barrier sync.
- **Risks + study notes:** RT-signal availability gated (`#ifdef SIGRTMIN`); architecture/kernel dependent behavior.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-signal8.c`
- **Purpose/role:** Tests `sigisemptyset` with `pthread_sigmask` retrieval behavior.
- **Key symbols/config + deps:** thread checks that current mask is empty regardless initial content of local `sigset_t`.
- **Risks + study notes:** Subtle API usage (`set==0` querying old mask); verifies no garbage leakage.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-spin1.c`
- **Purpose/role:** Basic private spinlock init/lock/unlock/destroy smoke test.
- **Key symbols/config + deps:** `pthread_spinlock_t s`.
- **Risks + study notes:** Minimal functional contract coverage.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-spin2.c`
- **Purpose/role:** Process-shared spinlock behavior across fork, including `trylock` busy/success transitions.
- **Key symbols/config + deps:** mmap-backed spinlock and sync byte `p`.
- **Risks + study notes:** Cross-process spinlock semantics are platform-sensitive; includes simple ping-pong protocol.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-spin3.c`
- **Purpose/role:** Negative hang test: second lock on held spinlock should never return.
- **Key symbols/config + deps:** `delayed_exit`, `xpthread_spin_lock`.
- **Risks + study notes:** Timeout-based liveness test similar to mutex/rwlock deadlock tests.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-spin4.c`
- **Purpose/role:** Thread contention correctness test for spinlock-protected shared counter.
- **Key symbols/config + deps:** global `count`, two worker threads + main each increment under lock.
- **Risks + study notes:** Uses `sleep(1)` in critical sections to force contention; expects final `count==3`.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-spin5.c`
- **Purpose/role:** Threaded regression for `pthread_spin_trylock` return codes.
- **Key symbols/config + deps:** main acquires lock; thread1 expects `EBUSY`, after unlock thread2 expects success.
- **Risks + study notes:** Explicitly validates both failure and success paths under threading.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-stack1.c`
- **Purpose/role:** Validates user-provided thread stack via attrs and runtime `pthread_getattr_np`.
- **Key symbols/config + deps:** `posix_memalign` stack allocation, `pthread_attr_setstack/getstack`, child re-check.
- **Risks + study notes:** Ensures stack address/size propagate correctly into created thread metadata.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-stack2-mod.c`
- **Purpose/role:** Module-side helper for BZ 32897: call `pthread_getattr_np` in constructor and function.
- **Key symbols/config + deps:** exported `init_result`, `mod_func`, constructor `init`.
- **Risks + study notes:** Designed for dynamic loading by `tst-stack2.c`; verifies behavior in DSO context.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-stack2.c`
- **Purpose/role:** Main test for `pthread_getattr_np` working in executable and loaded module with non-exec stacks.
- **Key symbols/config + deps:** `xdlopen/xdlsym/xdlclose`, checks module constructor flag and callable function.
- **Risks + study notes:** Integration across loader + thread attribute query path.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-stdio1.c`
- **Purpose/role:** Deadlock test for stdio file locking (`flockfile`) across threads.
- **Key symbols/config + deps:** main locks `stdout`, child tries `flockfile(stdout)`, delayed exit protects hang.
- **Risks + study notes:** Negative liveness scenario; validates lock ownership blocking semantics.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-stdio2.c`
- **Purpose/role:** Confirms recursive `flockfile`/`funlockfile` behavior within same thread.
- **Key symbols/config + deps:** worker calls `flockfile` twice, `funlockfile` twice, emits progress prints.
- **Risks + study notes:** Verifies recursive stdio lock count handling.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-thrd-detach.c`
- **Purpose/role:** C11 thread detach behavior test; join on detached thread should fail.
- **Key symbols/config + deps:** thread detaches itself then `pause()`, main sleeps then calls `thrd_join`.
- **Risks + study notes:** Code comments acknowledge join-after-detach is UB; test expects non-success in practice.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-thrd-sleep-time64.c`
- **Purpose/role:** time64 wrapper for C11 `thrd_sleep` test.
- **Key symbols/config + deps:** include-only `tst-thrd-sleep.c`.
- **Risks + study notes:** Coverage extension for time64 builds.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-thrd-sleep.c`
- **Purpose/role:** C11 `thrd_sleep` basic functional test via spawned thread.
- **Key symbols/config + deps:** child sleeps 3 seconds and exits success; main joins.
- **Risks + study notes:** Simple API sanity test, little concurrency complexity.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-timer.c`
- **Purpose/role:** Broad POSIX timer integration test: `SIGEV_SIGNAL` + `SIGEV_THREAD`, periodic timers, deletion.
- **Key symbols/config + deps:** `timer_create/settime/delete`, handler `signal_func`, callbacks `notify_func1/2`, `intr_sleep`.
- **Risks + study notes:** Legacy standalone `main` test; timing/output-order nondeterministic but checks operational paths.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-tls4moda.c`
- **Purpose/role:** DSO TLS module A used by TLS/dlopen stress tests.
- **Key symbols/config + deps:** `__thread unsigned char foo[32]` (`initial-exec`, aligned), exported `test1/test2`.
- **Risks + study notes:** `abort()` on TLS corruption; validates per-thread isolation and persistence across calls.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-tls4modb.c`
- **Purpose/role:** DSO TLS module B with pointer-initialized TLS array and mutation checks.
- **Key symbols/config + deps:** `__thread void *foo[...]` with initializers `{&i,&bar}`, exported `test1/test2`.
- **Risks + study notes:** Tests TLS initialization with nontrivial pointer values and per-thread mutation integrity.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-tsd1.c`
- **Purpose/role:** Basic pthread TSD key/value lifecycle test (`create/get/set/delete/reuse`).
- **Key symbols/config + deps:** keys `key1/key2`, value pointers `&val1/&val2`.
- **Risks + study notes:** Notes key reuse is not guaranteed; extra checks only if same key ID reused.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-tsd2.c`
- **Purpose/role:** Verifies TSD destructor runs at thread exit with expected value.
- **Key symbols/config + deps:** key destructor `destr`, worker sets specific value then exits.
- **Risks + study notes:** Uses global `result` status encoding; clear destructor-path contract test.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-tsd5.c`
- **Purpose/role:** Ensures TSD destructor executes on `pthread_exit`, unlocking mutex to release blocked thread.
- **Key symbols/config + deps:** key `k` with cleanup `cl` unlocking `m`; worker blocks on same mutex.
- **Risks + study notes:** Control-flow relies on main thread exiting via `pthread_exit` rather than process exit.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-tsd6.c`
- **Purpose/role:** TSD behavior across fork while another thread exists; child creates new thread and checks key state.
- **Key symbols/config + deps:** `NKEYS=100`, shared key array, barrier sync around `fork`.
- **Risks + study notes:** Sensitive area (fork+threads+TSD); validates child thread sees clean specific values.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-tss-basic.c`
- **Purpose/role:** C11 thread-specific storage (`tss_*`) basic semantics.
- **Key symbols/config + deps:** global `tss_t key`, `TSS_VALUE`, child creates/sets/gets key.
- **Risks + study notes:** Highlights per-thread isolation and invalid-key set failure expectations.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-umask1.c`
- **Purpose/role:** Verifies `umask` is process-global and affects file creation across threads.
- **Key symbols/config + deps:** function table `{creat,mkdir,mkfifo}`, barrier-coordinated parent/thread phases.
- **Risks + study notes:** Good demonstration that `umask` is not thread-local; filesystem/environment permissions may influence failures.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-unload.c`
- **Purpose/role:** Confirms `dlopen`/`dlclose` interaction with `libpthread` does not break.
- **Key symbols/config + deps:** `LIBPTHREAD_SO` from `<gnu/lib-names.h>`.
- **Risks + study notes:** Historically relevant for non-unloading behavior; simple load/unload smoke check.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-unwind-thread.c`
- **Purpose/role:** pthread-enabled wrapper for unwind test.
- **Key symbols/config + deps:** `#define USE_PTHREADS 1` then include `../elf/tst-unwind-main.c`.
- **Risks + study notes:** Inherits logic from ELF test; role is threading configuration toggle.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-vfork1x.c`
- **Purpose/role:** Wrapper including POSIX `tst-vfork1.c`.
- **Key symbols/config + deps:** include-only.
- **Risks + study notes:** Variant entry point for pthread/sysdeps test matrix.

### FILE: `sources/base-system/glibc/sysdeps/pthread/tst-vfork2x.c`
- **Purpose/role:** Wrapper including POSIX `tst-vfork2.c`.
- **Key symbols/config + deps:** include-only.
- **Risks + study notes:** Same as above; reuse for configuration coverage.

