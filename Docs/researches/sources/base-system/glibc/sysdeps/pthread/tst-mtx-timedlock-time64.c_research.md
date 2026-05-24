# Research: sources/base-system/glibc/sysdeps/pthread/tst-mtx-timedlock-time64.c

Source group: `group-002980-4d6fa7e9ccaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel4.c`
- **Purpose:** Large cancellation-point conformance stress test across many blocking syscalls/libc APIs.
- **Key symbols/config:** `tf_*` worker functions, `tests[]` with `ADD_TEST(...)`, `ntest_tf`, heavy barrier orchestration via `b2`; includes `tst-cancel4-common.{h,c}` for harness and cleanup helpers.
- **Dependencies:** pthread cancellation, signals, sockets, SysV IPC, file I/O, poll/select, waits, mmap/msync, termios.
- **Integration role:** Core matrix test for deferred cancellation behavior and cleanup execution in libc pthread implementation.
- **Risks/study notes:** Uses non-portable/legacy APIs (`mktemp`, `sigpause/sigmask`, Linux-specific behavior assumptions). Some subtests intentionally `abort` in first round due to no portable blocking setup.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel5.c`
- **Purpose:** Variant build of cancel test by including `tst-cancel4.c`.
- **Key symbols/config:** Pure include wrapper.
- **Integration role:** Alternate test instance via build-system flags/macros.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel6.c`
- **Purpose:** Verify cancellation of thread blocked in stdio read (`xfgets` on pipe-backed `FILE*`).
- **Key symbols/config:** `tf` calls `xfgets`; main creates pipe, cancels thread, expects `PTHREAD_CANCELED`.
- **Dependencies:** pthread, stdio, `support/xstdio.h`.
- **Risks/study notes:** Relies on blocking behavior of unread pipe and cancellation point semantics in stdio.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel8.c`
- **Purpose:** Validate that popped cleanup handlers (`pthread_cleanup_pop(0)`) are not executed on later cancellation.
- **Key symbols/config:** global flag `global`; barrier `bar`; deferred cancellation + explicit `pthread_testcancel`.
- **Integration role:** Checks cleanup stack semantics under deferred cancel.
- **Risks/study notes:** Strong ordering assumption via barriers.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancel9.c`
- **Purpose:** Exercise cancellation while thread repeatedly does `fprintf` (via underlying `write` cancellation point).
- **Key symbols/config:** cleanup handler prints marker; barrier sync before cancel.
- **Dependencies:** stdio, `/dev/null`, pthread cancellation.
- **Risks/study notes:** Log noise expected (`cancel now`, cleanup prints); infinite loop exits only by cancellation.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx1.c`
- **Purpose:** Wrapper variant including `tst-cancel1.c`.
- **Integration role:** Alternate build/run permutation.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx10.c`
- **Purpose:** Wrapper including `tst-cancel10.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx11.c`
- **Purpose:** Wrapper including `tst-cancel11.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx12.c`
- **Purpose:** Wrapper including `tst-cancel12.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx13.c`
- **Purpose:** Wrapper including `tst-cancel13.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx14.c`
- **Purpose:** Wrapper including `tst-cancel14.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx15.c`
- **Purpose:** Wrapper including `tst-cancel15.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx16.c`
- **Purpose:** Wrapper including `tst-cancel16.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx18.c`
- **Purpose:** Wrapper including `tst-cancel18.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx2.c`
- **Purpose:** Wrapper including `tst-cancel2.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx20.c`
- **Purpose:** Wrapper including `tst-cancel20.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx21.c`
- **Purpose:** Wrapper including `tst-cancel21.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx3.c`
- **Purpose:** Wrapper including `tst-cancel3.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx4.c`
- **Purpose:** Wrapper including `tst-cancel4.c`.
- **Integration role:** Variant target of the large cancel suite.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx5.c`
- **Purpose:** Wrapper including `tst-cancel5.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx6.c`
- **Purpose:** Wrapper including `tst-cancel6.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx8.c`
- **Purpose:** Wrapper including `tst-cancel8.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cancelx9.c`
- **Purpose:** Wrapper including `tst-cancel9.c`.
- **Integration role:** Variant target.

### `sources/base-system/glibc/sysdeps/pthread/tst-cleanup0.c`
- **Purpose:** Validate cleanup handler LIFO execution with self-cancel + async cancellation type.
- **Key symbols/config:** handlers `ch`, `atexit(endfct)`, expected process status `9`.
- **Integration role:** Asserts cleanup push/pop order affects global arithmetic predictably.
- **Risks/study notes:** Uses `_exit` in atexit hook; intentionally beyond strict POSIX expectations.

### `sources/base-system/glibc/sysdeps/pthread/tst-cleanup0.expect`
- **Purpose:** Golden output for cleanup order.
- **Key content:** `ch (3)`, `ch (2)`, `ch (1)`.
- **Integration role:** Output oracle for `tst-cleanup0`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cleanup1.c`
- **Purpose:** Same cleanup-order validation in a child thread canceled asynchronously.
- **Key symbols/config:** `tf` pushes 3 handlers, sets async cancel, checks join result + `global==9`.
- **Dependencies:** pthread create/join/cancel semantics.

### `sources/base-system/glibc/sysdeps/pthread/tst-cleanup2.c`
- **Purpose:** Regression for cleanup/robustness around SIGSEGV handling and `setjmp`/`longjmp`.
- **Key symbols/config:** `sig_handler` uses `siglongjmp`.
- **Integration role:** Ensures process can recover from intentional bad `sprintf(NULL, ...)` in test harness context.
- **Risks/study notes:** Intentionally UB-triggering path; mainly robustness regression coverage.

### `sources/base-system/glibc/sysdeps/pthread/tst-cleanup3.c`
- **Purpose:** Ensure cleanup handlers run on `pthread_exit` unwinding.
- **Key symbols/config:** thread pushes handlers then calls `pthread_exit((void*)1)`, validates `global==9`.
- **Integration role:** Non-cancel unwind path coverage.

### `sources/base-system/glibc/sysdeps/pthread/tst-cleanupx0.c`
- **Purpose:** Wrapper including `tst-cleanup0.c`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cleanupx0.expect`
- **Purpose:** Output oracle duplicate for `tst-cleanupx0`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cleanupx1.c`
- **Purpose:** Wrapper including `tst-cleanup1.c`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cleanupx2.c`
- **Purpose:** Wrapper including `tst-cleanup2.c`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cleanupx3.c`
- **Purpose:** Wrapper including `tst-cleanup3.c`.

### `sources/base-system/glibc/sysdeps/pthread/tst-clock1.c`
- **Purpose:** Link/runtime sanity test for `pthread_getcpuclockid`.
- **Key symbols/config:** compile-time `_POSIX_THREAD_CPUTIME` gates + `_SC_THREAD_CPUTIME` runtime check.
- **Integration role:** Ensures advertised feature is callable.

### `sources/base-system/glibc/sysdeps/pthread/tst-cnd-basic.c`
- **Purpose:** C11 `cnd_wait/cnd_signal` basic correctness.
- **Key symbols/config:** shared `cnd_t cond`, `mtx_t mutex`; child signals after lock acquisition.
- **Dependencies:** `<threads.h>` C11 API + support `FAIL_EXIT1`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cnd-broadcast.c`
- **Purpose:** C11 `cnd_broadcast` wakes all waiters.
- **Key symbols/config:** `N=5`, `waiting_threads` polling loop before broadcast.
- **Risks/study notes:** Busy-wait with sleeps; timing-sensitive but synchronized by mutex counter.

### `sources/base-system/glibc/sysdeps/pthread/tst-cnd-timedwait-time64.c`
- **Purpose:** Time64 variant wrapper including `tst-cnd-timedwait.c`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cnd-timedwait.c`
- **Purpose:** C11 `cnd_timedwait` success-path (signal before timeout).
- **Key symbols/config:** timeout set to `now+3600s` to avoid false timeout.
- **Integration role:** API behavior check, not timeout check.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond-except.c`
- **Purpose:** Verify cancellation/cleanup correctness for `pthread_cond_wait` with PI mutex.
- **Key symbols/config:** cleanup unlocks mutex; thread loops on `pthread_cond_wait`; main cancels thread.
- **Dependencies:** mutex protocol `PTHREAD_PRIO_INHERIT`.
- **Risks/study notes:** Checks for hangs/exception-table correctness under cancellation unwinding.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond1.c`
- **Purpose:** Simple cond signal/wait handshake.
- **Key symbols/config:** parent waits, child signals under mutex.
- **Risks/study notes:** Comment notes dependence on no spurious wakeups in this scenario.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond10.c`
- **Purpose:** Stress no-lost-signal behavior with repeated rounds and many waiters.
- **Key symbols/config:** `N=10`, `ROUNDS=100`, barriers `b2` and `bN1`, condition signaled `N` times without locking.
- **Integration role:** Detects condvar wakeup accounting bugs.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond11-static.c`
- **Purpose:** Static-link/variant wrapper including `tst-cond11.c`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond11-time64.c`
- **Purpose:** Time64 variant wrapper including `tst-cond11.c`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond11.c`
- **Purpose:** Validate `pthread_condattr_setclock`, `pthread_cond_timedwait`, and `pthread_cond_clockwait` clock interactions.
- **Key symbols/config:** `run_test(attr_clock, wait_clock)`, `CLOCK_USE_ATTR_CLOCK`.
- **Dependencies:** `_POSIX_CLOCK_SELECTION`, optional monotonic support.
- **Risks/study notes:** Explicitly checks timeout measured against chosen clock domain.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond12.c`
- **Purpose:** Process-shared condvar + mutex across `fork` and remapped addresses.
- **Key symbols/config:** shared mmap struct `{m,c,var}`, `PTHREAD_PROCESS_SHARED`, child remaps to different VA.
- **Integration role:** Ensures robust pshared futex-based sync independent of mapping address.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond13.c`
- **Purpose:** Variant of `tst-cond12` using `pthread_cond_signal` instead of broadcast.
- **Key symbols/config:** `#define USE_COND_SIGNAL 1`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond14.c`
- **Purpose:** `pthread_cond_wait` with recursive mutex initialized via NP initializer.
- **Key symbols/config:** locks recursive mutex thrice before wait, then signal/join.
- **Risks/study notes:** Exercises non-portable recursive mutex initializer behavior.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond15.c`
- **Purpose:** `pthread_cond_timedwait` with recursive mutex: one signaled case, one timeout case.
- **Key symbols/config:** thread arg toggles long vs short timeout expectations.
- **Integration role:** Ensures recursion depth/restoration and timeout return codes.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond16.c`
- **Purpose:** Long-running broadcast/unlock ordering stress.
- **Key symbols/config:** worker loop with shared bools `n`, `exiting`; compile-time `UNLOCK_AFTER_BROADCAST`.
- **Risks/study notes:** Deadlock/livelock detector over 20s runtime.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond17.c`
- **Purpose:** Variant of `tst-cond16` enabling `UNLOCK_AFTER_BROADCAST`.
- **Integration role:** Compares notify-before-unlock vs unlock-before-notify ordering.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond18.c`
- **Purpose:** Producer/consumer-ish randomized signal/broadcast stress.
- **Key symbols/config:** thread `id==0` dispatcher, others wait on `nn`, periodic writes to `/dev/null`.
- **Risks/study notes:** Race-heavy stochastic coverage for missed wakeups/hangs.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond19.c`
- **Purpose:** Validate EINVAL for invalid `timespec.tv_nsec` in `pthread_cond_timedwait`.
- **Key symbols/config:** tests `-1` and `2000000000`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond2.c`
- **Purpose:** Broadcast wakeup of multiple waiters.
- **Key symbols/config:** `N=10`, barrier ensures each child reaches wait state before next creation.
- **Integration role:** Basic many-waiter wake correctness.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond20.c`
- **Purpose:** Condvar destroy/reinit race stress with active waiters across many rounds.
- **Key symbols/config:** `N=10`, `ROUNDS=1000`, two condvars (`cond`, `cond2`), barriers, memory clobber after destroy.
- **Integration role:** Detect use-after-destroy / internal lifetime bugs.
- **Risks/study notes:** Intentionally adversarial; depends on strict synchronization.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond21.c`
- **Purpose:** Timed-wait variant of `tst-cond20`.
- **Key symbols/config:** defines `TIMED` and includes base test.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond23.c`
- **Purpose:** Validate `pthread_condattr` state transitions for `pshared` and `clock`.
- **Key symbols/config:** `check(...)`, `run_test(clockid)`.
- **Integration role:** Attribute API consistency checks across repeated sets/gets.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond24.c`
- **Purpose:** Ensure PI-mutex synchronized condvars do not hang under high-iteration signal/wait.
- **Key symbols/config:** `THREADS_NUM=5`, `MAXITER=50000`, tests both timed and untimed waiters.
- **Risks/study notes:** Heavy stress; failures likely timing/scheduler dependent.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond25.c`
- **Purpose:** PI-mutex condvar cancellation stress; verify cleanup leaves mutex locked then unlocked correctly.
- **Key symbols/config:** `cleanup` checks ownership via `pthread_mutex_trylock`; loops with waiter/timed_waiter + signaller.
- **Integration role:** Regression for hangs/corruption on cancellation with PI mutexes.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond27.c`
- **Purpose:** `pthread_cond_clockwait` timeout behavior for monotonic and realtime clocks.
- **Key symbols/config:** errorcheck mutex initializer; expects `ETIMEDOUT` at ~500ms.
- **Integration role:** Newer API timeout semantics check.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond3.c`
- **Purpose:** Assert no spurious wakeups while only adding waiters (stronger-than-POSIX assumption).
- **Key symbols/config:** many threads block forever on same cond.
- **Risks/study notes:** intentionally strict/non-portable expectation; uses `delayed_exit`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond4.c`
- **Purpose:** Process-shared mutex+cond basic cross-process signal/wait.
- **Key symbols/config:** manual in-page placement/alignment of sync objects in mmap’d file.
- **Integration role:** pshared primitives correctness with fork.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond5.c`
- **Purpose:** Local timed wait timeout returns `ETIMEDOUT`.
- **Key symbols/config:** errorcheck mutex, timeout = `now+500ms`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond6.c`
- **Purpose:** Process-shared timedwait variant of cross-process cond test.
- **Key symbols/config:** same mmap setup as cond4, child uses `pthread_cond_timedwait`.
- **Risks/study notes:** timeout path used but expects signal before timeout in loop.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond7.c`
- **Purpose:** Repeated cancellation of threads blocked in `pthread_cond_wait`.
- **Key symbols/config:** per-round dynamically allocated `{cond,lock,thread}`; `N=100`.
- **Integration role:** detect cancellation/wait cleanup leaks or deadlocks.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond8-static.c`
- **Purpose:** Static variant wrapper including `tst-cond8.c`.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond8.c`
- **Purpose:** Ensure cond wait cancellation reacquires mutex before cleanup handler runs.
- **Key symbols/config:** errorcheck mutex; cleanup tries relock expecting `EDEADLK`.
- **Integration role:** Critical pthread cancellation invariant check for both timed and untimed waits.

### `sources/base-system/glibc/sysdeps/pthread/tst-cond9.c`
- **Purpose:** Validate `EPERM` when calling cond waits without owning mutex.
- **Key symbols/config:** tested in main and child thread, both wait and timedwait.
- **Integration role:** Error-path API correctness.

### `sources/base-system/glibc/sysdeps/pthread/tst-create-detached.c`
- **Purpose:** Bug 20116 regression: rapid detached-thread creation to catch parent touching freed thread descriptors.
- **Key symbols/config:** huge create loop (`100000`), detached attr, large stack (16MB), low `RLIMIT_AS`.
- **Integration role:** Stress race between thread exit stack unmapping and creator bookkeeping.

### `sources/base-system/glibc/sysdeps/pthread/tst-create1.c`
- **Purpose:** Regression for deadlock between `pthread_create` and `dlopen/dlclose` ctor/dtor lock acquisition.
- **Key symbols/config:** barriers `bar_ctor`, `bar_ctor_finish`, `bar_dtor`; shared `user_lock`.
- **Dependencies:** dynamic loader helpers (`xdlopen/xdlclose`), module `tst-create1mod.so`.

### `sources/base-system/glibc/sysdeps/pthread/tst-create1mod.c`
- **Purpose:** Plugin module used by `tst-create1`; constructor/destructor call back into main for lock choreography.
- **Key symbols/config:** TLS variable `__thread int tlsvar` forces TLS setup.
- **Integration role:** Amplifies loader+TLS interaction during ctor/dtor.

### `sources/base-system/glibc/sysdeps/pthread/tst-detach1.c`
- **Purpose:** Verify detaching a thread after it likely exited succeeds.
- **Key symbols/config:** create child, sleep, `pthread_detach(th)`.

### `sources/base-system/glibc/sysdeps/pthread/tst-eintr2.c`
- **Purpose:** Ensure `pthread_mutex_lock/timedlock` waiting is not spuriously interrupted by signals (`EINTR` robustness).
- **Key symbols/config:** `setup_eintr(SIGUSR1, NULL)` from `eintr.c`; blocking on locked mutexes.
- **Integration role:** Signal interruption semantics for mutex waits.

### `sources/base-system/glibc/sysdeps/pthread/tst-eintr3.c`
- **Purpose:** Ensure `pthread_join` blocking wait is EINTR-immune.
- **Key symbols/config:** child deadlocks itself on mutex; main joins forever with delayed exit.

### `sources/base-system/glibc/sysdeps/pthread/tst-eintr4.c`
- **Purpose:** Ensure `pthread_barrier_wait` not interrupted by signals.
- **Key symbols/config:** barrier with count 2 but only one waiter + delayed exit.

### `sources/base-system/glibc/sysdeps/pthread/tst-eintr5.c`
- **Purpose:** Ensure cond waits (timed and untimed) are not incorrectly released by signal delivery.
- **Key symbols/config:** waits on unsignaled condition with long timeout; delayed_exit.

### `sources/base-system/glibc/sysdeps/pthread/tst-exec1.c`
- **Purpose:** `posix_spawn` from multithreaded parent: verify child shell PID output matches spawned PID.
- **Key symbols/config:** helper thread attempts invalid join to detect thread-set semantics; pipe captures stdout.
- **Integration role:** exec/spawn + threads interaction baseline.

### `sources/base-system/glibc/sysdeps/pthread/tst-exec2.c`
- **Purpose:** Child process with extra running thread calls `execl`; verify correct PID output and no thread-state breakage.
- **Key symbols/config:** fork child, create thread, exec shell.

### `sources/base-system/glibc/sysdeps/pthread/tst-exec3.c`
- **Purpose:** Exec called directly from created thread; process should transform, and join in pre-exec world should never succeed.
- **Integration role:** Tests exec semantics when non-main thread invokes exec.

### `sources/base-system/glibc/sysdeps/pthread/tst-exit1.c`
- **Purpose:** Non-POSIX extension check: `exit` from worker terminates process even with main thread active.
- **Key symbols/config:** barrier sync then worker `exit(0)`.

### `sources/base-system/glibc/sysdeps/pthread/tst-exit2.c`
- **Purpose:** Verify `pthread_exit` in main thread keeps process alive while other thread runs.
- **Key symbols/config:** sleeper child; delayed_exit to end test.

### `sources/base-system/glibc/sysdeps/pthread/tst-exit3.c`
- **Purpose:** Similar to exit2, but non-main worker spawns another thread before main `pthread_exit`.
- **Integration role:** Thread lifecycle correctness when main exits thread context.

### `sources/base-system/glibc/sysdeps/pthread/tst-fini1.c`
- **Purpose:** Driver ensuring module destructor path executes and controls exit status.
- **Key symbols/config:** calls `m()` from module; returns 42 if destructor fails to exit(0).

### `sources/base-system/glibc/sysdeps/pthread/tst-fini1mod.c`
- **Purpose:** Destructor-cancellation regression: cancel/join thread during DSO unload/termination.
- **Key symbols/config:** thread blocks on pipe read; destructor cancels and joins then `_exit(0)`.
- **Integration role:** pthread teardown reliability during finalization.

### `sources/base-system/glibc/sysdeps/pthread/tst-flock1.c`
- **Purpose:** Verify `flock` semantics across threads in same process (shared/exclusive interactions).
- **Key symbols/config:** main takes `LOCK_EX|LOCK_NB`, child takes `LOCK_SH|LOCK_NB` on same fd.
- **Study notes:** Reflects process-wide lock behavior, not per-thread ownership.

### `sources/base-system/glibc/sysdeps/pthread/tst-flock2.c`
- **Purpose:** Complex process+thread file-lock inheritance/ownership behavior with `fcntl` locks.
- **Key symbols/config:** shared barrier in mmap, parent/child phases, child thread obtains lock, parent probes lock state.
- **Integration role:** Regression for POSIX record lock semantics across fork and threads.

### `sources/base-system/glibc/sysdeps/pthread/tst-fopen-threaded.c`
- **Purpose:** 2025 regression/stress for multithreaded stdio correctness: concurrent `fread`, `fwrite`, and `fopen/fclose`.
- **Key symbols/config:** `NUM_THREADS=100`, `ITERS=10`, barrier-coordinated routines.
- **Integration role:** Detects FILE-locking/data-race issues; validates uniqueness/integrity invariants.
- **Risks/study notes:** Uses shared `FILE*` across many threads intentionally.

### `sources/base-system/glibc/sysdeps/pthread/tst-fork1.c`
- **Purpose:** Threads each fork child and wait; verifies status mapping and concurrency safety.
- **Key symbols/config:** `N=5`, thread args produce child exit codes.
- **Integration role:** fork/wait behavior from multithreaded parent.

### `sources/base-system/glibc/sysdeps/pthread/tst-fork2.c`
- **Purpose:** Validate `getppid` consistency in forked child and its newly created thread.
- **Integration role:** Basic parent-PID visibility after fork+thread create.

### `sources/base-system/glibc/sysdeps/pthread/tst-fork3.c`
- **Purpose:** Thread performs fork; child creates thread and validates `getppid`; original thread exits via `exit(status)`.
- **Integration role:** fork-in-thread path correctness.

### `sources/base-system/glibc/sysdeps/pthread/tst-fork4.c`
- **Purpose:** Ensure child-side pthread universe is updated after fork (`pthread_kill` on child’s `pthread_self` handle).
- **Key symbols/config:** child sends `SIGTERM` to `me` and should die by that signal.
- **Integration role:** stale-thread-ID post-fork bug detector.

### `sources/base-system/glibc/sysdeps/pthread/tst-getpid3.c`
- **Purpose:** Ensure cached PID handling across threads and after fork remains correct.
- **Key symbols/config:** global `pid`; thread compares `getpid`; child updates pid and repeats.

### `sources/base-system/glibc/sysdeps/pthread/tst-join1.c`
- **Purpose:** Validate that one thread can join main thread after main `pthread_exit` with return value.
- **Key symbols/config:** child joins `pthread_self` of creator and checks `42`.
- **Integration role:** main-thread join semantics.

### `sources/base-system/glibc/sysdeps/pthread/tst-join10.c`
- **Purpose:** Variant of join cancellation-entry test using `pthread_clockjoin_np` realtime.
- **Key symbols/config:** `USE_PTHREAD_CLOCKJOIN_NP_REALTIME` + include `tst-join5.c`.

### `sources/base-system/glibc/sysdeps/pthread/tst-join11.c`
- **Purpose:** Same as join10 plus `WAIT_IN_CHILD` path.
- **Integration role:** Alternate cancellation timing path.

### `sources/base-system/glibc/sysdeps/pthread/tst-join12.c`
- **Purpose:** Variant using `pthread_clockjoin_np` monotonic.
- **Integration role:** Clock-domain variant.

### `sources/base-system/glibc/sysdeps/pthread/tst-join13.c`
- **Purpose:** Monotonic + `WAIT_IN_CHILD` variant.

### `sources/base-system/glibc/sysdeps/pthread/tst-join14-time64.c`
- **Purpose:** Time64 wrapper including `tst-join14.c`.

### `sources/base-system/glibc/sysdeps/pthread/tst-join14.c`
- **Purpose:** Ensure `pthread_timedjoin_np`/`pthread_clockjoin_np` accept `NULL` timeout as unbounded wait.
- **Key symbols/config:** short-lived thread returns `42`; tests timedjoin + realtime + monotonic clockjoin.

### `sources/base-system/glibc/sysdeps/pthread/tst-join15.c`
- **Purpose:** Validate supported clock IDs for `pthread_clockjoin_np`.
- **Key symbols/config:** clock list with expected `ETIMEDOUT` for realtime/monotonic, `EINVAL` otherwise.
- **Risks/study notes:** depends on platform clock availability.

### `sources/base-system/glibc/sysdeps/pthread/tst-join16-time64.c`
- **Purpose:** Time64 wrapper including `tst-join16.c`.

### `sources/base-system/glibc/sysdeps/pthread/tst-join16.c`
- **Purpose:** Invalid timeout `tv_nsec` validation for timed joins.
- **Key symbols/config:** checks `-1` and `1e9` nsec for both timedjoin and clockjoin.
- **Integration role:** API argument validation plus thread still joinable afterward.

### `sources/base-system/glibc/sysdeps/pthread/tst-join2.c`
- **Purpose:** `pthread_tryjoin_np` returns `EBUSY` until target exits, then returns status.
- **Key symbols/config:** mutex blocks child completion until unlocked.

### `sources/base-system/glibc/sysdeps/pthread/tst-join3.c`
- **Purpose:** Timeout behavior for timed joins (`pthread_timedjoin_np` and clockjoin).
- **Key symbols/config:** first join must time out, repeated until success after lock release.

### `sources/base-system/glibc/sysdeps/pthread/tst-join4.c`
- **Purpose:** Detach semantics and error handling (`EINVAL` on double-detach or detaching already-detached thread).
- **Key symbols/config:** one normal + one detached-at-create thread.

### `sources/base-system/glibc/sysdeps/pthread/tst-join5.c`
- **Purpose:** Circular join deadlock detection (`EDEADLK`) and cancellation behavior across join variants.
- **Key symbols/config:** compile-time choose join API; optional `WAIT_IN_CHILD`.
- **Integration role:** Shared core for join8-13.

### `sources/base-system/glibc/sysdeps/pthread/tst-join6.c`
- **Purpose:** `WAIT_IN_CHILD` variant of `tst-join5`.

### `sources/base-system/glibc/sysdeps/pthread/tst-join7.c`
- **Purpose:** Regression: avoid deadlock when dlopened module thread touches TLS and loader locks.
- **Dependencies:** `dlopen/dlclose` of `tst-join7mod.so`.
- **Integration role:** loader/TLS/thread interaction safety.

### `sources/base-system/glibc/sysdeps/pthread/tst-join7mod.c`
- **Purpose:** Module side for join7; constructor starts busy thread, destructor signals stop and joins.
- **Key symbols/config:** atomic `running`, `pthread_join` in destructor.
- **Risks/study notes:** prints continuously; intentionally stresses unload synchronization.

### `sources/base-system/glibc/sysdeps/pthread/tst-join8.c`
- **Purpose:** Timedjoin cancellation-entrypoint variant (`USE_PTHREAD_TIMEDJOIN_NP` + `tst-join5`).

### `sources/base-system/glibc/sysdeps/pthread/tst-join9.c`
- **Purpose:** Timedjoin cancellation-entrypoint + `WAIT_IN_CHILD` variant.

### `sources/base-system/glibc/sysdeps/pthread/tst-key1.c`
- **Purpose:** Exhaust/create/delete all TSD keys and verify set/get values.
- **Key symbols/config:** loops up to `PTHREAD_KEYS_MAX` (or POSIX min).
- **Integration role:** key allocation limits and reuse.

### `sources/base-system/glibc/sysdeps/pthread/tst-key2.c`
- **Purpose:** Confirm TSD destructor executes for key actually set in exiting thread.
- **Key symbols/config:** two keys, only second set; checks `cnt1==1`, `cnt0==0`.

### `sources/base-system/glibc/sysdeps/pthread/tst-key3.c`
- **Purpose:** Same destructor test but on thread cancellation path.
- **Key symbols/config:** barrier sync, cancel sleeping thread, expect `PTHREAD_CANCELED`.
- **Study notes:** comments rely on stronger behavior (destructors done by `pthread_join`).

### `sources/base-system/glibc/sysdeps/pthread/tst-key4.c`
- **Purpose:** Ensure TSD values are per-thread isolated and reset for new threads.
- **Key symbols/config:** create max keys, threads `tf1` set all keys, threads `tf2` expect all NULL.
- **Integration role:** cross-thread contamination detector.

### `sources/base-system/glibc/sysdeps/pthread/tst-kill1.c`
- **Purpose:** `pthread_kill` with unblocked terminating signal should terminate process.
- **Key symbols/config:** target waiting thread gets `SIGUSR1`; expected signal exit in harness.

### `sources/base-system/glibc/sysdeps/pthread/tst-kill2.c`
- **Purpose:** Signal blocked in target thread should not abort process; wait should time out normally.
- **Key symbols/config:** child blocks `SIGUSR1`, main sends it, join expects normal return.

### `sources/base-system/glibc/sysdeps/pthread/tst-kill3.c`
- **Purpose:** Ensure blocked thread-directed signal does not run process-wide handler.
- **Key symbols/config:** `SIGUSR1` handler aborts if called; target blocks signal and timed-waits.

### `sources/base-system/glibc/sysdeps/pthread/tst-kill5.c`
- **Purpose:** Invalid signal number to `pthread_kill` should return `EINVAL`.
- **Key symbols/config:** uses `INT_MAX` (not universally invalid).
- **Risks/study notes:** comment acknowledges architecture/system dependency.

### `sources/base-system/glibc/sysdeps/pthread/tst-kill6.c`
- **Purpose:** Verify thread-targeted delivery reaches intended receiver thread repeatedly.
- **Key symbols/config:** global `receiver`, handler checks `pthread_self()==receiver`, semaphore ack loop.
- **Integration role:** routing correctness under many threads.

### `sources/base-system/glibc/sysdeps/pthread/tst-locale1.c`
- **Purpose:** Static-link locale regression including C-locale test while pulling in pthread/RT signal code paths.
- **Key symbols/config:** `useless()` forces pthread linkage and `SIGRTMIN` access.

### `sources/base-system/glibc/sysdeps/pthread/tst-locale2.c`
- **Purpose:** Static-link argp/locale regression with pthread linkage forced.
- **Key symbols/config:** includes `../argp/tst-argp1.c`, dummy pthread create function.

### `sources/base-system/glibc/sysdeps/pthread/tst-memstream.c`
- **Purpose:** Regression for `open_memstream` internal locking with concurrent writes.
- **Key symbols/config:** `thread_count=2`, `byte_count=1,000,000`, validates total length and per-byte counts.
- **Integration role:** detects data loss/corruption from stdio single-thread optimizations.

### `sources/base-system/glibc/sysdeps/pthread/tst-mtx-basic.c`
- **Purpose:** C11 `mtx_t` basic mutual exclusion correctness.
- **Key symbols/config:** parent+child increment shared counter under lock, expect `2`.

### `sources/base-system/glibc/sysdeps/pthread/tst-mtx-recursive.c`
- **Purpose:** C11 recursive mutex behavior check.
- **Key symbols/config:** init with `mtx_plain|mtx_recursive`, lock twice.

### `sources/base-system/glibc/sysdeps/pthread/tst-mtx-timedlock-time64.c`
- **Purpose:** Time64 variant wrapper including `tst-mtx-timedlock.c`.
- **Integration role:** ABI/time_t-width coverage for same timedlock logic.

