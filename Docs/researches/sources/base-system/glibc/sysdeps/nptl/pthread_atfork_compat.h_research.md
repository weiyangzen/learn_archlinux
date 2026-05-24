# Research: sources/base-system/glibc/sysdeps/nptl/pthread_atfork_compat.h

Source group: `group-002839-294ae2860352`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/nptl/Implies`
- **Purpose:** Sysdeps selector marker; `pthread` means this sysdeps branch implies pthread-capable implementation.
- **Important symbols/config:** Single token `pthread`.
- **Dependencies:** glibc sysdeps resolution machinery.
- **Integration role:** Pulls NPTL-related pthread layers into the effective build graph.
- **Risks/study notes:** Very low risk; mis-ordering in sysdeps resolution would be the real failure mode.

## `sources/base-system/glibc/sysdeps/nptl/Makeconfig`
- **Purpose:** NPTL build configuration fragment included late in main glibc `Makeconfig`.
- **Important symbols/config:** `have-thread-library=yes`, `have-anl-library=$(have-GLIBC_2.34)`, empty `shared-thread-library/static-thread-library/librt` (integration into libc), `rpath-dirs += nptl`.
- **Dependencies:** Top-level build vars and symbol-version gating (`have-GLIBC_2.34`).
- **Integration role:** Encodes post-libpthread-merger model (thread/rt/anl in libc) while still producing compatibility DSOs where needed.
- **Risks/study notes:** Incorrect `rpath-dirs` or integration flags can break tests or compatibility stubs (`libpthread.so.0` expectations).

## `sources/base-system/glibc/sysdeps/nptl/Makefile`
- **Purpose:** Subdir-conditional build/test adjustments for NPTL-related pieces.
- **Important symbols/config:** Adds `timer_routines` in `rt`; enables `tst-mqueue8x` with `-fexceptions`; in `posix`, sets `LIBPTHREAD_VERSION` string for `confstr`.
- **Dependencies:** `subdir` dispatch from glibc build system; `version` variable.
- **Integration role:** Wires timer/mqueue behavior and user-visible thread implementation version text.
- **Risks/study notes:** Subdir-guarded flags are easy to miss during refactors; exception flag is test-critical.

## `sources/base-system/glibc/sysdeps/nptl/Subdirs`
- **Purpose:** Declares NPTL subdirectories.
- **Important symbols/config:** `nptl`, `nptl_db`.
- **Dependencies:** glibc recursive build orchestration.
- **Integration role:** Ensures runtime and debugger-support thread components are built.
- **Risks/study notes:** Minimal; omission would silently drop major functionality.

## `sources/base-system/glibc/sysdeps/nptl/_Fork.c`
- **Purpose:** Linux `_Fork` implementation with NPTL/TCB safety handling.
- **Important symbols/config:** `__abort_lock_rdlock/unlock`, `arch_fork`, `THREAD_SELF`, robust list reinit (`set_robust_list`), weak hook `__getrandom_fork_subprocess`.
- **Dependencies:** arch-specific fork shim, pthread descriptor internals, syscall wrappers, getrandom internal hooks.
- **Integration role:** Provides async-signal-safe `_Fork` path compatible with modern threaded state.
- **Risks/study notes:** Fork-in-multithreaded-process edge cases are sensitive; robust list and signal masking correctness are critical.

## `sources/base-system/glibc/sysdeps/nptl/aio_misc.h`
- **Purpose:** NPTL override for AIO wait/notify primitives using futexes instead of pthread condvars.
- **Important symbols/config:** `AIO_MISC_NOTIFY`, `AIO_MISC_WAIT`, `DONT_NEED_AIO_MISC_COND`.
- **Dependencies:** `pthreadP.h`, `futex-internal.h`, `__aio_requests_mutex`.
- **Integration role:** Enables EINTR-aware AIO suspend/listio semantics that condvars cannot provide here.
- **Risks/study notes:** Timeout/error mapping (`ETIMEDOUT -> EAGAIN`) and lock-unlock sequencing must remain exact.

## `sources/base-system/glibc/sysdeps/nptl/c11-thread.h`
- **Purpose:** Version metadata for C11 threads in glibc.
- **Important symbols/config:** `C11_THREADS_INTRODUCED GLIBC_2_28`, `C11_THREADS_IN_LIBC GLIBC_2_34`.
- **Dependencies:** Symbol version framework.
- **Integration role:** Used for ABI/versioned exposure decisions.
- **Risks/study notes:** Wrong version tags break compatibility guarantees.

## `sources/base-system/glibc/sysdeps/nptl/cancellation-pc-check.h`
- **Purpose:** Determines if interrupted PC lies in cancellable syscall bridge region.
- **Important symbols/config:** `cancellation_pc_check`, markers `__syscall_cancel_arch_start/end`, `sigcontext_get_pc`.
- **Dependencies:** `sigcontextinfo.h`, arch assembly labels in `syscall_cancel.S`.
- **Integration role:** Prevents cancellation from triggering after side-effecting syscall point.
- **Risks/study notes:** Off-by-one boundary or label drift causes incorrect cancellation behavior/data loss risk.

## `sources/base-system/glibc/sysdeps/nptl/configure`
- **Purpose:** Generated autoconf fragment defining NPTL macro.
- **Important symbols/config:** Appends `#define __PTHREAD_NPTL 1` to `confdefs.h`.
- **Dependencies:** Autoconf-generated top-level configure flow.
- **Integration role:** Compile-time feature switch for NPTL-specific code paths.
- **Risks/study notes:** Generated file; edit source `configure.ac`, not this artifact.

## `sources/base-system/glibc/sysdeps/nptl/configure.ac`
- **Purpose:** Source autoconf fragment for NPTL define.
- **Important symbols/config:** `AC_DEFINE(__PTHREAD_NPTL)`.
- **Dependencies:** glibc autoconf machinery.
- **Integration role:** Canonical place controlling `__PTHREAD_NPTL`.
- **Risks/study notes:** Keep in sync with generated `configure`.

## `sources/base-system/glibc/sysdeps/nptl/dl-mutex.c`
- **Purpose:** Initializes rtld recursive lock function pointers to libc pthread mutex functions.
- **Important symbols/config:** `___rtld_mutex_lock/unlock`, `__rtld_mutex_init`, `_dl_lookup_direct`, versioned symbol hashes.
- **Dependencies:** dynamic loader internals (`ldsodefs.h`), symbol version constants, libc map presence.
- **Integration role:** Lets loader reuse libc mutex implementation after early startup.
- **Risks/study notes:** Assumes no locks held during init; lookup/version mismatch would assert-fail early.

## `sources/base-system/glibc/sysdeps/nptl/dl-thread_gscope_wait.c`
- **Purpose:** Wait helper for global-scope (GSCOPE) transitions across threads.
- **Important symbols/config:** `__thread_gscope_wait`, scans `GL(dl_stack_used)` and `GL(dl_stack_user)`, futex wait on `gscope_flag`.
- **Dependencies:** list primitives, loader globals, low-level locks/futex helpers.
- **Integration role:** Synchronizes with other threads before operations requiring consistent global scope state.
- **Risks/study notes:** Iteration under `dl_stack_cache_lock` must avoid stale states; wake protocol correctness matters.

## `sources/base-system/glibc/sysdeps/nptl/dl-tls_init_tp.c`
- **Purpose:** Completes TCB/thread-pointer init for initial thread in NPTL.
- **Important symbols/config:** `__tls_pre_init_tp`, `__tls_init_tp`, list init/add, `set_tid_address`, robust list setup, rseq registration via tunable `pthread.rseq`, `__nptl_set_robust_list_avail`.
- **Dependencies:** TLS internals, loader globals, pthread descriptor, rseq internals, tunables.
- **Integration role:** Core bootstrap bridging rtld TLS setup to full pthread runtime behavior.
- **Risks/study notes:** Initialization order is delicate; failures can impact debugger events, robust mutexes, or rseq exposure.

## `sources/base-system/glibc/sysdeps/nptl/dl-tunables.list`
- **Purpose:** Defines pthread tunables.
- **Important symbols/config:** `glibc.pthread.mutex_spin_count`, `stack_cache_size`, `rseq`, `stack_hugetlb` with types/min/max/defaults.
- **Dependencies:** dl-tunables parser and environment/config propagation.
- **Integration role:** Runtime tuning knobs for thread performance/behavior.
- **Risks/study notes:** Invalid ranges/default regressions can degrade contention behavior or memory usage.

## `sources/base-system/glibc/sysdeps/nptl/fork.h`
- **Purpose:** NPTL fork hooks and child-side thread-state repair/reclamation logic.
- **Important symbols/config:** `fork_system_setup`, `fork_system_setup_after_fork`, `reclaim_stacks`, `__fork_generation`, `__nptl_nthreads`, stack lists/globals, getrandom reset hooks.
- **Dependencies:** pthread internals, loader stack caches/lists, mq/timer/getrandom subprocess hooks.
- **Integration role:** Ensures child after `fork()` has coherent single-thread runtime and reclaimed thread resources.
- **Risks/study notes:** In-flight list repair and TSD cleanup are high-complexity; fork-time corruption here is catastrophic.

## `sources/base-system/glibc/sysdeps/nptl/futex-internal.h`
- **Purpose:** Internal futex API wrappers with glibc-specific error policy and semantics docs.
- **Important symbols/config:** `FUTEX_PRIVATE/SHARED`, `futex_wait`, `futex_wake`, PI helpers, timed wait prototypes, `__futex_clocklock64`, fatal-error path.
- **Dependencies:** `lowlevellock-futex.h`, syscall wrappers, atomic ops.
- **Integration role:** Shared substrate for mutex/condvar/AIO/GAI and other sync paths.
- **Risks/study notes:** Memory-order assumptions and tolerated kernel error cases are subtle; must preserve documented spurious wake/error behavior.

## `sources/base-system/glibc/sysdeps/nptl/gai_misc.h`
- **Purpose:** NPTL-specific getaddrinfo async helper synchronization/thread helpers.
- **Important symbols/config:** `GAI_MISC_NOTIFY/WAIT`, helper thread setup (`__gai_create_helper_thread`), signal mask handling.
- **Dependencies:** pthread internals, futex wrappers, `__gai_requests_mutex`.
- **Integration role:** Implements EINTR/time-aware waiting and controlled detached helper thread creation for async GAI.
- **Risks/study notes:** Clock choice differs in wait calls (`CLOCK_MONOTONIC` cancelable vs `CLOCK_REALTIME` non-cancelable path); verify semantics intentionally.

## `sources/base-system/glibc/sysdeps/nptl/internaltypes.h`
- **Purpose:** Internal NPTL data structure definitions backing public pthread/semaphore abstractions.
- **Important symbols/config:** `struct pthread_attr`, attr flags, mutex/cond/rwlock/barrier attrs, key sequencing macros, `new_sem` layout with 64b/32b variants and static asserts.
- **Dependencies:** atomic/endian/semaphore types and ABI constraints.
- **Integration role:** Central internal ABI contract across NPTL implementation files.
- **Risks/study notes:** Layout changes are high-risk ABI breaks; sequence/overflow assumptions are subtle but foundational.

## `sources/base-system/glibc/sysdeps/nptl/jmp-unwind.c`
- **Purpose:** Performs pthread cleanup unwinding on `longjmp`.
- **Important symbols/config:** `_longjmp_unwind` calling `__pthread_cleanup_upto`.
- **Dependencies:** `setjmp` buffer internals and pthread cleanup stack.
- **Integration role:** Ensures cleanup handlers run for frames skipped by longjmp in threaded context.
- **Risks/study notes:** Relies on precise stack frame boundaries/macros.

## `sources/base-system/glibc/sysdeps/nptl/libc-lock.h`
- **Purpose:** Public libc-internal lock abstraction (recursive lock types/macros + cleanup region helpers).
- **Important symbols/config:** `__libc_lock_recursive_t` dual representation, init/lock/unlock/try macros, `__libc_cleanup_region_*`.
- **Dependencies:** `pthread.h`, `libc-lock-arch.h`, `THREAD_SELF`, optional hidden `libc-lockP.h`.
- **Integration role:** Unifies lock usage across libc and non-libc consumers with conditional implementations.
- **Risks/study notes:** Macro behavior differs by build context (`_LIBC`, `IS_IN`); misuse can cause deadlocks or missing init.

## `sources/base-system/glibc/sysdeps/nptl/libc-lockP.h`
- **Purpose:** Private lock internals for libc: futex-based locks, rwlocks, rtld lock bridging, once/cancel helpers, pthread internal prototypes.
- **Important symbols/config:** `__libc_lock_t`, `__libc_lock_*` macros, `__rtld_lock_*`, weak pthread symbol strategy, `__libc_once`.
- **Dependencies:** low-level lock and TLS internals, pthread hidden symbols, rtld context.
- **Integration role:** Core low-level synchronization glue for libc internals.
- **Risks/study notes:** Context-sensitive paths (`IS_IN(rtld)`/PIC/weak aliases) are easy regression points during refactors.

## `sources/base-system/glibc/sysdeps/nptl/libc_start_call_main.h`
- **Purpose:** NPTL-aware `main` invocation wrapper in `__libc_start_main`.
- **Important symbols/config:** setjmp-based cancel/unwind buffer, TLS cleanup (`__nptl_deallocate_tsd`), main-thread joinstate transition + futex wake, `__nptl_nthreads` decrement logic.
- **Dependencies:** pthread internals, futex wrappers, atomic ops, signal blocking helpers.
- **Integration role:** Correct process/thread termination behavior when cancellation/unwinding crosses `main`.
- **Risks/study notes:** Cancellation/exit ordering is delicate; wrong thread-count handling can deadlock or mis-exit.

## `sources/base-system/glibc/sysdeps/nptl/lowlevellock-futex.h`
- **Purpose:** Thin syscall-level futex opcode/macros and low-level wrappers.
- **Important symbols/config:** futex opcode constants, `LLL_PRIVATE/SHARED` encoding, `lll_futex_*` macros, clock support checks.
- **Dependencies:** kernel syscall ABI (`sysdep.h`), kernel feature macros.
- **Integration role:** Lowest abstraction used by `lowlevellock.h` and futex internal wrappers.
- **Risks/study notes:** `LLL_SHARED` inversion semantics are non-obvious but intentional; macro misuse can break process-shared behavior.

## `sources/base-system/glibc/sysdeps/nptl/lowlevellock.h`
- **Purpose:** Generic futex-based low-level lock state machine.
- **Important symbols/config:** lock states `0/1/>1`, `lll_lock/unlock/trylock/cond_lock`, wake/wait externs, `LLL_LOCK_INITIALIZER`.
- **Dependencies:** atomics + `lowlevellock-futex.h`, helper funcs implemented elsewhere.
- **Integration role:** Fundamental primitive underpinning many mutex-like internals.
- **Risks/study notes:** Destruction/reuse rules and release-order comments are critical for correctness.

## `sources/base-system/glibc/sysdeps/nptl/malloc-machine.h`
- **Purpose:** NPTL wiring for malloc synchronization primitives.
- **Important symbols/config:** includes `atomic.h`, `libc-lock.h`, then generic malloc-machine.
- **Dependencies:** lock and atomic infrastructure.
- **Integration role:** Selects thread-aware locking backend for malloc.
- **Risks/study notes:** Small wrapper, but lock semantics directly affect allocator safety/perf.

## `sources/base-system/glibc/sysdeps/nptl/proc_service.h`
- **Purpose:** Callback ABI expected by `libthread_db` clients/debuggers.
- **Important symbols/config:** `ps_err_e`, opaque `ps_prochandle`, memory/register/thread area/symbol lookup callbacks.
- **Dependencies:** `sys/procfs.h`, debugger-side implementations.
- **Integration role:** Contract layer between thread debug library and debugger process-control backend.
- **Risks/study notes:** Must stay in sync with debugger expectations; ABI drift breaks tooling.

## `sources/base-system/glibc/sysdeps/nptl/pthread-offsets.h`
- **Purpose:** Compile-time offsets for mutex/rwlock internal fields by word size/endian.
- **Important symbols/config:** `__PTHREAD_MUTEX_KIND_OFFSET`, `__PTHREAD_RWLOCK_FLAGS_OFFSET`.
- **Dependencies:** `bits/wordsize.h`, byte-order macros.
- **Integration role:** Used by low-level code/asm needing stable internal offsets.
- **Risks/study notes:** Any struct layout change must update these constants.

## `sources/base-system/glibc/sysdeps/nptl/pthread.h`
- **Purpose:** Public pthread API header for NPTL-enabled glibc.
- **Important symbols/config:** enums/constants, initializers, cleanup/cancellation macros, full API prototypes, time64 redirects, GNU extensions.
- **Dependencies:** many `bits/*` ABI headers and feature-test macros.
- **Integration role:** User-facing threading ABI surface.
- **Risks/study notes:** Macro complexity (cleanup/cancel paths by compiler/exception mode) is a frequent subtlety hotspot.

## `sources/base-system/glibc/sysdeps/nptl/pthreadP.h`
- **Purpose:** Internal pthread implementation header (types, flags, hidden prototypes, helpers).
- **Important symbols/config:** internal mutex kind bitmasks, robust bits, rwlock flags, global internals (`__nptl_nthreads`, attrs), cancellation helpers (`__do_cancel`), massive hidden proto surface.
- **Dependencies:** descriptor/TLS/lock/atomic/signal internals and scheduler APIs.
- **Integration role:** Central internal contract for almost all NPTL source files.
- **Risks/study notes:** High coupling and macro-heavy behavior; versioned/time64/hidden-symbol consistency is essential.

## `sources/base-system/glibc/sysdeps/nptl/pthread_atfork_compat.h`
- **Purpose:** Version markers for old dynamic `pthread_atfork` compat ABI.
- **Important symbols/config:** introduced `GLIBC_2_0`, obsoleted `GLIBC_2_3`.
- **Dependencies:** symbol versioning framework.
- **Integration role:** Guides compatibility symbol emission/selection.
- **Risks/study notes:** Incorrect tags can regress legacy binary compatibility.

## `sources/base-system/glibc/sysdeps/nptl/pthread_early_init.h`
- **Purpose:** Early pthread defaults initialization called from libc early init.
- **Important symbols/config:** computes default stack size from `RLIMIT_STACK`, `ARCH_STACK_DEFAULT_SIZE`, TLS/static minimums, page alignment, guard size; calls `__pthread_tunables_init`.
- **Dependencies:** rlimit syscall wrapper, loader page-size globals, NPTL stack constants.
- **Integration role:** Establishes sane default thread attributes before user thread creation.
- **Risks/study notes:** Miscomputed min stack can cause hard-to-debug startup/thread failures.

## `sources/base-system/glibc/sysdeps/nptl/pthread_mutex_backoff.h`
- **Purpose:** Stub/generic mutex backoff tuning hooks.
- **Important symbols/config:** `get_jitter()` returns 0, `get_next_backoff()` returns 1 (effectively disable backoff).
- **Dependencies:** architecture overrides may replace behavior.
- **Integration role:** Default fallback for mutex spinning policy.
- **Risks/study notes:** Performance-only risk unless overridden; worth checking arch-specific replacements.

## `sources/base-system/glibc/sysdeps/nptl/pthread_mutex_conf.h`
- **Purpose:** Defines mutex tunable config object and init hook.
- **Important symbols/config:** `struct mutex_config { int spin_count; }`, global `__mutex_aconf`, `__pthread_tunables_init`.
- **Dependencies:** adaptive spin count infra.
- **Integration role:** Bridge between tunables and runtime mutex behavior.
- **Risks/study notes:** Spin-count bounds and initialization timing affect contention performance.

## `sources/base-system/glibc/sysdeps/nptl/resolv-libc.h`
- **Purpose:** Version marker for ANL (async name lookup) now integrated into libc.
- **Important symbols/config:** `ANL_IN_LIBC GLIBC_2_34`.
- **Dependencies:** symbol/version gating.
- **Integration role:** Compatibility logic for resolver/anl symbol placement.
- **Risks/study notes:** Simple but ABI-significant marker.

## `sources/base-system/glibc/sysdeps/nptl/rseq-access.h`
- **Purpose:** Generic macros for accessing per-thread rseq area members.
- **Important symbols/config:** `RSEQ_GETMEM/SETMEM`, `RSEQ_GETMEM_ONCE/SETMEM_ONCE`, atomic-size static asserts.
- **Dependencies:** `atomic.h`, `RSEQ_SELF()` from surrounding rseq context.
- **Integration role:** Shared accessor contract for rseq-enabled fastpaths.
- **Risks/study notes:** Single-copy atomicity assumptions rely on member size constraints.

## `sources/base-system/glibc/sysdeps/nptl/rt-libc.h`
- **Purpose:** Version marker for librt functionality integrated into libc.
- **Important symbols/config:** `RT_IN_LIBC GLIBC_2_34`.
- **Dependencies:** versioned symbol selection.
- **Integration role:** Compatibility/ABI dispatch for rt symbols.
- **Risks/study notes:** Incorrect versioning would affect legacy linkage/runtime behavior.

## `sources/base-system/glibc/sysdeps/nptl/setxid.h`
- **Purpose:** Helper macros for set*id syscalls in threaded vs single-threaded processes.
- **Important symbols/config:** `INLINE_SETXID_SYSCALL`, `__SETXID_n` argument packers, `SINGLE_THREAD_P`, `__nptl_setxid`.
- **Dependencies:** pthread internals, syscall numbers/wrappers, single-threaded detector.
- **Integration role:** Ensures credential-changing syscalls synchronize correctly across threads.
- **Risks/study notes:** Security-sensitive path; wrong branch or arg packing can create privilege/state inconsistencies.

## `sources/base-system/glibc/sysdeps/nptl/stdio-lock.h`
- **Purpose:** NPTL-specific stdio lock type/macros with recursive owner/count semantics.
- **Important symbols/config:** `_IO_lock_t`, `_IO_lock_lock/trylock/unlock`, single-thread fastpath (`SINGLE_THREAD_P`), cleanup region wrappers.
- **Dependencies:** libc lock and low-level lock primitives, `THREAD_SELF`.
- **Integration role:** Provides FILE stream synchronization in libc.
- **Risks/study notes:** Owner/count transitions must be exact; interacts with cancellation cleanup regions.

## `sources/base-system/glibc/sysdeps/nptl/tcb-access.h`
- **Purpose:** Generic macros to read/write current thread descriptor fields.
- **Important symbols/config:** `THREAD_GETMEM/SETMEM`, volatile and indexed variants.
- **Dependencies:** `struct pthread` layout and current-thread retrieval macros elsewhere.
- **Integration role:** Uniform TCB access abstraction across targets.
- **Risks/study notes:** Macro simplicity hides dependence on exact descriptor layout/typing.

## `sources/base-system/glibc/sysdeps/nptl/tcb-offsets.h`
- **Purpose:** Placeholder for architectures that generate override offsets.
- **Important symbols/config:** Comment-only stub.
- **Dependencies:** arch-specific generated `tcb-offsets.h` where needed.
- **Integration role:** Default no-op slot in include hierarchy.
- **Risks/study notes:** On arches requiring offsets, generated override must exist.

## `sources/base-system/glibc/sysdeps/nptl/thread_db.h`
- **Purpose:** Public debugger API for `libthread_db` against NPTL.
- **Important symbols/config:** enums (`td_err_e`, thread states/events), event bitset macros, opaque handles, full td_* API prototypes.
- **Dependencies:** `pthread.h`, procfs types, debugger callbacks from `proc_service.h`.
- **Integration role:** Enables GDB/other tools to inspect and control threaded processes.
- **Risks/study notes:** ABI compatibility with debugger ecosystem is strict; event constants and struct layouts are sensitive.

## `sources/base-system/glibc/sysdeps/nptl/timer_routines.h`
- **Purpose:** NPTL-specific helper for comparing thread attributes in POSIX timer helper logic.
- **Important symbols/config:** `thread_attr_compare` checks key pthread attribute fields and CPU affinity mask equality.
- **Dependencies:** internal pthread attribute representation and `memcmp`.
- **Integration role:** Used to determine attribute equivalence for helper thread/timer behavior.
- **Risks/study notes:** Depends on internal attr layout assumptions; illegal/corrupt attr values intentionally treated as non-equal.

## `sources/base-system/glibc/sysdeps/nptl/tst-mqueue8x.c`
- **Purpose:** Thin test wrapper to compile `rt/tst-mqueue8.c` under NPTL-specific build flags.
- **Important symbols/config:** single include of `<rt/tst-mqueue8.c>`.
- **Dependencies:** upstream `rt` test source and `Makefile` CFLAGS (`-fexceptions`).
- **Integration role:** Ensures mqueue test runs in this configuration matrix.
- **Risks/study notes:** Wrapper itself low risk; behavior depends entirely on included test and compile flags.

