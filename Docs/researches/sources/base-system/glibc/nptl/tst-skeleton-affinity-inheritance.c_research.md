# Research: sources/base-system/glibc/nptl/tst-skeleton-affinity-inheritance.c

Source group: `group-002480-7a6b808a42f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/nptl/tst-cleanupx4aux.c`
- Purpose: Thin wrapper that reuses `tst-cleanup4aux.c`.
- Important symbols/configuration: Only `#include "tst-cleanup4aux.c"`.
- Dependencies: Behavior entirely depends on the included source.
- Integration role: Build-system variant hook (different target name/flags possible).
- Risks/study notes: Real logic is not visible here; study `tst-cleanup4aux.c`.

### `sources/base-system/glibc/nptl/tst-clock2.c`
- Purpose: Validates per-thread CPU clock behavior (`pthread_getcpuclockid`, `clock_gettime`, `clock_settime`) across many threads.
- Important symbols/configuration: `_POSIX_THREAD_CPUTIME`, barriers `b2/bN`, worker `tf`, `N=10`, fallback to `CLOCK_THREAD_CPUTIME_ID`.
- Dependencies: pthread barriers/attrs, nanosleep timing gaps, thread CPU clock APIs, `test-skeleton.c`.
- Integration role: Coverage for thread clock identity, monotonic CPU-time deltas between threads, and clock reset semantics.
- Risks/study notes: Timing-sensitive assumptions (`>=100ms` deltas) can be flaky on unusual schedulers; `clock_settime` for thread clocks is implementation-specific and security/permission-sensitive on some platforms.

### `sources/base-system/glibc/nptl/tst-compat-forwarder-mod.c`
- Purpose: Shared object helper for compat-forwarder test.
- Important symbols/configuration: Global function pointer `int (*system_function)(const char*) = system;` and `call_system`.
- Dependencies: `system(3)` from libc.
- Integration role: Exercises symbol forwarding via statically initialized function pointers in DSO context.
- Risks/study notes: Subtle ABI/symbol-versioning behavior; test intentionally minimal.

### `sources/base-system/glibc/nptl/tst-compat-forwarder.c`
- Purpose: Ensures compat forwarders in libpthread do not break `system` calls from DSO not directly linked to libpthread.
- Important symbols/configuration: Calls external `call_system()` from helper module.
- Dependencies: `support/test-driver.c`, companion module `tst-compat-forwarder-mod.c`.
- Integration role: Regression coverage for mixed-linkage threading compatibility.
- Risks/study notes: Depends on runtime linker/symbol interposition behavior; failures can indicate ABI forwarding regressions.

### `sources/base-system/glibc/nptl/tst-cond22.c`
- Purpose: Tests condition-variable behavior around cancellation races and internal condvar state continuity.
- Important symbols/configuration: Global cond/mutex/barrier, cleanup handler `cl`, looping `pthread_cond_wait` to catch deferred cancellation timing.
- Dependencies: pthread cancel/condvar/mutex/barrier APIs, direct access to `pthread_cond_t.__data` internals for diagnostics.
- Integration role: Regression test for cancellation-safe `pthread_cond_wait` bookkeeping.
- Risks/study notes: Uses non-portable internal fields (`__data`); strong coupling to glibc internal layout.

### `sources/base-system/glibc/nptl/tst-cond26.c`
- Purpose: Verifies `pthread_cond_clockwait` rejects unsupported/invalid clocks with `EINVAL`.
- Important symbols/configuration: Checks CPU-time clocks, coarse/raw/boottime clocks, and fake clock `123456`.
- Dependencies: `support/check.h`, `support/timespec.h`, `support/xthread.h`.
- Integration role: API contract coverage for clock validation.
- Risks/study notes: Supported clock set can evolve; test documents current glibc policy.

### `sources/base-system/glibc/nptl/tst-context1.c`
- Purpose: Exercises `getcontext`/`setcontext`/`makecontext`/`swapcontext` in multithreaded use, with guard-overflow checks.
- Important symbols/configuration: `N=4`, per-thread alternate stacks, `GUARD_PATTERN`, `ctx[n][2]`, `global` setcontext trick.
- Dependencies: ucontext APIs, pthreads, `support/xmalloc`.
- Integration role: Legacy ucontext correctness and stack-boundary regression coverage.
- Risks/study notes: `ucontext` is legacy and less maintained; architecture-dependent behavior and ENOSYS fallback handled.

### `sources/base-system/glibc/nptl/tst-default-attr.c`
- Purpose: Comprehensive validation of `pthread_getattr_default_np` / `pthread_setattr_default_np`.
- Important symbols/configuration: Function-pointer verifier (`verify_result`), tests for stacksize, guardsize, scheduling, affinity, detached state.
- Dependencies: pthread attr NP APIs, condition variable sync for detached threads, CPU affinity macros.
- Integration role: Ensures default attributes are stored, inherited, and applied to created threads.
- Risks/study notes: Scheduling/affinity paths may return `EPERM`; test intentionally treats these as skippable.

### `sources/base-system/glibc/nptl/tst-dl-debug-tid.c`
- Purpose: Generates dynamic-linker TLS debug events with detached and joinable threads.
- Important symbols/configuration: Barrier to serialize detached-thread startup; `xdlopen/xdlsym/xdlclose` of TLS DSO.
- Dependencies: `LD_DEBUG=tls` runtime behavior, companion shell validator.
- Integration role: Produces deterministic-enough event stream for `tst-dl-debug-tid.sh`.
- Risks/study notes: Logging text format is fragile; script performs pattern matching on debug output.

### `sources/base-system/glibc/nptl/tst-dl-debug-tid.sh`
- Purpose: Runs test binary with `LD_DEBUG=tls` and validates log patterns for thread/TLS lifecycle.
- Important symbols/configuration: Checks thread-start lines, worker-thread TID vs PID mismatch, TCB alloc/dealloc, modid assignment, block alloc.
- Dependencies: shell tools (`grep`, `awk`, `ls`), debug output files.
- Integration role: Asserts dynamic linker diagnostics include thread-aware TLS events.
- Risks/study notes: Regex and field parsing are format-sensitive; intentionally allows optional missing deallocate-block due to DTV surplus.

### `sources/base-system/glibc/nptl/tst-dlsym1.c`
- Purpose: Stress-tests `dlsym(NULL, "does_not_exist")` from multiple threads.
- Important symbols/configuration: 3 threads, 10k iterations each, rotates writes across 1024 slots.
- Dependencies: `dlsym`, pthread create/join.
- Integration role: Concurrency safety/regression coverage for failed symbol lookup paths.
- Risks/study notes: No semantic assertion beyond non-crash/non-failure; mainly race/stability test.

### `sources/base-system/glibc/nptl/tst-eintr1.c`
- Purpose: Exercises thread creation/join under frequent EINTR conditions/signals.
- Important symbols/configuration: Includes `eintr.c`; spawns many threads looping create+join; `delayed_exit(3)` ends run.
- Dependencies: custom EINTR harness (`setup_eintr`, `delayed_exit`), `xpthread_*`.
- Integration role: Torture test for EINTR handling robustness in pthread operations.
- Risks/study notes: Intentional infinite loops rely on delayed forced exit; unsuitable outside harness.

### `sources/base-system/glibc/nptl/tst-exec4.c`
- Purpose: Verifies signal disposition and mask from exec-calling thread persist across `execv`.
- Important symbols/configuration: Worker sets `SIGUSR1` ignore and blocks `SIGUSR2`, then execs same binary with `--direct`.
- Dependencies: pthreads, `xsignal`, `sigaction`, `pthread_sigmask`, test skeleton argv handling.
- Integration role: Validates exec semantics in multithreaded context.
- Risks/study notes: Uses two-phase self-exec pattern; join path should be unreachable on success.

### `sources/base-system/glibc/nptl/tst-exec5.c`
- Purpose: Checks `posix_spawn` is not a pthread cancellation entry point.
- Important symbols/configuration: Barrier sync, pending cancellation on spawning thread, captures `echo $$` via pipe to validate child PID.
- Dependencies: `posix_spawn*`, file actions, signal handling (`SIGPIPE` ignore), waitpid.
- Integration role: Regression for cancellation behavior around spawn.
- Risks/study notes: Parsing pipe output assumes one PID line; timing/synchronization correctness depends on barrier.

### `sources/base-system/glibc/nptl/tst-execstack-threads-mod.c`
- Purpose: Wrapper variant for execstack module test in threaded context.
- Important symbols/configuration: Includes `../elf/tst-execstack-mod.c`.
- Dependencies: Underlying ELF test source.
- Integration role: Reuses ELF execstack helper in NPTL test namespace.
- Risks/study notes: No local logic.

### `sources/base-system/glibc/nptl/tst-execstack-threads.c`
- Purpose: Threaded variant selector for execstack behavior test.
- Important symbols/configuration: `#define USE_PTHREADS 1` then includes `../elf/tst-execstack.c`.
- Dependencies: Underlying ELF execstack test code.
- Integration role: Enables pthread-specific path in shared test body.
- Risks/study notes: Behavior driven entirely by included file macros.

### `sources/base-system/glibc/nptl/tst-guard1.c`
- Purpose: Extensive guard-page behavior validation for pthread stacks, including cache reuse scenarios.
- Important symbols/configuration: `ARCH_MIN_GUARD_SIZE`, `_STACK_GROWS_{UP,DOWN}`, `check_mem_access`, 8 subtests run both in subprocess-isolated and in-process modes.
- Dependencies: pthread attr APIs, mmap/munmap, subprocess capture harness, stackinfo macros.
- Integration role: Core regression suite for guard mapping correctness and thread-stack cache interactions (including BZ 33356 context).
- Risks/study notes: Architecture-specific stack math; memory-access probes rely on signal-catching helper behavior.

### `sources/base-system/glibc/nptl/tst-initializers1-c11.c`
- Purpose: C11 language-mode build variant for initializer test.
- Important symbols/configuration: Includes `tst-initializers1.c`.
- Dependencies: Base initializer test.
- Integration role: Ensures macros/initializers compile and behave in C11.
- Risks/study notes: No standalone logic.

### `sources/base-system/glibc/nptl/tst-initializers1-c89.c`
- Purpose: C89 build variant wrapper.
- Important symbols/configuration: Includes `tst-initializers1.c`.
- Dependencies: Base file.
- Integration role: Cross-standard compatibility coverage.
- Risks/study notes: None local.

### `sources/base-system/glibc/nptl/tst-initializers1-c99.c`
- Purpose: C99 build variant wrapper.
- Important symbols/configuration: Includes `tst-initializers1.c`.
- Dependencies: Base file.
- Integration role: Cross-standard compatibility coverage.
- Risks/study notes: None local.

### `sources/base-system/glibc/nptl/tst-initializers1-gnu11.c`
- Purpose: GNU11 build variant wrapper.
- Important symbols/configuration: Includes `tst-initializers1.c`.
- Dependencies: Base file.
- Integration role: GNU dialect compatibility.
- Risks/study notes: None local.

### `sources/base-system/glibc/nptl/tst-initializers1-gnu89.c`
- Purpose: GNU89 build variant wrapper.
- Important symbols/configuration: Includes `tst-initializers1.c`.
- Dependencies: Base file.
- Integration role: GNU dialect compatibility.
- Risks/study notes: None local.

### `sources/base-system/glibc/nptl/tst-initializers1-gnu99.c`
- Purpose: GNU99 build variant wrapper.
- Important symbols/configuration: Includes `tst-initializers1.c`.
- Dependencies: Base file.
- Integration role: GNU dialect compatibility.
- Risks/study notes: None local.

### `sources/base-system/glibc/nptl/tst-initializers1.c`
- Purpose: Validates static initializers for mutex/rwlock/cond objects outside `_LIBC` build context.
- Important symbols/configuration: Checks internal fields (`__kind`, `__flags`), asserts `PTHREAD_RWLOCK_INITIALIZER` all-zero invariant.
- Dependencies: glibc pthread internal struct layout.
- Integration role: ABI/layout guard for macro initializers and libc internal assumptions (`libc-lock.h` note).
- Risks/study notes: Highly implementation-specific (non-portable direct field inspection).

### `sources/base-system/glibc/nptl/tst-minstack-cancel.c`
- Purpose: Ensures cancellation works with `PTHREAD_STACK_MIN` stack size.
- Important symbols/configuration: Worker loops on `pause()`, main cancels and expects `PTHREAD_CANCELED`.
- Dependencies: `xpthread_*`, support test driver.
- Integration role: Minimal-stack cancellation path coverage.
- Risks/study notes: Complements exit/throw tests to avoid warm-up masking.

### `sources/base-system/glibc/nptl/tst-minstack-exit.c`
- Purpose: Ensures `pthread_exit` works on minimum stack.
- Important symbols/configuration: `_Static_assert` for `_SC_THREAD_STACK_MIN` constant mapping; thread exits with known pointer.
- Dependencies: `xpthread_*`.
- Integration role: Minimal-stack unwind/exit correctness.
- Risks/study notes: Very focused; no stress dimension.

### `sources/base-system/glibc/nptl/tst-minstack-throw.cc`
- Purpose: Verifies C++ exception throw/catch and unwinding with `PTHREAD_STACK_MIN`.
- Important symbols/configuration: weak optimization barriers, destructor-bearing class, checks exception text.
- Dependencies: libstdc++ exceptions, pthread wrappers.
- Integration role: Covers unwinder/TLS/stack interaction in constrained stack.
- Risks/study notes: Compiler optimization barriers intentionally defend against false passes.

### `sources/base-system/glibc/nptl/tst-mutex5a.c`
- Purpose: Adaptive mutex flavor wrapper for `tst-mutex5.c`.
- Important symbols/configuration: `#define TYPE PTHREAD_MUTEX_ADAPTIVE_NP`.
- Dependencies: Included base test.
- Integration role: Expands matrix coverage by mutex type.
- Risks/study notes: Local file contains no logic.

### `sources/base-system/glibc/nptl/tst-mutex7a.c`
- Purpose: Adaptive mutex wrapper for `tst-mutex7.c`.
- Important symbols/configuration: `TYPE` macro set to adaptive mutex.
- Dependencies: Included base test.
- Integration role: Type-specific coverage.
- Risks/study notes: No local behavior.

### `sources/base-system/glibc/nptl/tst-mutex8-static.c`
- Purpose: Static-link variant wrapper for mutex8 test.
- Important symbols/configuration: Includes `tst-mutex8.c`.
- Dependencies: Base test body.
- Integration role: Ensures behavior is consistent under static linkage.
- Risks/study notes: No local logic.

### `sources/base-system/glibc/nptl/tst-mutex8.c`
- Purpose: Tests non-POSIX-required but expected glibc mutex-destroy semantics (`EBUSY`) across lock states and condvar wait/cancel usage.
- Important symbols/configuration: `check_type`, cleanup handler `cl`, global condvar/barrier, optional `ENABLE_PI` handling.
- Dependencies: mutex attr types (normal/recursive/errorcheck), condvar wait/cancel behavior.
- Integration role: Regression suite for mutex lifecycle correctness and condvar waiter bookkeeping.
- Risks/study notes: Behavior may differ across libc implementations; explicitly glibc-oriented.

### `sources/base-system/glibc/nptl/tst-mutexpi1.c`
- Purpose: PI (`PTHREAD_PRIO_INHERIT`) variant of base mutex1 test.
- Important symbols/configuration: `prepare` initializes attr protocol PI; macros `ATTR`, `PREPARE`.
- Dependencies: `tst-mutex1.c`.
- Integration role: Adds PI protocol coverage to generic mutex test scenario.
- Risks/study notes: Can fail/skip depending on kernel PI support.

### `sources/base-system/glibc/nptl/tst-mutexpi10.c`
- Purpose: Validates `pthread_mutex_clocklock` behavior for PI mutexes with different clocks.
- Important symbols/configuration: Iterates mutex types, robust modes, clocks; expects `EINVAL` for unsupported coarse clock.
- Dependencies: `xpthread_*`, `timespec_add`, `xclock_now`.
- Integration role: API validation for clocklock + PI combinations.
- Risks/study notes: Comment says “different than CLOCK_REALTIME” but code accepts monotonic too; test reflects actual supported behavior.

### `sources/base-system/glibc/nptl/tst-mutexpi11.c`
- Purpose: Enables PI mode for adaptive mutex5a scenario.
- Important symbols/configuration: `#define ENABLE_PI 1`, includes `tst-mutex5a.c`.
- Dependencies: Underlying tests.
- Integration role: Combined dimension (adaptive + PI).
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-mutexpi12.c`
- Purpose: Enables PI mode for adaptive mutex7a scenario.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: `tst-mutex7a.c`.
- Integration role: Combined dimension coverage.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-mutexpi2.c`
- Purpose: PI variant wrapper for `tst-mutex2.c`.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: Base file.
- Integration role: PI matrix expansion.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-mutexpi3.c`
- Purpose: PI variant wrapper for `tst-mutex3.c`.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: Base file.
- Integration role: PI matrix expansion.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-mutexpi4.c`
- Purpose: PI variant wrapper for `tst-mutex4.c`.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: Base file.
- Integration role: PI matrix expansion.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-mutexpi5.c`
- Purpose: PI variant wrapper for `tst-mutex5.c`.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: Base file.
- Integration role: PI matrix expansion.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-mutexpi6.c`
- Purpose: PI-enabled attr setup wrapper for `tst-mutex6.c`.
- Important symbols/configuration: Global `attr` pointer set to initialized PI attr in `prepare`.
- Dependencies: `tst-mutex6.c`.
- Integration role: Injects PI attribute plumbing into generic test.
- Risks/study notes: Global mutable state expected by included file.

### `sources/base-system/glibc/nptl/tst-mutexpi7.c`
- Purpose: PI variant wrapper for `tst-mutex7.c`.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: Base file.
- Integration role: PI matrix expansion.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-mutexpi8-static.c`
- Purpose: Static-link wrapper for PI mutex8 test.
- Important symbols/configuration: Includes `tst-mutexpi8.c`.
- Dependencies: PI mutex8 test.
- Integration role: Static linkage coverage.
- Risks/study notes: No local logic.

### `sources/base-system/glibc/nptl/tst-mutexpi8.c`
- Purpose: PI-enabled variant of mutex8 behavior test.
- Important symbols/configuration: `ENABLE_PI 1`, includes `tst-mutex8.c`.
- Dependencies: mutex8 core.
- Integration role: Ensures same lifecycle semantics for PI mutexes.
- Risks/study notes: Depends on PI kernel support.

### `sources/base-system/glibc/nptl/tst-mutexpi9.c`
- Purpose: PI variant wrapper for `tst-mutex9.c`.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: Base file.
- Integration role: PI matrix expansion.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-mutexpp1.c`
- Purpose: Priority-protect (`PTHREAD_PRIO_PROTECT`) variant of mutex1 test.
- Important symbols/configuration: `init_tpp_test`, attr protocol PP, prio ceiling 6, wrapper `do_test_wrapper`.
- Dependencies: `tst-tpp.h`, `tst-mutex1.c`.
- Integration role: PP protocol correctness in generic mutex1 scenarios.
- Risks/study notes: Scheduler privilege/config constraints may impact behavior.

### `sources/base-system/glibc/nptl/tst-mutexpp10.c`
- Purpose: Deep functional test of priority-ceiling mutex semantics and thread priority propagation.
- Important symbols/configuration: checks ceiling ranges vs `fifo_min/fifo_max`, `CHECK_TPP_PRIORITY`, multiple mutexes with ceilings 6/8/5, `pthread_mutex_setprioceiling`.
- Dependencies: real-time scheduling (`SCHED_FIFO`), `tst-tpp.h`.
- Integration role: Primary PP behavior regression suite.
- Risks/study notes: Requires environment allowing RT scheduling; includes ENOTSUP path.

### `sources/base-system/glibc/nptl/tst-mutexpp5.c`
- Purpose: PP-enabled wrapper for `tst-mutex5.c`.
- Important symbols/configuration: `ENABLE_PP 1`.
- Dependencies: Base test.
- Integration role: PP matrix coverage.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-mutexpp6.c`
- Purpose: PP-enabled attr setup wrapper for `tst-mutex6.c`.
- Important symbols/configuration: init TPP + protocol PP + ceiling 6 + test wrapper.
- Dependencies: `tst-tpp.h`, `tst-mutex6.c`.
- Integration role: PP attribute injection for generic test.
- Risks/study notes: Global/shared setup assumptions.

### `sources/base-system/glibc/nptl/tst-mutexpp9.c`
- Purpose: PP-enabled wrapper for `tst-mutex9.c`.
- Important symbols/configuration: `ENABLE_PP`.
- Dependencies: Base file.
- Integration role: PP matrix coverage.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-oddstacklimit.c`
- Purpose: Verifies NPTL behavior when `RLIMIT_STACK` is non-page-aligned (odd value).
- Important symbols/configuration: `ODD_STACK_LIMIT` default `1023*1024`, command-line `--command` executed via `system`.
- Dependencies: `getrlimit/setrlimit`, test-skeleton option plumbing.
- Integration role: Edge-case process stack limit compatibility check.
- Risks/study notes: Delegates actual workload to external command; behavior depends on invoked program.

### `sources/base-system/glibc/nptl/tst-once5.cc`
- Purpose: Tests C++ exception propagation through `pthread_once` init routine and retry semantics.
- Important symbols/configuration: `pthread_once_t once`, custom `OnceException`, `niter` loop with first two throws.
- Dependencies: pthread once + C++ EH.
- Integration role: Confirms once-control remains uninitialized on exception, allowing later success.
- Risks/study notes: Subtle result handling; currently sets `result` in catch path and aborts on first failure.

### `sources/base-system/glibc/nptl/tst-pthread-affinity-inheritance.c`
- Purpose: Pthread-specific frontend for generic affinity inheritance skeleton.
- Important symbols/configuration: `get_my_affinity`/`set_my_affinity` wrappers around `pthread_*affinity_np`.
- Dependencies: Includes `tst-skeleton-affinity-inheritance.c`.
- Integration role: Reuses shared inheritance logic for pthread APIs.
- Risks/study notes: Core behavior in included skeleton.

### `sources/base-system/glibc/nptl/tst-pthread-attr-affinity-fail.c`
- Purpose: Ensures invalid affinity in thread attributes causes `pthread_create` failure before thread start.
- Important symbols/configuration: `thr_func` aborts if executed; constructs CPU set with out-of-range CPU; expects `EINVAL`.
- Dependencies: CPU_ALLOC macros, `sched_setaffinity`, pthread attr affinity NP.
- Integration role: Negative-path validation and safety (no unintended thread body execution).
- Risks/study notes: Relies on `_SC_NPROCESSORS_CONF` and kernel affinity validation behavior.

### `sources/base-system/glibc/nptl/tst-pthread-attr-affinity.c`
- Purpose: Regression test that `pthread_attr_getaffinity_np` handles smaller output cpuset without crash.
- Important symbols/configuration: Repeats 10 times; set large 512-CPU mask, then query into 1-CPU-sized set.
- Dependencies: pthread attr affinity NP + dynamic CPU set alloc.
- Integration role: API robustness test for cpuset size mismatch.
- Risks/study notes: Does not assert semantic content of truncated mask, only stability/success path.

### `sources/base-system/glibc/nptl/tst-pthread-attr-sigmask.c`
- Purpose: Exhaustive tests for `pthread_attr_setsigmask_np` / `pthread_attr_getsigmask_np` and interaction with defaults/C11 threads.
- Important symbols/configuration: `signals[_NSIG]` expected masks, helpers for checking current/thread masks, inheritance vs explicit mask scenarios.
- Dependencies: pthread NP attr APIs, `pthread_setattr_default_np`, C11 `thrd_create`.
- Integration role: Defines mask inheritance rules across POSIX and C11 thread creation.
- Risks/study notes: Large stateful sequence; correctness depends on careful mask resets.

### `sources/base-system/glibc/nptl/tst-pthread-defaultattr-free.c`
- Purpose: Reproduces/fixes bug 25999 (UAF/double-free) around default attr affinity reallocation.
- Important symbols/configuration: Set default affinity mask, read back, then apply larger mask to trigger realloc, then read old attr and destroy.
- Dependencies: pthread default attr NP + affinity NP APIs.
- Integration role: Targeted regression guard for lifecycle of copied default attributes.
- Risks/study notes: Strongly bug-driven; relies on exact historical failure mode.

### `sources/base-system/glibc/nptl/tst-pthread-gdb-attach-static.c`
- Purpose: Static-link wrapper for GDB attach smoke test.
- Important symbols/configuration: Includes `tst-pthread-gdb-attach.c`.
- Dependencies: Base test.
- Integration role: Static binary coverage for debugger/thread_db integration.
- Risks/study notes: No local logic.

### `sources/base-system/glibc/nptl/tst-pthread-gdb-attach.c`
- Purpose: End-to-end smoke test that GDB can attach, load `libthread_db`, inspect and modify TLS in multiple threads.
- Important symbols/configuration: TLS var `altered_by_debugger`, generated GDB script, ELF compatibility checks for GDB vs `libthread_db`, ptrace-scope checks.
- Dependencies: external `gdb`, ptrace policy, subprocess harness, temp files.
- Integration role: Validates toolchain-debugger interoperability for threaded processes.
- Risks/study notes: Environment-sensitive (missing gdb, YAMA restrictions, arch mismatch) and marked unsupported accordingly.

### `sources/base-system/glibc/nptl/tst-pthread-getattr.c`
- Purpose: Confirms `pthread_getattr_np` stack top is actually writable and reflects RLIMIT adjustments safely.
- Important symbols/configuration: caps with `MAX_STACK_SIZE`, lowers RLIMIT_STACK, `allocate_and_test` probes top-page accessibility.
- Dependencies: `/proc/self/maps` availability (via `support_need_proc`), rlimit, alloca behavior.
- Integration role: Regression for stack-size reporting correctness.
- Risks/study notes: Stack-growth assumptions include FIXME for grows-up architectures.

### `sources/base-system/glibc/nptl/tst-pthread-getcpuclockid-invalid.c`
- Purpose: Checks `pthread_getcpuclockid` returns `ESRCH` once target thread is gone.
- Important symbols/configuration: loops calling API until nonzero, yields in between.
- Dependencies: pthread create, scheduler yield.
- Integration role: Negative lifecycle coverage complementing `tst-clock2`.
- Risks/study notes: Racy by design but looped to stabilize transition detection.

### `sources/base-system/glibc/nptl/tst-pthread-key1-static.c`
- Purpose: Static pthread smoke test for TLS key creation/setspecific.
- Important symbols/configuration: global `pthread_key_t k`, create + set NULL.
- Dependencies: pthread key APIs.
- Integration role: Ensures static builds still wire pthread key machinery.
- Risks/study notes: Minimal functional coverage only.

### `sources/base-system/glibc/nptl/tst-pthread-timedlock-lockloop.c`
- Purpose: Stress test to detect spurious errors (`EINTR`/`EAGAIN`) from timed/clock mutex lock calls.
- Important symbols/configuration: 50 worker threads, repeated sets, signal injection (`SIGUSR1`) while waiting.
- Dependencies: `pthread_mutex_timedlock`, `pthread_mutex_clocklock`, signals, support time helpers.
- Integration role: Robustness coverage under high contention + signal interference.
- Risks/study notes: Heavy runtime; probabilistic stress design.

### `sources/base-system/glibc/nptl/tst-pthread_exit-nothreads-static.c`
- Purpose: Static-link wrapper for no-other-threads `pthread_exit` test.
- Important symbols/configuration: Includes `tst-pthread_exit-nothreads.c`.
- Dependencies: Base test.
- Integration role: Static linkage coverage.
- Risks/study notes: No local logic.

### `sources/base-system/glibc/nptl/tst-pthread_exit-nothreads.c`
- Purpose: Confirms `pthread_exit` in single-threaded process exits thread/process path cleanly.
- Important symbols/configuration: `do_test` calls `pthread_exit(NULL)` and should not return.
- Dependencies: pthread runtime.
- Integration role: Basic sanity for edge path without additional threads.
- Risks/study notes: Extremely small, but guards regressions in startup/teardown glue.

### `sources/base-system/glibc/nptl/tst-pthread_gettid_np.c`
- Purpose: Validates new `pthread_gettid_np` API for main thread, live thread, and post-exit behavior.
- Important symbols/configuration: barrier-coordinated worker, compares vs `getpid/gettid`, probes liveness with `tgkill(...,0)`.
- Dependencies: Linux TID semantics, pthread barriers.
- Integration role: API contract and stale-thread handling coverage.
- Risks/study notes: Post-exit race handled with polling; expects eventual ESRCH or `-1` from API.

### `sources/base-system/glibc/nptl/tst-robust-fork.c`
- Purpose: Large combinatorial test of `fork` interactions with robust/pshared/PI/errorcheck mutex settings.
- Important symbols/configuration: bitmask enum (`mutex_pshared`, `mutex_robust`, etc.), `one_test` over all combinations plus lock scenarios.
- Dependencies: shared memory (`mmap`), fork/wait, robust mutex semantics (`EOWNERDEAD`).
- Integration role: High-coverage behavioral matrix for fork + mutex state inheritance/consistency.
- Risks/study notes: Includes note about potentially-undefined check (Austin issue 1112); long runtime due to combinatorics.

### `sources/base-system/glibc/nptl/tst-robustpi1.c`
- Purpose: PI-enabled wrapper for robust mutex test 1.
- Important symbols/configuration: `ENABLE_PI 1` + include.
- Dependencies: `tst-robust1.c`.
- Integration role: PI+robust matrix.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-robustpi2.c`
- Purpose: PI-enabled wrapper for robust test 2.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: `tst-robust2.c`.
- Integration role: PI+robust matrix.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-robustpi3.c`
- Purpose: PI-enabled wrapper for robust test 3.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: `tst-robust3.c`.
- Integration role: PI+robust matrix.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-robustpi4.c`
- Purpose: PI-enabled wrapper for robust test 4.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: `tst-robust4.c`.
- Integration role: PI+robust matrix.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-robustpi5.c`
- Purpose: PI-enabled wrapper for robust test 5.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: `tst-robust5.c`.
- Integration role: PI+robust matrix.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-robustpi6.c`
- Purpose: PI-enabled wrapper for robust test 6.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: `tst-robust6.c`.
- Integration role: PI+robust matrix.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-robustpi7.c`
- Purpose: PI-enabled wrapper for robust test 7.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: `tst-robust7.c`.
- Integration role: PI+robust matrix.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-robustpi8.c`
- Purpose: PI-enabled wrapper for robust test 8.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: `tst-robust8.c`.
- Integration role: PI+robust matrix.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-robustpi9.c`
- Purpose: PI-enabled wrapper for robust test 9.
- Important symbols/configuration: `ENABLE_PI`.
- Dependencies: `tst-robust9.c`.
- Integration role: PI+robust matrix.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-rwlock-pwn.c`
- Purpose: Reproducer for bug 23861 in `PTHREAD_RWLOCK_PREFER_WRITER_NONRECURSIVE_NP`.
- Important symbols/configuration: `LOOPS=10`, `NTHREADS=3`, random mix of rd/wr lock operations until `do_exit`.
- Dependencies: pthread rwlock + atomic stop flag.
- Integration role: Detects potential stall/deadlock in reader wakeup path.
- Risks/study notes: Probabilistic stress; timeout budget extended.

### `sources/base-system/glibc/nptl/tst-rwlock10.c`
- Purpose: Reader-preference variant wrapper for timed rwlock stress (`tst-rwlock8.c`).
- Important symbols/configuration: `#define KIND PTHREAD_RWLOCK_PREFER_READER_NP`.
- Dependencies: Base test.
- Integration role: Policy variant coverage.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-rwlock11.c`
- Purpose: Reader-preference variant wrapper for timed/clock rwlock retry test (`tst-rwlock9.c`).
- Important symbols/configuration: `KIND` macro.
- Dependencies: Base test.
- Integration role: Policy variant coverage.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-rwlock15.c`
- Purpose: Tests writer-timeout path still wakes blocked readers under writer-preferred nonrecursive lock.
- Important symbols/configuration: static rwlock initializer `PTHREAD_RWLOCK_WRITER_NONRECURSIVE_INITIALIZER_NP`; writer does timedwrlock expecting `ETIMEDOUT`.
- Dependencies: timed rwlock APIs, two helper threads.
- Integration role: Regression for missed wakeups after timed-out writer.
- Risks/study notes: Interleaving not perfectly deterministic; may allow false positives as comment notes.

### `sources/base-system/glibc/nptl/tst-rwlock17.c`
- Purpose: Writer-preference variant wrapper for `tst-rwlock8.c`.
- Important symbols/configuration: `KIND PTHREAD_RWLOCK_PREFER_WRITER_NP`.
- Dependencies: Base test.
- Integration role: Policy variant coverage.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-rwlock18.c`
- Purpose: Writer-preference variant wrapper for `tst-rwlock9.c`.
- Important symbols/configuration: `KIND PTHREAD_RWLOCK_PREFER_WRITER_NP`.
- Dependencies: Base test.
- Integration role: Policy variant coverage.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-rwlock19.c`
- Purpose: Exercises reader-count overflow handling in rwlock (`EAGAIN` path) while preserving lock state.
- Important symbols/configuration: directly seeds `lock.__data.__readers` near `PTHREAD_RWLOCK_READER_OVERFLOW`; many readers loop.
- Dependencies: private `<pthreadP.h>` internals, atomics.
- Integration role: Internal boundary-condition regression.
- Risks/study notes: Highly non-portable/internal-field dependent.

### `sources/base-system/glibc/nptl/tst-rwlock2.c`
- Purpose: Basic rwlock API behavioral checks for trylock semantics and lifecycle.
- Important symbols/configuration: configurable `TYPE` kind; validates `EBUSY` in conflicting states.
- Dependencies: pthread rwlock/rwlockattr APIs.
- Integration role: Foundational functional coverage used by wrappers (`tst-rwlock21/22`).
- Risks/study notes: Mostly deterministic sanity checks.

### `sources/base-system/glibc/nptl/tst-rwlock20.c`
- Purpose: Reproducer for read-phase/write-phase handover bug under contention.
- Important symbols/configuration: `THREADS=3`, one mixed reader/writer thread and two mostly-writer threads, 10-second run then stop flag.
- Dependencies: rwlock kind set to reader-prefer.
- Integration role: Concurrency regression for phase-transition correctness.
- Risks/study notes: Failure reproducibility hardware/load dependent (documented in comments).

### `sources/base-system/glibc/nptl/tst-rwlock21.c`
- Purpose: Wrapper setting rwlock kind to writer-nonrecursive for `tst-rwlock2.c`.
- Important symbols/configuration: `TYPE PTHREAD_RWLOCK_PREFER_WRITER_NONRECURSIVE_NP`.
- Dependencies: Base rwlock2 test.
- Integration role: Kind-specific behavior coverage.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-rwlock22.c`
- Purpose: Wrapper setting rwlock kind to writer-prefer for `tst-rwlock2.c`.
- Important symbols/configuration: `TYPE PTHREAD_RWLOCK_PREFER_WRITER_NP`.
- Dependencies: Base rwlock2 test.
- Integration role: Kind-specific behavior coverage.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-rwlock3.c`
- Purpose: Non-standard behavior test: recursive/self-deadlock detection on rwlock writer ownership.
- Important symbols/configuration: expects `EDEADLK` on `rdlock`/`wrlock` when same thread already holds writer lock.
- Dependencies: pthread rwlock API.
- Integration role: Checks glibc-provided stronger diagnostics beyond POSIX minimum.
- Risks/study notes: Explicitly beyond standard compliance.

### `sources/base-system/glibc/nptl/tst-rwlock6.c`
- Purpose: Validates timeout/error behavior for timed and clock rwlock lock calls in self-deadlock and contended scenarios.
- Important symbols/configuration: pseudo clock selector `CLOCK_USE_TIMEDLOCK`, tests all lock kinds and clocks (realtime/monotonic).
- Dependencies: `pthread_rwlock_{timed,clock}{rd,wr}lock`, timespec helpers.
- Integration role: API conformance for timeout, `EDEADLK`, and invalid timespec (`EINVAL`).
- Risks/study notes: Timing assertions assume wallclock progression; can be sensitive in overloaded CI.

### `sources/base-system/glibc/nptl/tst-rwlock7.c`
- Purpose: Similar to rwlock6 but focused on timed writer acquisition failure while reader lock held.
- Important symbols/configuration: worker expects `ETIMEDOUT` then `EINVAL`; main acquires read lock first.
- Dependencies: same timed/clock rwlock APIs.
- Integration role: Additional timeout-path validation matrix by kind/clock.
- Risks/study notes: Uses prints without newline in worker messages; mostly cosmetic.

### `sources/base-system/glibc/nptl/tst-rwlock8.c`
- Purpose: Stress test with many reader/writer threads repeatedly taking blocking locks.
- Important symbols/configuration: configurable `KIND`, `NWRITERS=15`, `NREADERS=15`, fixed nanosleep delays.
- Dependencies: pthread rwlock + attr kind APIs.
- Integration role: Contention/fairness/regression workload; base for kind-specific wrappers.
- Risks/study notes: Verbose output; timing-heavy.

### `sources/base-system/glibc/nptl/tst-rwlock9.c`
- Purpose: Timed/clock lock stress test where readers/writers retry on `ETIMEDOUT`.
- Important symbols/configuration: `CLOCK_USE_TIMEDLOCK` switch, per-thread args for clock and label, loops with small timeout windows.
- Dependencies: timed and clock rwlock APIs, support time helpers.
- Integration role: Ensures transient timeout handling remains correct under contention.
- Risks/study notes: High iteration and timing dependence can produce runtime variability.

### `sources/base-system/glibc/nptl/tst-sched1.c`
- Purpose: Basic test that thread creation with explicit scheduling attributes (`SCHED_OTHER`) succeeds and runs.
- Important symbols/configuration: sets policy/param/inherit sched on attr; `global` set by worker.
- Dependencies: pthread attr scheduling APIs, `sched_getparam`.
- Integration role: Sanity coverage for explicit scheduling attribute plumbing.
- Risks/study notes: Minimal assertions (thread ran); does not deeply validate applied scheduling state.

### `sources/base-system/glibc/nptl/tst-sem11-static.c`
- Purpose: Static-link wrapper for semaphore cancellation waiter-count test.
- Important symbols/configuration: Includes `tst-sem11.c`.
- Dependencies: Base test.
- Integration role: Static linkage coverage.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-sem11.c`
- Purpose: Verifies semaphore waiter accounting is initialized/reset correctly when waiting thread is cancelled.
- Important symbols/configuration: inspects internal `struct new_sem` union (`nwaiters` or packed field).
- Dependencies: internal semaphore layout (`internaltypes.h`), pthread cancel/join.
- Integration role: Regression for semaphore waiter bookkeeping under cancellation.
- Risks/study notes: Internal representation dependent; uses retries due scheduling race.

### `sources/base-system/glibc/nptl/tst-sem12-static.c`
- Purpose: Static-link wrapper for timedwait variant of sem11.
- Important symbols/configuration: Includes `tst-sem12.c`.
- Dependencies: Base files.
- Integration role: Static coverage.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-sem12.c`
- Purpose: Reuses sem11 logic but with `sem_timedwait`.
- Important symbols/configuration: Macros define per-thread timeout setup (`TF_PREPARE`) and `SEM_WAIT`.
- Dependencies: includes `tst-sem11.c`.
- Integration role: Ensures same waiter-count invariants for timed wait path.
- Risks/study notes: Macro-based reuse; behavior tied to base file structure.

### `sources/base-system/glibc/nptl/tst-sem13.c`
- Purpose: Validates invalid timespec handling for `sem_timedwait` and `sem_clockwait`, and verifies waiter count is unchanged.
- Important symbols/configuration: function-pointer-driven wait wrappers; tests `tv_nsec > 1e9` (EINVAL) and negative `tv_sec` (ETIMEDOUT expected here).
- Dependencies: internal `new_sem` inspection, support check macros.
- Integration role: Negative-parameter robustness checks across sem wait APIs.
- Risks/study notes: Negative `tv_sec` expectation is semantic nuance worth cross-check when studying portability.

### `sources/base-system/glibc/nptl/tst-sem17.c`
- Purpose: Confirms `sem_clockwait` rejects unsupported/invalid clocks with `EINVAL`.
- Important symbols/configuration: valid semaphore initialized to 1; tests CPU-time/coarse/raw/boottime/fake clock.
- Dependencies: semaphore API + support checks.
- Integration role: Clock-validation contract coverage for semaphore waits.
- Risks/study notes: Supported clock policy may evolve; test encodes current expected set.

### `sources/base-system/glibc/nptl/tst-setgetname.c`
- Purpose: End-to-end tests for `pthread_setname_np`/`pthread_getname_np` against `/proc/self/task/TID/comm`.
- Important symbols/configuration: `TASK_COMM_LEN=16`, test names for edge lengths, six subtests including ERANGE behavior and buffer non-modification.
- Dependencies: Linux `/proc`, `gettid`, file IO.
- Integration role: Validates API correctness and Linux task-name size constraints.
- Risks/study notes: String comparisons use `strlen(BIG_NAME)` widely; still works for fixed-size names but is easy to misread.

### `sources/base-system/glibc/nptl/tst-setgroups.c`
- Purpose: Tests `setgroups` behavior in multithreaded process, especially root/privilege interaction (Bug 26248).
- Important symbols/configuration: create one extra thread, round-trip current groups, then `setgroups(0, list)`.
- Dependencies: group APIs, thread wrappers.
- Integration role: Regression for thread-aware credential update behavior.
- Risks/study notes: Returns `EXIT_UNSUPPORTED` on `EPERM`; environment must grant capability for full path.

### `sources/base-system/glibc/nptl/tst-setuid1-static.c`
- Purpose: Static-link wrapper for large set*id multithreaded consistency suite.
- Important symbols/configuration: Includes `tst-setuid1.c`.
- Dependencies: Base test.
- Integration role: Static coverage.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-setuid1.c`
- Purpose: Large matrix test that setuid/seteuid/setreuid/setresuid and gid counterparts propagate correctly across threads.
- Important symbols/configuration: 24 test cases (`setuid_tests[]`), barriers `b3/b4`, two-phase fork strategy, checks pre/post credentials via `getresuid/getresgid`.
- Dependencies: root-like privileges, user/group `nobody`, pthread synchronization.
- Integration role: Core NPTL credential synchronization regression suite.
- Risks/study notes: Environment-sensitive; many paths skipped if prerequisite IDs/capabilities unsuitable.

### `sources/base-system/glibc/nptl/tst-setuid2.c`
- Purpose: Verifies process abort on partial thread-setuid failure during credential synchronization.
- Important symbols/configuration: helper thread runs raw syscall to desynchronize IDs, then `setresuid` expected to trigger `SIGABRT`.
- Dependencies: low-level syscall numbers (`__NR_setresuid{,32}`), condition-variable RPC pattern.
- Integration role: Safety/fail-stop behavior test for impossible partial updates.
- Risks/study notes: Highly Linux/syscall specific; if abort does not occur, test checks resulting IDs.

### `sources/base-system/glibc/nptl/tst-signal3.c`
- Purpose: Stress-distribution test for realtime signals across threads with differing unblocked sets.
- Important symbols/configuration: `N=10`, `ROUNDS=10000`, per-thread unmask up to index, handler maps current pthread_t to slot and counts deliveries.
- Dependencies: `SIGRTMIN`, sem throttling, signal handlers.
- Integration role: Validates thread-directed signal delivery constraints with mask inheritance/unmasking.
- Risks/study notes: Signal-heavy test; unsupported path when `SIGRTMIN` unavailable.

### `sources/base-system/glibc/nptl/tst-signal7.c`
- Purpose: Ensures internal NPTL signals (`SIGCANCEL`, `SIGSETXID`) cannot be manipulated via `sigaction`.
- Important symbols/configuration: expects `sigaction(...)= -1` and `errno=EINVAL` for both.
- Dependencies: `<pthreadP.h>` internal signal constants.
- Integration role: Guards internal signal reservation invariants.
- Risks/study notes: Internal/glibc-specific behavior, non-portable.

### `sources/base-system/glibc/nptl/tst-skeleton-affinity-inheritance.c`
- Purpose: Shared test framework verifying CPU affinity inheritance across process/thread hierarchies and two inheritance levels.
- Important symbols/configuration: `test_param`, `set_cpu_mask`, `verify_my_affinity`, `do_one_test` with fork+thread at each level.
- Dependencies: external wrappers must provide `get_my_affinity`/`set_my_affinity`.
- Integration role: Reusable core for pthread and sched affinity inheritance tests.
- Risks/study notes: Depends on startup affinity mask and available CPUs; dynamic CPU environments may alter test assumptions.

### `sources/base-system/glibc/nptl/tst-stack2.c`
- Purpose: Simple test that thread creation/join succeeds with `PTHREAD_STACK_MIN`.
- Important symbols/configuration: sets stacksize attr to min, checks worker increments `seen`.
- Dependencies: pthread stack attribute APIs.
- Integration role: baseline minimum-stack usability check.
- Risks/study notes: Lightweight sanity only.

### `sources/base-system/glibc/nptl/tst-stack3.c`
- Purpose: Tests repeated create/join using user-provided stack to detect leaks/regressions.
- Important symbols/configuration: `mtrace()`, one `posix_memalign`ed stack reused 16 times via `pthread_attr_setstack`.
- Dependencies: malloc tracing (`mcheck`), pthread custom stack support.
- Integration role: glibc extension behavior beyond POSIX strict wording.
- Risks/study notes: Leak diagnosis external to pass/fail in this source; relies on harness/environment.

### `sources/base-system/glibc/nptl/tst-stack4.c`
- Purpose: Reproducer for DTV/TLS overflow issues when thread stacks are reused while DSOs with TLS are repeatedly dlopened/dlclosed.
- Important symbols/configuration: many DSOs (`20`) and threads (`20x2`), global lock serializing dlopen/dlclose, repeated rounds (100).
- Dependencies: dynamic loader, TLS DSOs, companion module naming convention `tst-stack4mod-%i-%i.so`.
- Integration role: Stress test for thread-stack cache + TLS DTV resize correctness (PR 13862 context).
- Risks/study notes: Heavy concurrency and loader churn; failures can be intermittent without enough pressure.

### `sources/base-system/glibc/nptl/tst-stack4mod.c`
- Purpose: TLS-bearing module used by `tst-stack4.c` stress test.
- Important symbols/configuration: `__thread int var[256]` and `function()` writes entire array.
- Dependencies: TLS runtime in shared object.
- Integration role: Forces DTV allocations/resizing when dlopened.
- Risks/study notes: Tiny helper but critical for reproducing TLS pressure.

### `sources/base-system/glibc/nptl/tst-stackguard1-static.c`
- Purpose: Static-link wrapper for stack guard canary randomization/inheritance test.
- Important symbols/configuration: Includes `tst-stackguard1.c`.
- Dependencies: Base test.
- Integration role: Static coverage.
- Risks/study notes: Wrapper only.

### `sources/base-system/glibc/nptl/tst-stackguard1.c`
- Purpose: Validates `STACK_CHK_GUARD` stability per process/thread and randomness/default-pattern behavior across fork+exec children.
- Important symbols/configuration: constructor captures guard, child mode writes guard via pipe, parent runs 16 children and analyzes distinct/default counts.
- Dependencies: stackguard/tls macros, fork/exec/system, sort/comparison logic.
- Integration role: Security regression check for canary initialization and inheritance semantics.
- Risks/study notes: Statistical threshold (`N/2`) is heuristic; command argument required for child execution path.

### `sources/base-system/glibc/nptl/tst-thread-affinity-pthread.c`
- Purpose: Thread-affinity skeleton frontend using direct self `pthread_{get,set}affinity_np`.
- Important symbols/configuration: wrappers normalize pthread error returns to `errno`.
- Dependencies: includes `tst-skeleton-thread-affinity.c` (not shown).
- Integration role: API-specific implementation of common thread-affinity tests.
- Risks/study notes: Core logic resides in included skeleton.

### `sources/base-system/glibc/nptl/tst-thread-affinity-pthread2.c`
- Purpose: Variant of pthread affinity test where get/set is invoked from a separate helper thread on target thread.
- Important symbols/configuration: `affinity_access_task`, `run_affinity_access_thread`.
- Dependencies: pthread affinity NP APIs, included skeleton.
- Integration role: Covers cross-thread affinity access path, not just self access.
- Risks/study notes: Uses abort on helper-thread infrastructure failure.

### `sources/base-system/glibc/nptl/tst-thread-affinity-sched.c`
- Purpose: Thread-affinity skeleton frontend using Linux `sched_{get,set}affinity`.
- Important symbols/configuration: wrappers bind `pid=0` current thread semantics.
- Dependencies: sched affinity syscalls + included skeleton.
- Integration role: Validates kernel-level affinity APIs under same scenarios as pthread variants.
- Risks/study notes: Behavior may differ subtly from pthread wrappers in error mapping.

### `sources/base-system/glibc/nptl/tst-thread-exit-clobber.cc`
- Purpose: Checks `pthread_exit` preserves callee-saved register-backed values during destructor unwinding (direct and nested call paths).
- Important symbols/configuration: templated `checker` objects with magic constants (`unsigned int` and `double`), weak optimization barriers, nested `call_pthread_exit*`.
- Dependencies: C++ object lifetime, unwinder, pthread exit.
- Integration role: Regression guard for ABI/register clobber issues (mentions GCC PR 83641).
- Risks/study notes: Compiler/optimization sensitive by design; magic constants defend against accidental register coincidence.

### `sources/base-system/glibc/nptl/tst-thread-setspecific.c`
- Purpose: Compile-time/runtime check that passing pointer to uninitialized memory into `pthread_setspecific` does not trigger bogus uninitialized warnings.
- Important symbols/configuration: diagnostic pragmas turn uninitialized warnings into errors; uses malloc’d byte without initialization.
- Dependencies: `libc-diag.h`, pthread specific APIs.
- Integration role: Guards against compiler-analysis false positives in libc headers/API usage (BZ 27714).
- Risks/study notes: This is partly a compiler-diagnostics regression test, not just runtime behavior.

