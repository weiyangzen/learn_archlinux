# Research: sources/base-system/glibc/nptl/pthread_attr_setsigmask_internal.c

Source group: `group-002477-34dd66e4d5ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/nptl/DESIGN-systemtap-probes.txt`
- **Purpose:** Documents NPTL SystemTap probe points for thread lifecycle, mutex/rwlock, and condition variables.
- **Important symbols/config:** Probe names (`pthread_create`, `mutex_entry`, `rwlock_unlock`, `cond_wait`, etc.) and exact argument contracts.
- **Dependencies/integration:** Tied to `stap-probe.h` instrumentation in NPTL C code; used by observability/debug tooling, not runtime logic.
- **Risks/study notes:** ABI-like probe arg meaning must stay stable; trace consumers can silently break if probe names/arg order change.

### `sources/base-system/glibc/nptl/Makefile`
- **Purpose:** Central build/test manifest for NPTL sources, symbol-compat objects, test binaries, and per-file flags.
- **Important symbols/config:** `routines`, `tests`, `tests-internal`, `xtests`, many `CFLAGS-*` enabling exceptions/unwind for cancellation paths.
- **Dependencies/integration:** Includes `../Makeconfig` and `../Rules`; coordinates libc/libpthread compatibility and generated artifacts (`multidir.mk`, const headers, printers).
- **Risks/study notes:** Build-flag drift here can change cancellation semantics or unwinding safety; test gating (`build-shared`, `CXX`, `run-built-tests`) affects coverage quality.

### `sources/base-system/glibc/nptl/TODO`
- **Purpose:** Historical/forward-looking NPTL improvement backlog.
- **Important symbols/config:** Notes around mutexattr metadata, adaptive mutex spinning, semaphore wake/cancel behavior.
- **Dependencies/integration:** Reflects design intent for mutex/futex/semaphore internals.
- **Risks/study notes:** Not normative; may be stale. Treat as context, not guaranteed roadmap.

### `sources/base-system/glibc/nptl/TODO-kernel`
- **Purpose:** Kernel-behavior expectations relevant to thread/process semantics.
- **Important symbols/config:** setuid/setgid process-wide effects, `rlimit`/`SIGXCPU`, `getrusage`, scheduler fairness.
- **Dependencies/integration:** Cross-layer contract between glibc NPTL and Linux kernel.
- **Risks/study notes:** Good for understanding historical assumptions; may not match modern kernel behavior exactly.

### `sources/base-system/glibc/nptl/TODO-testing`
- **Purpose:** Test coverage gaps list for pthread scheduling/stack attribute APIs.
- **Important symbols/config:** Mentions `pthread_attr_[sg]etschedparam`, `pthread_attr_[sg]etstack`, `pthread_[gs]etschedparam`.
- **Dependencies/integration:** Maps to NPTL test suite priorities.
- **Risks/study notes:** Useful pointer to likely weakly-tested edge cases.

### `sources/base-system/glibc/nptl/Versions`
- **Purpose:** Symbol version script defining exported ABI across libc/libpthread/ld.
- **Important symbols/config:** Version nodes from `GLIBC_2.0` through `GLIBC_2.42+`, `GLIBC_PRIVATE`, libpthread placeholders, merged exports in `GLIBC_2.34`.
- **Dependencies/integration:** Drives linker symbol versioning and backward compatibility behavior.
- **Risks/study notes:** High ABI risk file; accidental symbol move/removal breaks old binaries or compat loading.

### `sources/base-system/glibc/nptl/alloca_cutoff.c`
- **Purpose:** Runtime check for whether stack allocation size is acceptable.
- **Important symbols/config:** `__libc_alloca_cutoff`, `__MAX_ALLOCA_CUTOFF`, `THREAD_GETMEM(...stackblock_size)`.
- **Dependencies/integration:** Uses thread descriptor and fallback for pre-thread-init main thread.
- **Risks/study notes:** Conservative thresholding avoids stack overflow; behavior depends on accurate `stackblock_size`.

### `sources/base-system/glibc/nptl/allocatestack.c`
- **Purpose:** Core stack+TCB allocation/reuse path for `pthread_create`.
- **Important symbols/config:** Cache lookup (`get_cached_stack`), guard strategy (`ALLOCATE_GUARD_MADV_GUARD`/`PROT_NONE`), TLS setup/teardown, user-supplied stack handling.
- **Dependencies/integration:** Heavy use of loader globals (`GL(...)`), TLS allocator (`_dl_allocate_tls_init`), futex/locks, memory mapping syscalls.
- **Risks/study notes:** Extremely concurrency-sensitive and kernel-feature-sensitive; guard resizing, cache reuse, and cleanup paths are prime bug surfaces.

### `sources/base-system/glibc/nptl/cancellation.c`
- **Purpose:** Cancellable syscall wrappers and cancellation entrypoint logic.
- **Important symbols/config:** `__internal_syscall_cancel`, `__syscall_cancel`, `__syscall_do_cancel`, `cancelhandling` bit checks.
- **Dependencies/integration:** Called by `SYSCALL_CANCEL` macros and arch cancel bridge (`__syscall_cancel_arch`).
- **Risks/study notes:** Assumes EINTR/no-side-effect semantics for cancellable syscalls; mismatch with kernel behavior can cause subtle correctness bugs.

### `sources/base-system/glibc/nptl/cleanup.c`
- **Purpose:** New-style unwind cleanup registration/unregistration.
- **Important symbols/config:** `___pthread_register_cancel`, `___pthread_unregister_cancel`; stores `cleanup_jmp_buf`.
- **Dependencies/integration:** Used by cancellation/unwind paths; versioned for libc+libpthread compatibility.
- **Risks/study notes:** Symbol version plumbing is critical for old binaries.

### `sources/base-system/glibc/nptl/cleanup_compat.c`
- **Purpose:** Legacy `_pthread_cleanup_push/pop` compatibility implementation.
- **Important symbols/config:** manipulates per-thread `cleanup` linked list.
- **Dependencies/integration:** Exposes old symbol versions while mapping to current internals.
- **Risks/study notes:** Compatibility layer must preserve historical semantics exactly.

### `sources/base-system/glibc/nptl/cleanup_defer.c`
- **Purpose:** Register/unregister cleanup while forcing deferred cancellation mode.
- **Important symbols/config:** `___pthread_register_cancel_defer`, `___pthread_unregister_cancel_restore`, toggles `CANCELTYPE_BITMASK`.
- **Dependencies/integration:** Integrates cleanup stack with cancellation state transitions.
- **Risks/study notes:** Race-sensitive CAS loops; restoring async mode can immediately trigger cancel.

### `sources/base-system/glibc/nptl/cleanup_defer_compat.c`
- **Purpose:** GLIBC_2.0 compatibility wrappers for defer/restore cleanup API.
- **Important symbols/config:** `_pthread_cleanup_push_defer`, `_pthread_cleanup_pop_restore`.
- **Dependencies/integration:** Uses internal libc cleanup helpers.
- **Risks/study notes:** Old ABI shims remain security/correctness-relevant despite small size.

### `sources/base-system/glibc/nptl/cleanup_routine.c`
- **Purpose:** Minimal helper to execute cleanup frame callback if flagged.
- **Important symbols/config:** `___pthread_cleanup_routine`.
- **Dependencies/integration:** Used by cancellation/unwinding scaffolding and compat symboling.
- **Risks/study notes:** Tiny but ABI-exposed.

### `sources/base-system/glibc/nptl/default-sched.h`
- **Purpose:** Stub fallback for collecting default scheduling attributes.
- **Important symbols/config:** `collect_default_sched` no-op implementation.
- **Dependencies/integration:** Included by pthread creation path on targets lacking custom implementation.
- **Risks/study notes:** Intentional stub avoids scheduler syscalls/warnings; behavior may surprise if caller expects actual policy fetch.

### `sources/base-system/glibc/nptl/descr-const.sym`
- **Purpose:** Generates constant exports for cancellation bits used by arch code.
- **Important symbols/config:** `TCB_CANCELED_BIT`, `TCB_CANCELED_BITMASK`.
- **Dependencies/integration:** Consumed by generated headers/asm interfaces.
- **Risks/study notes:** Must track `descr.h` bit assignments exactly.

### `sources/base-system/glibc/nptl/descr.h`
- **Purpose:** Primary internal NPTL thread descriptor and cancellation-state contract.
- **Important symbols/config:** `struct pthread`, cleanup/unwind buffers, robust mutex queue macros, cancel bit masks, TLS/stack fields.
- **Dependencies/integration:** Included almost everywhere in NPTL; cross-couples mutex, TLS, cancellation, join, debug, setxid.
- **Risks/study notes:** Highest blast-radius header; layout/bit changes affect ABI-adjacent internals, thread_db, and architecture-specific code.

### `sources/base-system/glibc/nptl/errno-loc.c`
- **Purpose:** NPTL wrapper inclusion of shared `errno` location implementation.
- **Important symbols/config:** Includes `../csu/errno-loc.c`.
- **Dependencies/integration:** Provides thread-local errno mechanics in this subdir build context.
- **Risks/study notes:** Indirection file; real behavior lives in included source.

### `sources/base-system/glibc/nptl/events.c`
- **Purpose:** Stub event hooks for thread debugger events.
- **Important symbols/config:** `__nptl_create_event`, `__nptl_death_event`.
- **Dependencies/integration:** Linked so probes/hooks can resolve even when no-op.
- **Risks/study notes:** Behavior intentionally empty; tooling may depend on symbol presence, not function body.

### `sources/base-system/glibc/nptl/futex-internal.c`
- **Purpose:** Shared futex wait/PI-lock helpers with time64 and cancellation support.
- **Important symbols/config:** `__futex_abstimed_wait*`, `__futex_lock_pi64`, clock-id validation, error normalization.
- **Dependencies/integration:** Core building block for mutex/rwlock/condvar/barrier internals.
- **Risks/study notes:** Kernel API corner cases (`ENOSYS`, 32/64-bit time cutoff, unsupported clocks) are carefully encoded; regressions here cascade widely.

### `sources/base-system/glibc/nptl/libc-cleanup.c`
- **Purpose:** libc-internal cleanup push/pop with temporary deferred cancellation.
- **Important symbols/config:** `__libc_cleanup_push_defer`, `__libc_cleanup_pop_restore`.
- **Dependencies/integration:** Used by internal libc code needing cancellation-safe cleanup scope.
- **Risks/study notes:** Same cancel-state race concerns as pthread-facing defer code.

### `sources/base-system/glibc/nptl/libpthread-compat.c`
- **Purpose:** Supplies placeholder symbols for removed historical libpthread versions.
- **Important symbols/config:** `__libpthread_version_placeholder_1` + many `compat_symbol` mappings.
- **Dependencies/integration:** Keeps old SONAME/version expectations satisfiable post-merge.
- **Risks/study notes:** Pure ABI glue; removing seemingly-dead mappings can break ancient binaries.

### `sources/base-system/glibc/nptl/lowlevellock.c`
- **Purpose:** Futex-based low-level lock wait/wake primitives.
- **Important symbols/config:** `__lll_lock_wait[_private]`, `__lll_lock_wake[_private]`, `LIBC_PROBE` hooks.
- **Dependencies/integration:** Used across NPTL and libc low-level lock macros.
- **Risks/study notes:** Memory ordering and state encoding (`0/1/2`) are critical; tiny logic errors create deadlocks.

### `sources/base-system/glibc/nptl/nptl-printers.py`
- **Purpose:** GDB pretty-printers for pthread lock/attr structures.
- **Important symbols/config:** Printers for mutex/cond/rwlock (+attrs), constants from `nptl_lock_constants`.
- **Dependencies/integration:** Debug tooling only; loaded in GDB sessions.
- **Risks/study notes:** Must stay aligned with internal struct/bit layouts; stale printers mislead debugging.

### `sources/base-system/glibc/nptl/nptl-stack.c`
- **Purpose:** Stack cache lifecycle management and stack deallocation policy.
- **Important symbols/config:** `__nptl_stack_cache_maxsize`, `__nptl_stack_hugetlb`, list add/del with in-flight marker, `__pthread_get_minstack`.
- **Dependencies/integration:** Called from thread exit/free paths and stack allocation cache.
- **Risks/study notes:** Concurrent list mutation protocol (barriers + `dl_in_flight_stack`) is subtle and debugger-sensitive.

### `sources/base-system/glibc/nptl/nptl-stack.h`
- **Purpose:** Public-internal interface for stack cache and static TLS sizing.
- **Important symbols/config:** `__nptl_stack_in_use`, stack list APIs, `__nptl_tls_static_size_for_stack`.
- **Dependencies/integration:** Shared by alloc/free stack logic.
- **Risks/study notes:** `__nptl_stack_in_use` name is semantically non-obvious (`joinstate == EXITED`); easy to misread.

### `sources/base-system/glibc/nptl/nptl_deallocate_tsd.c`
- **Purpose:** Thread-specific-data destructor loop at thread teardown.
- **Important symbols/config:** Iterates two-level key array, validates key sequence, respects `PTHREAD_DESTRUCTOR_ITERATIONS`.
- **Dependencies/integration:** Uses global `__pthread_keys`; called during thread exit cleanup.
- **Risks/study notes:** Re-entrancy via destructors is intentionally handled; ordering and iteration cap affect leak vs loop safety.

### `sources/base-system/glibc/nptl/nptl_free_tcb.c`
- **Purpose:** Final thread control block cleanup and stack handoff to cache.
- **Important symbols/config:** sets `TERMINATED_BITMASK`, frees `tpp`, calls `__nptl_deallocate_stack`.
- **Dependencies/integration:** End-of-life path after thread exit/join processing.
- **Risks/study notes:** Must execute once; bit-based idempotence protects against double free.

### `sources/base-system/glibc/nptl/nptl_lock_constants.pysym`
- **Purpose:** Generates Python-visible constants for GDB pretty-printers.
- **Important symbols/config:** mutex/cond/rwlock bit masks, status constants, protocol flags.
- **Dependencies/integration:** Build-generated input for `nptl-printers.py`.
- **Risks/study notes:** Constant drift causes incorrect debugger output.

### `sources/base-system/glibc/nptl/nptl_nthreads.c`
- **Purpose:** Defines global running-thread counter.
- **Important symbols/config:** `unsigned int __nptl_nthreads = 1`.
- **Dependencies/integration:** Used by internals/thread_db visibility.
- **Risks/study notes:** Tiny file, but symbol visibility/initial value are externally consumed.

### `sources/base-system/glibc/nptl/nptl_setxid.c`
- **Purpose:** Process-wide set*id synchronization across all threads via signal+futex protocol.
- **Important symbols/config:** `xid_command`, `__nptl_setxid_sighandler`, mark/signal/unmark loops, consistency checker `setxid_error`.
- **Dependencies/integration:** Relies on thread lists (`dl_stack_used/user`), `SIGSETXID`, cancellation bits, tgkill/futex waits.
- **Risks/study notes:** Security-sensitive and highly concurrent; incorrect flag/futex handling can deadlock privilege-changing syscalls.

### `sources/base-system/glibc/nptl/nptlfreeres.c`
- **Purpose:** One-shot libpthread resource free routine.
- **Important symbols/config:** `__libpthread_freeres` calls default attr freeres and frees stack cache.
- **Dependencies/integration:** Invoked by libc freeres infrastructure.
- **Risks/study notes:** Must run once; mostly leak-cleanup path.

### `sources/base-system/glibc/nptl/old_pthread_cond_broadcast.c`
- **Purpose:** GLIBC_2.0 condvar broadcast compatibility shim.
- **Important symbols/config:** lazily allocates real `pthread_cond_t` behind old `pthread_cond_2_0_t`.
- **Dependencies/integration:** Bridges legacy ABI to modern condvar implementation.
- **Risks/study notes:** Lazy alloc under races handled via atomic CAS; OOM path returns `ENOMEM`.

### `sources/base-system/glibc/nptl/old_pthread_cond_destroy.c`
- **Purpose:** GLIBC_2.0 condvar destroy compatibility.
- **Important symbols/config:** frees lazily allocated cond object pointer.
- **Dependencies/integration:** Complements old init/signal/wait wrappers.
- **Risks/study notes:** Assumes compat object lifetime discipline by caller.

### `sources/base-system/glibc/nptl/old_pthread_cond_init.c`
- **Purpose:** GLIBC_2.0 condvar init compatibility.
- **Important symbols/config:** sets legacy pointer to `NULL`, rejects unsupported attrs (`pshared`/non-realtime clock).
- **Dependencies/integration:** Enables deferred allocation by later wait/signal/broadcast compat calls.
- **Risks/study notes:** Intentionally reduced feature set vs modern condvars.

### `sources/base-system/glibc/nptl/old_pthread_cond_signal.c`
- **Purpose:** GLIBC_2.0 condvar signal compatibility shim.
- **Important symbols/config:** lazy allocate + delegate to `__pthread_cond_signal`.
- **Dependencies/integration:** Legacy ABI bridge.
- **Risks/study notes:** Same race/OOM considerations as broadcast shim.

### `sources/base-system/glibc/nptl/old_pthread_cond_timedwait.c`
- **Purpose:** GLIBC_2.0 timedwait compatibility shim.
- **Important symbols/config:** lazy allocate + delegate to modern timedwait.
- **Dependencies/integration:** Legacy ABI bridge for timed waits.
- **Risks/study notes:** OOM before wait path is observable behavior difference from in-place modern object.

### `sources/base-system/glibc/nptl/old_pthread_cond_wait.c`
- **Purpose:** GLIBC_2.0 wait compatibility shim.
- **Important symbols/config:** lazy allocate + delegate to modern wait.
- **Dependencies/integration:** Legacy ABI bridge.
- **Risks/study notes:** Same compatibility caveats as related old cond files.

### `sources/base-system/glibc/nptl/perf.c`
- **Purpose:** Standalone thread-performance benchmark/test utility.
- **Important symbols/config:** argp-driven workload model, sync modes (`signal` vs `join`), optional timing/progress, stack/guard tuning.
- **Dependencies/integration:** Uses pthread APIs plus local clock helpers; primarily test tooling, not library runtime.
- **Risks/study notes:** Contains custom `clock_gettime/clock_getcpuclockid` and `/proc/cpuinfo` parsing assumptions; portability/accuracy limited.

### `sources/base-system/glibc/nptl/pthread_attr_copy.c`
- **Purpose:** Deep-copy helper for `pthread_attr_t`, including extension fields.
- **Important symbols/config:** copies affinity and signal-mask extension via setters; transactional temp object pattern.
- **Dependencies/integration:** Used where attr duplication must preserve optional extension-owned memory.
- **Risks/study notes:** Correct cleanup on partial failure is key to avoid leaks.

### `sources/base-system/glibc/nptl/pthread_attr_destroy.c`
- **Purpose:** Releases dynamic extension storage for pthread attributes.
- **Important symbols/config:** frees `extension->cpuset` and `extension`; handles old-struct compatibility flag.
- **Dependencies/integration:** Called by public `pthread_attr_destroy`.
- **Risks/study notes:** Must remain no-op-safe for partially initialized/old-layout attrs.

### `sources/base-system/glibc/nptl/pthread_attr_extension.c`
- **Purpose:** Allocates lazy extension block inside internal `pthread_attr`.
- **Important symbols/config:** `__pthread_attr_extension`.
- **Dependencies/integration:** Shared by affinity/sigmask setters.
- **Risks/study notes:** `errno`-style return path used by multiple APIs.

### `sources/base-system/glibc/nptl/pthread_attr_getaffinity.c`
- **Purpose:** Gets thread-affinity mask from attribute object, with old/new ABI variants.
- **Important symbols/config:** `__pthread_attr_getaffinity_new`, old fixed-size compat wrapper.
- **Dependencies/integration:** Reads extension cpuset; versioned across libpthread epochs.
- **Risks/study notes:** Explicit check for non-zero bits outside destination size prevents silent truncation bugs.

### `sources/base-system/glibc/nptl/pthread_attr_getdetachstate.c`
- **Purpose:** Returns detached/joinable flag from attr bits.
- **Important symbols/config:** checks `ATTR_FLAG_DETACHSTATE`.
- **Dependencies/integration:** Simple accessor used by pthread_create callers/tooling.
- **Risks/study notes:** Minimal; relies on consistent flag semantics.

### `sources/base-system/glibc/nptl/pthread_attr_getguardsize.c`
- **Purpose:** Returns stored guard size attribute.
- **Important symbols/config:** exposes `iattr->guardsize`; versioned symbol.
- **Dependencies/integration:** Works with setguardsize and stack allocator’s internal rounding.
- **Risks/study notes:** Returns user value, not necessarily effective mapped guard size.

### `sources/base-system/glibc/nptl/pthread_attr_getinheritsched.c`
- **Purpose:** Returns inherit-vs-explicit scheduling mode.
- **Important symbols/config:** `ATTR_FLAG_NOTINHERITSCHED`.
- **Dependencies/integration:** Used during thread creation scheduling decision path.
- **Risks/study notes:** Straight flag mapping.

### `sources/base-system/glibc/nptl/pthread_attr_getschedparam.c`
- **Purpose:** Returns scheduling parameter struct from attr.
- **Important symbols/config:** memcpy of `schedparam`.
- **Dependencies/integration:** Paired with setschedparam/policy validation path.
- **Risks/study notes:** No validation at read time.

### `sources/base-system/glibc/nptl/pthread_attr_getschedpolicy.c`
- **Purpose:** Returns scheduling policy from attr.
- **Important symbols/config:** direct `schedpolicy` read.
- **Dependencies/integration:** Used with inheritsched and schedparam configuration.
- **Risks/study notes:** Caller must handle unset/default states.

### `sources/base-system/glibc/nptl/pthread_attr_getscope.c`
- **Purpose:** Returns contention scope (system/process) view from flags.
- **Important symbols/config:** `ATTR_FLAG_SCOPEPROCESS`.
- **Dependencies/integration:** Mostly legacy API surface.
- **Risks/study notes:** Linux NPTL effectively supports system scope; process scope set path returns `ENOTSUP`.

### `sources/base-system/glibc/nptl/pthread_attr_getsigmask.c`
- **Purpose:** Gets optional per-attr signal mask extension.
- **Important symbols/config:** returns `PTHREAD_ATTR_NO_SIGMASK_NP` when unset.
- **Dependencies/integration:** Works with `_setsigmask_np` extension.
- **Risks/study notes:** Non-zero success-like status code requires caller awareness.

### `sources/base-system/glibc/nptl/pthread_attr_getstack.c`
- **Purpose:** Returns configured stack base+size with growth-direction normalization.
- **Important symbols/config:** `_STACK_GROWS_DOWN` address adjustment.
- **Dependencies/integration:** Paired with `pthread_attr_setstack`.
- **Risks/study notes:** Address meaning differs from deprecated `getstackaddr`.

### `sources/base-system/glibc/nptl/pthread_attr_getstackaddr.c`
- **Purpose:** Deprecated getter for raw stack address field.
- **Important symbols/config:** versioned + `link_warning` deprecation.
- **Dependencies/integration:** Legacy compatibility API.
- **Risks/study notes:** Semantics ambiguous across architectures; prefer `pthread_attr_getstack`.

### `sources/base-system/glibc/nptl/pthread_attr_getstacksize.c`
- **Purpose:** Returns explicit or default stack size.
- **Important symbols/config:** falls back to `__default_pthread_attr` under lock.
- **Dependencies/integration:** Consulted by callers and tests; used before create.
- **Risks/study notes:** Depends on global default attr initialization.

### `sources/base-system/glibc/nptl/pthread_attr_init.c`
- **Purpose:** Initializes pthread attributes (modern and GLIBC_2.0 compat variant).
- **Important symbols/config:** zero-init, default guardsize=`pagesize`, old-attr flag in compat path.
- **Dependencies/integration:** Entry point for all attr setup flows.
- **Risks/study notes:** Compat path intentionally omits modern extension/list features.

### `sources/base-system/glibc/nptl/pthread_attr_setaffinity.c`
- **Purpose:** Sets/clears per-attr CPU affinity mask with dynamic sizing.
- **Important symbols/config:** alloc/realloc extension `cpuset`, multi-version symbols.
- **Dependencies/integration:** Consumed by thread create setup and attr copy.
- **Risks/study notes:** Memory management and size tracking correctness required to avoid overflow/leak.

### `sources/base-system/glibc/nptl/pthread_attr_setdetachstate.c`
- **Purpose:** Sets detach state flag with input validation.
- **Important symbols/config:** accepts joinable/detached only.
- **Dependencies/integration:** Affects join lifecycle semantics at create time.
- **Risks/study notes:** Invalid values return `EINVAL`.

### `sources/base-system/glibc/nptl/pthread_attr_setguardsize.c`
- **Purpose:** Stores requested guard size unrounded.
- **Important symbols/config:** no normalization at set time.
- **Dependencies/integration:** allocator rounds/enforces `ARCH_MIN_GUARD_SIZE` later; API preserves user-visible value.
- **Risks/study notes:** Reported guard and effective guard can differ intentionally.

### `sources/base-system/glibc/nptl/pthread_attr_setinheritsched.c`
- **Purpose:** Configures inherit vs explicit scheduling mode.
- **Important symbols/config:** sets/clears `ATTR_FLAG_NOTINHERITSCHED`.
- **Dependencies/integration:** influences scheduler field collection during thread setup.
- **Risks/study notes:** Strict enum validation.

### `sources/base-system/glibc/nptl/pthread_attr_setschedparam.c`
- **Purpose:** Sets scheduling parameters with policy-aware priority validation.
- **Important symbols/config:** `check_sched_priority_attr`, `ATTR_FLAG_SCHED_SET`.
- **Dependencies/integration:** interacts with sched policy and create-time scheduling syscalls.
- **Risks/study notes:** Requires coherent policy/priority combination.

### `sources/base-system/glibc/nptl/pthread_attr_setschedpolicy.c`
- **Purpose:** Sets scheduling policy with validation.
- **Important symbols/config:** `check_sched_policy_attr`, `ATTR_FLAG_POLICY_SET`.
- **Dependencies/integration:** paired with setschedparam and inheritsched.
- **Risks/study notes:** Invalid/unsupported policy rejected early.

### `sources/base-system/glibc/nptl/pthread_attr_setscope.c`
- **Purpose:** Sets contention scope.
- **Important symbols/config:** accepts `PTHREAD_SCOPE_SYSTEM`; returns `ENOTSUP` for process scope.
- **Dependencies/integration:** mostly standards API compatibility.
- **Risks/study notes:** Portable code must handle `ENOTSUP`.

### `sources/base-system/glibc/nptl/pthread_attr_setsigmask.c`
- **Purpose:** Public API to set thread-start signal mask attribute.
- **Important symbols/config:** calls internal setter then strips glibc internal signals.
- **Dependencies/integration:** used by thread creation to seed new thread mask.
- **Risks/study notes:** filtering behavior differs from raw internal setter.

### `sources/base-system/glibc/nptl/pthread_attr_setsigmask_internal.c`
- **Purpose:** Internal setter for attr signal mask (including internal signals).
- **Important symbols/config:** supports unset via `sigmask==NULL`, lazy extension allocation.
- **Dependencies/integration:** used by public API and internal attr copy paths.
- **Risks/study notes:** Must keep `sigmask_set` tri-state behavior consistent.

### `sources/base-system/glibc/nptl/pthread_attr_setstack.c`
- **Purpose:** Sets explicit stack address+size for thread attribute.
- **Important symbols/config:** `check_stacksize_attr`, growth-direction address normalization, compat for historical `PTHREAD_STACK_MIN`.
- **Dependencies/integration:** drives user-supplied stack path in allocator.
- **Risks/study notes:** ABI/version branches matter on platforms with non-16384 legacy minimum.

### `sources/base-system/glibc/nptl/pthread_attr_setstackaddr.c`
- **Purpose:** Deprecated setter for stack address only.
- **Important symbols/config:** sets `ATTR_FLAG_STACKADDR`, deprecation link warning.
- **Dependencies/integration:** legacy compatibility with old API style.
- **Risks/study notes:** Easy to misuse without corresponding size; prefer `pthread_attr_setstack`.

### `sources/base-system/glibc/nptl/pthread_attr_setstacksize.c`
- **Purpose:** Sets stack size with validation and old-version compatibility.
- **Important symbols/config:** `check_stacksize_attr`; old compat path hardcodes 16384 minimum.
- **Dependencies/integration:** consumed by create allocator and `getstacksize`.
- **Risks/study notes:** Version-dependent minima can affect old binary behavior.

### `sources/base-system/glibc/nptl/pthread_barrier_destroy.c`
- **Purpose:** Safe barrier destruction with wait-for-all-leavers protocol.
- **Important symbols/config:** manipulates `in/out`, uses reset-threshold trick, acquire fence before reuse.
- **Dependencies/integration:** tightly coupled to `pthread_barrier_wait` algorithm.
- **Risks/study notes:** Memory-order guarantees are central; misuse can cause UAF on barrier memory.

### `sources/base-system/glibc/nptl/pthread_barrier_init.c`
- **Purpose:** Initializes barrier internals and validates `count`.
- **Important symbols/config:** rejects `count==0` or `>=BARRIER_IN_THRESHOLD`; maps pshared to futex private/shared.
- **Dependencies/integration:** input contract for wait/destroy algorithm.
- **Risks/study notes:** Threshold constraint is implementation-driven, not pure POSIX expectation.

### `sources/base-system/glibc/nptl/pthread_barrier_wait.c`
- **Purpose:** Main barrier algorithm with round tracking, futex waiting, overflow-reset handling.
- **Important symbols/config:** `in/out/current_round/count`, reset restart path, one serial-thread return.
- **Dependencies/integration:** synchronized with barrier init/destroy semantics and futex helpers.
- **Risks/study notes:** Highly nontrivial atomic protocol; comments are essential reading for any modification.

### `sources/base-system/glibc/nptl/pthread_barrierattr_destroy.c`
- **Purpose:** Barrier-attr destroy no-op.
- **Important symbols/config:** returns 0; versioned.
- **Dependencies/integration:** API completeness.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/nptl/pthread_barrierattr_getpshared.c`
- **Purpose:** Returns barrier attr `pshared`.
- **Important symbols/config:** direct field read.
- **Dependencies/integration:** paired with set/init.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/nptl/pthread_barrierattr_init.c`
- **Purpose:** Initializes barrier attr to process-private.
- **Important symbols/config:** type-size assertions, `pshared` default.
- **Dependencies/integration:** default consumed by barrier init if attr passed through.
- **Risks/study notes:** Minimal.

### `sources/base-system/glibc/nptl/pthread_barrierattr_setpshared.c`
- **Purpose:** Validates and sets barrier `pshared`.
- **Important symbols/config:** accepts private/shared only; returns `EINVAL` otherwise.
- **Dependencies/integration:** influences futex mode chosen at barrier init.
- **Risks/study notes:** Wrong `pshared` in cross-process use leads to hangs.

### `sources/base-system/glibc/nptl/pthread_cancel.c`
- **Purpose:** Implements `pthread_cancel` and SIGCANCEL delivery/handler logic.
- **Important symbols/config:** `sigcancel_handler`, `cancelhandling` bit transitions, lazy signal-handler install, self-cancel path.
- **Dependencies/integration:** ties into unwind runtime, syscall-cancel bridge, `pthread_kill_internal`, single-threaded fastpath flags.
- **Risks/study notes:** One of the most delicate files; async cancellation, signal provenance checks, and unwind availability are critical for safety.

### `sources/base-system/glibc/nptl/pthread_cleanup_upto.c`
- **Purpose:** Runs cleanup handlers up to a target unwind frame.
- **Important symbols/config:** `_JMPBUF_UNWINDS_ADJ`, stack-adjusted pointer comparisons for both stack-growth directions.
- **Dependencies/integration:** used in cancellation/unwind transitions.
- **Risks/study notes:** Frame math must match architecture stack direction exactly.

### `sources/base-system/glibc/nptl/pthread_clockjoin.c`
- **Purpose:** `pthread_clockjoin_np` implementation with time64 handling.
- **Important symbols/config:** validates futex-supported clock IDs, converts `timespec` to `__timespec64`, delegates to `__pthread_clockjoin_ex`.
- **Dependencies/integration:** integrates join timeout path with futex clock support and symbol-version compat.
- **Risks/study notes:** Clock-id support and 32/64-bit timesize compatibility are primary edge cases.

