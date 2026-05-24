# Research: sources/base-system/glibc/nptl/pthread_rwlockattr_getpshared.c

Source group: `group-002479-c85184e8ca16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlock_common.c`
- **Purpose:** Core NPTL POSIX rwlock algorithm (reader/writer acquisition + release slow/fast paths, timed waits, phase handover, fairness modes).
- **Important symbols/config:** `__readers` bitfield state machine (`WRPHASE`, `WRLOCKED`, reader count, `RWAITING`), `__wrphase_futex`, `__writers_futex`, `__writers`, `__cur_writer`; lock kinds `PTHREAD_RWLOCK_PREFER_*`; heavy use of acquire/release/relaxed atomics.
- **Dependencies/integration:** Uses `futex-internal.h` (`futex_wake`, `__futex_abstimed_wait64`), thread TID TLS macros (`THREAD_GETMEM`), shared/private futex mode via `__shared`; included directly by rwlock entrypoint C files.
- **Risks/study notes:** Very subtle correctness around explicit hand-over and destruction-safety; timeout paths intentionally may still acquire after timeout race; many `TODO Back-off` spots indicate contention-tuning gaps; high audit value for memory-order reasoning and fairness/starvation behavior.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlock_destroy.c`
- **Purpose:** Public `pthread_rwlock_destroy` symbol implementation.
- **Important symbols/config:** `___pthread_rwlock_destroy` returns `0` unconditionally; `LIBC_PROBE` hook; symbol versioning/compat shims.
- **Dependencies/integration:** ABI plumbing between libc/libpthread symbol eras.
- **Risks/study notes:** No runtime validation of “not in use”; relies on POSIX preconditions and rwlock algorithm guarantees.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlock_init.c`
- **Purpose:** Initialize `pthread_rwlock_t` from optional attributes.
- **Important symbols/config:** `default_rwlockattr`; ABI assertions on type size/flag offset; sets `__flags` and `__shared`.
- **Dependencies/integration:** Tied to static initializer ABI via offset checks; complements `pthread_rwlock_common.c` field semantics.
- **Risks/study notes:** Minimal logic; correctness mainly in preserving ABI layout and `__shared==0` for private locks.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlock_rdlock.c`
- **Purpose:** Non-timed read-lock API wrapper.
- **Important symbols/config:** Calls `__pthread_rwlock_rdlock_full64(..., CLOCK_REALTIME, NULL)`; probes on entry/acquire.
- **Dependencies/integration:** Includes `pthread_rwlock_common.c` directly; symbol aliases/versioning.
- **Risks/study notes:** Behavior entirely delegated to common core.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlock_timedrdlock.c`
- **Purpose:** Timed read-lock API (`timespec`/`timespec64`) wrapper.
- **Important symbols/config:** `___pthread_rwlock_timedrdlock64`; `__TIMESIZE` compatibility conversion.
- **Dependencies/integration:** Delegates to `__pthread_rwlock_rdlock_full64`.
- **Risks/study notes:** Time conversion and ABI variant handling are key review points.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlock_timedwrlock.c`
- **Purpose:** Timed write-lock API wrapper.
- **Important symbols/config:** `___pthread_rwlock_timedwrlock64`; `timespec` to `__timespec64` conversion on 32-bit time ABIs.
- **Dependencies/integration:** Delegates to `__pthread_rwlock_wrlock_full64`.
- **Risks/study notes:** Same time64 ABI surface as timedrdlock.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlock_tryrdlock.c`
- **Purpose:** Non-blocking read-lock attempt.
- **Important symbols/config:** CAS-loop on `__readers`; respects writer-preference nonrecursive mode; `EAGAIN` on reader-count overflow; may start read phase and wake `__wrphase_futex`.
- **Dependencies/integration:** Uses common rwlock internals + futex wake path.
- **Risks/study notes:** Live-lock/backoff TODO; strict POSIX non-spurious-failure requirement drives CAS retries.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlock_trywrlock.c`
- **Purpose:** Non-blocking write-lock attempt.
- **Important symbols/config:** Acceptable states mapped from rwlock state machine; CAS sets `WRPHASE|WRLOCKED`; initializes `__writers_futex`, maybe `__wrphase_futex`, sets `__cur_writer`.
- **Dependencies/integration:** Uses `pthreadP.h` atomics and rwlock bit encoding.
- **Risks/study notes:** Fairness semantics differ by `prefer_writer`; TODO backoff under contention.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlock_unlock.c`
- **Purpose:** Unified unlock entrypoint for reader/writer owners.
- **Important symbols/config:** Checks `__cur_writer` against self TID to dispatch to `__pthread_rwlock_wrunlock` vs `__pthread_rwlock_rdunlock`.
- **Dependencies/integration:** Includes common core; symbol compat includes note about historical `__pthread_rwlock_unlock` leak.
- **Risks/study notes:** Ownership inference hinges on `__cur_writer` visibility guarantees established in common algorithm.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlock_wrlock.c`
- **Purpose:** Non-timed write-lock API wrapper.
- **Important symbols/config:** Calls `__pthread_rwlock_wrlock_full64(..., CLOCK_REALTIME, NULL)`; probes.
- **Dependencies/integration:** Direct include of common file; symbol versioning/aliases.
- **Risks/study notes:** No independent logic.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlockattr_destroy.c`
- **Purpose:** Destroy rwlock attributes object.
- **Important symbols/config:** No-op returning `0`.
- **Dependencies/integration:** Symbol versioning.
- **Risks/study notes:** Standard attribute-destroy no-op pattern.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlockattr_getkind_np.c`
- **Purpose:** Read non-portable rwlock preference kind.
- **Important symbols/config:** Exposes internal `lockkind`.
- **Dependencies/integration:** Attribute struct from `pthreadP.h`.
- **Risks/study notes:** No validation; assumes initialized attr.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlockattr_getpshared.c`
- **Purpose:** Read process-shared attribute.
- **Important symbols/config:** Returns internal `pshared`.
- **Dependencies/integration:** Uses internal attr layout.
- **Risks/study notes:** Straight pass-through.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlockattr_init.c`
- **Purpose:** Initialize rwlock attributes defaults.
- **Important symbols/config:** ABI size assertions; defaults `lockkind=PTHREAD_RWLOCK_DEFAULT_NP`, `pshared=PTHREAD_PROCESS_PRIVATE`.
- **Dependencies/integration:** Internal attr struct compatibility.
- **Risks/study notes:** ABI assertions protect layout drift.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlockattr_setkind_np.c`
- **Purpose:** Set non-portable rwlock preference.
- **Important symbols/config:** Accepts only three known `PTHREAD_RWLOCK_PREFER_*` constants; else `EINVAL`.
- **Dependencies/integration:** Attribute struct mutation.
- **Risks/study notes:** Validation boundary for fairness policy inputs.

### FILE: `sources/base-system/glibc/nptl/pthread_rwlockattr_setpshared.c`
- **Purpose:** Set process-shared/private attr.
- **Important symbols/config:** Validates `PTHREAD_PROCESS_PRIVATE/SHARED`; else `EINVAL`.
- **Dependencies/integration:** Consumed by rwlock init to set futex sharing mode.
- **Risks/study notes:** Minimal.

### FILE: `sources/base-system/glibc/nptl/pthread_self.c`
- **Purpose:** `pthread_self` implementation.
- **Important symbols/config:** Returns `THREAD_SELF` TLS pointer cast to `pthread_t`.
- **Dependencies/integration:** TLS runtime (`tls.h`, `pthreadP.h`).
- **Risks/study notes:** Fundamental identity primitive; architecture TLS correctness critical.

### FILE: `sources/base-system/glibc/nptl/pthread_setaffinity.c`
- **Purpose:** `pthread_setaffinity_np` implementation (+ old ABI adapter).
- **Important symbols/config:** Calls `sched_setaffinity` syscall on target thread `tid`; legacy GLIBC_2.3.3 wrapper assumes 1024-bit mask (128 bytes).
- **Dependencies/integration:** Uses `struct pthread` descriptor, raw syscall helpers, symbol compat.
- **Risks/study notes:** Old ABI path may silently truncate larger modern masks.

### FILE: `sources/base-system/glibc/nptl/pthread_setattr_default_np.c`
- **Purpose:** Set process-wide default attributes used by `pthread_create`.
- **Important symbols/config:** Validates scheduling policy/priority/stacksize/stackaddr; copies attr; locks `__default_pthread_attr_lock`; preserves prior stacksize when incoming size is `0`; includes `__default_pthread_attr_freeres`.
- **Dependencies/integration:** Works with internal attr copy/destroy helpers and global default attr object.
- **Risks/study notes:** Global mutable process state; lock correctness and ownership-transfer comments are important.

### FILE: `sources/base-system/glibc/nptl/pthread_setcancelstate.c`
- **Purpose:** Set thread cancellation enable/disable state.
- **Important symbols/config:** Mutates `self->cancelhandling` with CAS on `CANCELSTATE_BITMASK`; returns prior state; triggers `__do_cancel` if now async-cancelable and pending.
- **Dependencies/integration:** TLS thread struct + cancellation machinery.
- **Risks/study notes:** Bitfield transitions are synchronization-sensitive; invalid input returns `EINVAL`.

### FILE: `sources/base-system/glibc/nptl/pthread_setcanceltype.c`
- **Purpose:** Set deferred vs asynchronous cancellation type.
- **Important symbols/config:** CAS on `CANCELTYPE_BITMASK`; returns old type; if async + pending cancel then sets result and calls `__do_cancel`.
- **Dependencies/integration:** Same cancellation core as setcancelstate.
- **Risks/study notes:** Async cancellation edge paths are high-risk for cleanup/exception semantics.

### FILE: `sources/base-system/glibc/nptl/pthread_setconcurrency.c`
- **Purpose:** Implement legacy `pthread_setconcurrency`.
- **Important symbols/config:** Global `__concurrency_level`; rejects negative with `EINVAL`.
- **Dependencies/integration:** Companion to `pthread_getconcurrency`.
- **Risks/study notes:** Mostly advisory/no-op on Linux; comment notes ports may require more behavior.

### FILE: `sources/base-system/glibc/nptl/pthread_setname.c`
- **Purpose:** Set thread name (`pthread_setname_np`).
- **Important symbols/config:** Enforces `<16` bytes (`TASK_COMM_LEN`); self-thread path uses `prctl(PR_SET_NAME)`; remote thread path writes `/proc/self/task/<tid>/comm` via nocancel I/O.
- **Dependencies/integration:** Procfs, prctl, pthread descriptor `tid`.
- **Risks/study notes:** Race if target thread exits; procfs path I/O partial-write handled as `EIO`.

### FILE: `sources/base-system/glibc/nptl/pthread_setschedparam.c`
- **Purpose:** Set scheduling policy+param for a thread.
- **Important symbols/config:** Validates descriptor; locks `pd->lock`; adjusts for priority-protect ceiling (`tpp->priomax`); calls `__sched_setscheduler`; mirrors state to descriptor flags.
- **Dependencies/integration:** Interacts with TPP (`tpp.c`) and kernel scheduler APIs.
- **Risks/study notes:** Requires careful lock discipline around descriptor and scheduler metadata consistency.

### FILE: `sources/base-system/glibc/nptl/pthread_setschedprio.c`
- **Purpose:** Set only thread scheduling priority.
- **Important symbols/config:** Similar locking/TPP adjustment as setschedparam; calls `__sched_setparam`; updates `pd->schedparam` and flags.
- **Dependencies/integration:** Scheduler syscall wrappers; symbol versioning.
- **Risks/study notes:** Duplicate include of `<sched.h>` is harmless but indicates minor hygiene issue.

### FILE: `sources/base-system/glibc/nptl/pthread_setspecific.c`
- **Purpose:** Thread-specific data setter.
- **Important symbols/config:** Validates key via `__pthread_keys[key].seq`; fast path for first-level block; lazy alloc for 2nd-level blocks; stores `(seq,data)` to detect stale keys.
- **Dependencies/integration:** Per-thread TLS key tables and global key registry.
- **Risks/study notes:** Allocation failure returns `ENOMEM`; stale-key protection relies on sequence correctness.

### FILE: `sources/base-system/glibc/nptl/pthread_sigmask.c`
- **Purpose:** `pthread_sigmask` wrapper over `rt_sigprocmask`.
- **Important symbols/config:** Ensures internal signals (`SIGCANCEL`, `SIGSETXID`) are not blocked by clearing them from requested mask.
- **Dependencies/integration:** NPTL signal protocol invariants.
- **Risks/study notes:** Internal-signal filtering is critical; direct syscall return mapped to errno.

### FILE: `sources/base-system/glibc/nptl/pthread_sigqueue.c`
- **Purpose:** Queue signal to specific thread (`pthread_sigqueue`).
- **Important symbols/config:** Uses `rt_tgsigqueueinfo` if available; validates `tid`; forbids internal signals (`SIGCANCEL/SIGTIMER/SIGSETXID`); constructs `siginfo_t`.
- **Dependencies/integration:** Depends on kernel syscall availability and thread descriptor lifetime.
- **Risks/study notes:** Returns `ENOSYS` on unsupported kernels; exit-race handled by local `tid` snapshot.

### FILE: `sources/base-system/glibc/nptl/pthread_spin_destroy.c`
- **Purpose:** Destroy spinlock.
- **Important symbols/config:** No-op returns `0`.
- **Dependencies/integration:** ABI function only.
- **Risks/study notes:** No ownership checks.

### FILE: `sources/base-system/glibc/nptl/pthread_spin_init.c`
- **Purpose:** Initialize spinlock.
- **Important symbols/config:** `atomic_store_relaxed(lock, 0)`; ignores `pshared` in generic implementation.
- **Dependencies/integration:** Used by spin lock/unlock routines.
- **Risks/study notes:** Process-shared semantics may be target-specific outside this generic file.

### FILE: `sources/base-system/glibc/nptl/pthread_spin_lock.c`
- **Purpose:** Blocking spinlock acquire.
- **Important symbols/config:** Fast `atomic_exchange_acquire`; contended path uses relaxed polling + `atomic_spin_nop` then CAS-acquire.
- **Dependencies/integration:** Pairs with release store in unlock.
- **Risks/study notes:** Busy-wait/backoff TODO; performance sensitive under contention.

### FILE: `sources/base-system/glibc/nptl/pthread_spin_trylock.c`
- **Purpose:** Non-blocking spinlock acquire.
- **Important symbols/config:** `atomic_exchange_acquire`; returns `EBUSY` if already set.
- **Dependencies/integration:** Simple companion to spin_lock/unlock.
- **Risks/study notes:** No fairness guarantees.

### FILE: `sources/base-system/glibc/nptl/pthread_spin_unlock.c`
- **Purpose:** Release spinlock.
- **Important symbols/config:** `atomic_store_release(lock, 0)`.
- **Dependencies/integration:** Synchronizes with acquire operations in lock/trylock.
- **Risks/study notes:** Minimal but memory-order pairing is essential.

### FILE: `sources/base-system/glibc/nptl/pthread_testcancel.c`
- **Purpose:** Explicit cancellation test point.
- **Important symbols/config:** Reads `cancelhandling`; if enabled+pending, calls `__do_cancel(PTHREAD_CANCELED)`.
- **Dependencies/integration:** Used by cancellation points (e.g., sem_wait).
- **Risks/study notes:** Core to standards compliance for mandatory cancellation points.

### FILE: `sources/base-system/glibc/nptl/pthread_timedjoin.c`
- **Purpose:** Timed join (`pthread_timedjoin_np`) implementation.
- **Important symbols/config:** Routes to `__pthread_clockjoin_ex(..., CLOCK_REALTIME, abstime, true)`; time64/legacy adapters.
- **Dependencies/integration:** Shares join core with other join variants.
- **Risks/study notes:** Mostly ABI/time-conversion surface.

### FILE: `sources/base-system/glibc/nptl/pthread_tryjoin.c`
- **Purpose:** Non-blocking join attempt.
- **Important symbols/config:** Reads `pd->joinstate` with acquire; returns `EBUSY` unless `THREAD_STATE_EXITED`; then calls `__pthread_clockjoin_ex(..., false)`.
- **Dependencies/integration:** Relies on joinstate transitions from thread exit path.
- **Risks/study notes:** Explicitly designed to avoid becoming cancellation entrypoint.

### FILE: `sources/base-system/glibc/nptl/pthread_yield.c`
- **Purpose:** Compatibility `pthread_yield` symbol.
- **Important symbols/config:** Calls `__sched_yield`; built only under old libpthread compat condition.
- **Dependencies/integration:** Legacy ABI preservation.
- **Risks/study notes:** Deprecated API retained for binary compatibility.

### FILE: `sources/base-system/glibc/nptl/sem_clockwait.c`
- **Purpose:** Semaphore wait with selectable clock and timeout.
- **Important symbols/config:** Validates `clockid` and nanoseconds; tries `__new_sem_wait_fast`, else `__new_sem_wait_slow64`.
- **Dependencies/integration:** Includes `sem_waitcommon.c`; time64 symbol adapters.
- **Risks/study notes:** Returns `-1` with errno; strict input validation even when operation may not block.

### FILE: `sources/base-system/glibc/nptl/sem_destroy.c`
- **Purpose:** Semaphore destroy.
- **Important symbols/config:** `__new_sem_destroy` is no-op; compat aliases for old ABIs.
- **Dependencies/integration:** New/old semaphore ABI layers.
- **Risks/study notes:** No runtime use-check enforcement.

### FILE: `sources/base-system/glibc/nptl/sem_getvalue.c`
- **Purpose:** Read semaphore value.
- **Important symbols/config:** Reads from `new_sem` fields with relaxed atomics (64-bit `data` or shifted `value`); old ABI path reads plain field.
- **Dependencies/integration:** Tied to dual layout (`USE_64B_ATOMICS_ON_SEM_T`).
- **Risks/study notes:** Comment flags potential POSIX linearizability concern (known follow-up area).

### FILE: `sources/base-system/glibc/nptl/sem_init.c`
- **Purpose:** Initialize unnamed semaphore.
- **Important symbols/config:** Validates `value<=SEM_VALUE_MAX`; initializes `new_sem` fields and futex private/shared flag; old ABI cannot store `pshared`.
- **Dependencies/integration:** Internal semaphore representation in `semaphoreP.h`.
- **Risks/study notes:** Old ABI always behaves as shared; could affect performance/semantics expectations.

### FILE: `sources/base-system/glibc/nptl/sem_post.c`
- **Purpose:** Increment semaphore and possibly wake waiter.
- **Important symbols/config:** CAS loop increments token with release semantics; overflow -> `EOVERFLOW`; wakes one waiter if waiter-count/bit indicates presence.
- **Dependencies/integration:** Works with wait algorithm in `sem_waitcommon.c`; has old ABI implementation.
- **Risks/study notes:** Scalability TODO suggests possible fetch_add optimization; wake heuristic relies on correct waiter metadata.

### FILE: `sources/base-system/glibc/nptl/sem_timedwait.c`
- **Purpose:** Timed semaphore wait (`CLOCK_REALTIME`).
- **Important symbols/config:** Validates nanoseconds; mandatory `__pthread_testcancel`; fast/slow wait paths; time64 adapter.
- **Dependencies/integration:** Uses `sem_waitcommon.c`.
- **Risks/study notes:** Cancellation-point behavior is intentional and standards-driven.

### FILE: `sources/base-system/glibc/nptl/sem_wait.c`
- **Purpose:** Untimed semaphore wait + trywait implementations.
- **Important symbols/config:** `__new_sem_wait` checks cancellation before fast path; `__new_sem_trywait` demands definitive non-spurious result; old ABI fallbacks included.
- **Dependencies/integration:** Shared slow/fast logic in `sem_waitcommon.c`.
- **Risks/study notes:** Correct cancellation-point semantics and non-spurious trywait behavior are key.

### FILE: `sources/base-system/glibc/nptl/sem_waitcommon.c`
- **Purpose:** Shared semaphore wait algorithm (fast CAS acquire + futex slow path), including 64-bit and 32-bit atomic layouts.
- **Important symbols/config:** Token + waiter accounting (`SEM_VALUE_MASK`, `SEM_NWAITERS_SHIFT/MASK`), cleanup handler, futex wait helper, speculative waiter-bit repair logic for 32-bit case.
- **Dependencies/integration:** Central dependency for `sem_wait`, `sem_timedwait`, `sem_clockwait`, `sem_trywait`, and `sem_post`.
- **Risks/study notes:** Complex destruction-safety and memory-order proofs; 32-bit path especially subtle due to split fields/speculative bit clearing.

### FILE: `sources/base-system/glibc/nptl/semaphoreP.h`
- **Purpose:** Internal semaphore definitions and prototypes.
- **Important symbols/config:** `__new_sem_open_init`, `SEM_SHM_PREFIX`, new/old function prototypes, time64 aliases.
- **Dependencies/integration:** Shared include for semaphore implementation files.
- **Risks/study notes:** Layout/macros must stay aligned with assembly/ABI assumptions.

### FILE: `sources/base-system/glibc/nptl/shlib-versions`
- **Purpose:** Shared-library version map fragment.
- **Important symbols/config:** `libpthread=0`.
- **Dependencies/integration:** Build/versioning machinery.
- **Risks/study notes:** Tiny file but ABI-impactful if changed.

### FILE: `sources/base-system/glibc/nptl/test-cond-printers.c`
- **Purpose:** GDB pretty-printer helper binary for `pthread_cond_t`.
- **Important symbols/config:** Exercises init/destroy and labeled comment anchors for debugger breakpoints.
- **Dependencies/integration:** Paired with Python printer test.
- **Risks/study notes:** Test harness only; designed for deterministic stepping.

### FILE: `sources/base-system/glibc/nptl/test-cond-printers.py`
- **Purpose:** Automated GDB validation for condvar printer output.
- **Important symbols/config:** `init_test`, break at comment markers, asserts `"Threads known to still execute a wait function": "0"`.
- **Dependencies/integration:** Uses `test_printers_common`.
- **Risks/study notes:** Susceptible to source-line drift.

### FILE: `sources/base-system/glibc/nptl/test-condattr-printers.c`
- **Purpose:** Helper C binary to exercise condvar/condattr state changes.
- **Important symbols/config:** Tests `setclock` and `setpshared` transitions via reinit.
- **Dependencies/integration:** Driven by corresponding Python GDB script.
- **Risks/study notes:** Uses explicit comments as breakpoint anchors.

### FILE: `sources/base-system/glibc/nptl/test-condattr-printers.py`
- **Purpose:** GDB pretty-printer checks for `pthread_cond_t` and `pthread_condattr_t`.
- **Important symbols/config:** Verifies `"Clock ID"` and `"Shared"` fields across transitions.
- **Dependencies/integration:** Requires debug symbol `struct pthread_condattr`.
- **Risks/study notes:** Marks unsupported via `DebugError`.

### FILE: `sources/base-system/glibc/nptl/test-mutex-printers.c`
- **Purpose:** Helper program covering mutex printer states (destroyed, non-robust, robust, recursive).
- **Important symbols/config:** Creates thread to die while holding robust mutex; tests recursive lock counts.
- **Dependencies/integration:** Used by Python script to inspect runtime mutex metadata.
- **Risks/study notes:** Robust-state sequencing is timing-sensitive but controlled.

### FILE: `sources/base-system/glibc/nptl/test-mutex-printers.py`
- **Purpose:** GDB assertions for mutex pretty-printer output.
- **Important symbols/config:** Checks status/owner/robust state and recursive acquisition counts; thread scheduling lock control.
- **Dependencies/integration:** Uses helper APIs for thread switching and breakpoints.
- **Risks/study notes:** Strong coupling to exact execution points and LWP visibility.

### FILE: `sources/base-system/glibc/nptl/test-mutexattr-printers.c`
- **Purpose:** Helper for mutex + mutexattr pretty-printer attribute transitions.
- **Important symbols/config:** Exercises type, robust, pshared, protocol, prioceiling.
- **Dependencies/integration:** Paired with Python validator.
- **Risks/study notes:** Ensures printer reflects runtime object, not just attr object.

### FILE: `sources/base-system/glibc/nptl/test-mutexattr-printers.py`
- **Purpose:** GDB checks for mutex/mutexattr printers.
- **Important symbols/config:** Validates displayed type/robust/shared/protocol/priority ceiling after each mutation.
- **Dependencies/integration:** Depends on debug symbol `struct pthread_mutexattr`.
- **Risks/study notes:** Breakpoint/comment synchronization needed.

### FILE: `sources/base-system/glibc/nptl/test-rwlock-printers.c`
- **Purpose:** Helper binary for rwlock pretty-printer states.
- **Important symbols/config:** Exercises recursive reader acquisition counts and writer acquisition.
- **Dependencies/integration:** Used by Python printer test.
- **Risks/study notes:** Simple deterministic state transitions.

### FILE: `sources/base-system/glibc/nptl/test-rwlock-printers.py`
- **Purpose:** GDB validation of rwlock printer fields.
- **Important symbols/config:** Checks status, reader count progression, writer ID.
- **Dependencies/integration:** Uses current LWP ID for expected writer display.
- **Risks/study notes:** Relies on exact stepping points.

### FILE: `sources/base-system/glibc/nptl/test-rwlockattr-printers.c`
- **Purpose:** Helper binary to mutate rwlockattr and reinit rwlock.
- **Important symbols/config:** Tests preference kind variants and pshared toggles.
- **Dependencies/integration:** For RWLock/RWLockAttributes printer tests.
- **Risks/study notes:** Straight-line harness.

### FILE: `sources/base-system/glibc/nptl/test-rwlockattr-printers.py`
- **Purpose:** GDB checks for rwlock/rwlockattr printers.
- **Important symbols/config:** Verifies `Prefers` and `Shared` text outputs over transitions.
- **Dependencies/integration:** Requires `struct pthread_rwlockattr` debug symbol.
- **Risks/study notes:** Similar line-anchor fragility as other printer tests.

### FILE: `sources/base-system/glibc/nptl/thrd_current.c`
- **Purpose:** C11 `thrd_current`.
- **Important symbols/config:** Returns `THREAD_SELF` cast to `thrd_t`.
- **Dependencies/integration:** Thin bridge from C11 threads API to NPTL internals.
- **Risks/study notes:** Same identity assumptions as `pthread_self`.

### FILE: `sources/base-system/glibc/nptl/thrd_yield.c`
- **Purpose:** C11 `thrd_yield`.
- **Important symbols/config:** Issues `sched_yield` syscall.
- **Dependencies/integration:** C11 API shim over kernel scheduler yield.
- **Risks/study notes:** Return value ignored per C11 void signature.

### FILE: `sources/base-system/glibc/nptl/tpp.c`
- **Purpose:** Thread Priority Protect support (priority-ceiling bookkeeping and scheduler adjustment).
- **Important symbols/config:** Lazy init of FIFO min/max prio (`__sched_fifo_*`), per-thread `priority_protection_data` (`priomap`, `priomax`), `__pthread_tpp_change_priority`, `__pthread_current_priority`.
- **Dependencies/integration:** Interacts with mutex protocol `PTHREAD_PRIO_PROTECT`, thread descriptor lock, scheduler syscalls.
- **Risks/study notes:** Complex state updates under lock; relaxed-init trick is intentional but subtle; allocation/overflow (`EAGAIN`, `ENOMEM`) paths matter.

### FILE: `sources/base-system/glibc/nptl/tst-attr2.c`
- **Purpose:** Broad pthread attribute API behavioral test.
- **Important symbols/config:** Validates defaults and set/get round-trips for detachstate/guardsize/inheritsched/schedpolicy/scope; checks invalid stack sizes.
- **Dependencies/integration:** Uses `test-skeleton.c`.
- **Risks/study notes:** Some checks allow multiple defaults (historic portability ambiguity).

### FILE: `sources/base-system/glibc/nptl/tst-attr3.c`
- **Purpose:** `pthread_getattr_np` correctness test on main and created threads.
- **Important symbols/config:** Compares retrieved attrs against expected/current runtime (stack range, guardsize, scope, inheritsched, affinity).
- **Dependencies/integration:** Uses support framework, diagnostics for GCC aliasing warning suppression.
- **Risks/study notes:** Affinity checks are conditional (`ENOSYS` tolerant).

### FILE: `sources/base-system/glibc/nptl/tst-attr4.c`
- **Purpose:** Validate initial pthread attribute defaults (newer focused test).
- **Important symbols/config:** Verifies stacksize range and sched priority within policy min/max.
- **Dependencies/integration:** `support/xthread.h` wrappers and test-driver.
- **Risks/study notes:** Avoids over-specifying exact defaults; checks sanity bounds.

### FILE: `sources/base-system/glibc/nptl/tst-audit-threads-mod1.c`
- **Purpose:** LD_AUDIT module for concurrent lazy-binding stress test.
- **Important symbols/config:** `la_objopen`, `la_symbind*`; asserts monotonic `retNumN` resolution order.
- **Dependencies/integration:** Loaded by `tst-audit-threads` runtime.
- **Risks/study notes:** Uses `atoi`/assert-based checks; failures indicate loader/audit binding races.

### FILE: `sources/base-system/glibc/nptl/tst-audit-threads-mod2.c`
- **Purpose:** Shared library exporting thousands of `retNumN` symbols.
- **Important symbols/config:** Macro-driven function generation via `tst-audit-threads.h`.
- **Dependencies/integration:** Target of audit/lazy PLT resolution stress.
- **Risks/study notes:** Build-time symbol volume is intentional stressor.

### FILE: `sources/base-system/glibc/nptl/tst-audit-threads.c`
- **Purpose:** Multi-threaded LD_AUDIT lazy binding stress test.
- **Important symbols/config:** One thread per CPU (min 2), barrier synchronization each call, invokes huge symbol set.
- **Dependencies/integration:** Works with mod1+mod2 and dynamic loader audit path.
- **Risks/study notes:** Concurrency test for `_dl_runtime_profile/_dl_profile_fixup` correctness.

### FILE: `sources/base-system/glibc/nptl/tst-audit-threads.h`
- **Purpose:** Macro metaprogramming helper generating declarations/definitions/calls of thousands of `retNumN` functions.
- **Important symbols/config:** `FUNC10/100/1000/7000` expansion, mode toggles (`externnum`, `definenum`, `callnum`).
- **Dependencies/integration:** Included by both test and shared objects.
- **Risks/study notes:** Large macro expansion can obscure debugging, but central to stress magnitude.

### FILE: `sources/base-system/glibc/nptl/tst-barrier5.c`
- **Purpose:** Barrier reset-mechanism stress test near `BARRIER_IN_THRESHOLD`.
- **Important symbols/config:** Repeated rounds, serial-thread reinit, manual internal counter manipulation (`in/out=START`).
- **Dependencies/integration:** Uses internal barrier layout (`internaltypes.h`).
- **Risks/study notes:** Intentionally white-boxes internal fields; good canary for wrap/reset bugs.

### FILE: `sources/base-system/glibc/nptl/tst-cancel17.c`
- **Purpose:** Cancellation behavior test around `aio_suspend` (timed/untimed, early/in-time cancel).
- **Important symbols/config:** Barrier coordination, cleanup handler call-count checks, status `PTHREAD_CANCELED`, AIO read/write scenarios.
- **Dependencies/integration:** Exercises cancellation and AIO interaction paths.
- **Risks/study notes:** Includes explicit safeguard for pending AIO completion to avoid stack corruption.

### FILE: `sources/base-system/glibc/nptl/tst-cancel24-static.cc`
- **Purpose:** Static-build variant wrapper.
- **Important symbols/config:** Includes `tst-cancel24.cc`.
- **Dependencies/integration:** Build-system variant.
- **Risks/study notes:** No standalone logic.

### FILE: `sources/base-system/glibc/nptl/tst-cancel24.cc`
- **Purpose:** C++ cancellation unwinding test (destructor + catch path must run).
- **Important symbols/config:** Thread blocks on `sem_wait`, cancellation expected to trigger exception-like unwinding; validates `destr_called` and `except_caught`.
- **Dependencies/integration:** pthread cancellation with C++ EH support.
- **Risks/study notes:** Ensures language-runtime interop correctness under cancel.

### FILE: `sources/base-system/glibc/nptl/tst-cancel31.c`
- **Purpose:** Regression test for cancellation/syscall side-effects visibility (resource leak race).
- **Important symbols/config:** Repeated open/cancel race on FIFO; descriptor tracking via support library.
- **Dependencies/integration:** Validates behavior after kernel-return-before-userspace-store window.
- **Risks/study notes:** Race-based stress; deterministic seed but still timing-sensitive by design.

### FILE: `sources/base-system/glibc/nptl/tst-cancel33.c`
- **Purpose:** Ensure `pthread_create` is not acting as cancellation entrypoint on failure path (BZ 33715).
- **Important symbols/config:** Invalid affinity attr forces `EINVAL`; parent cancels worker and expects normal return (`NULL`) not canceled.
- **Dependencies/integration:** Uses support `xthread` wrappers and barriers.
- **Risks/study notes:** Guards cancellation semantics for failed create.

### FILE: `sources/base-system/glibc/nptl/tst-cancel34.c`
- **Purpose:** Ensure join-family functions are cancellation points even when target already dead (BZ 33717).
- **Important symbols/config:** Tests `pthread_join`, `pthread_timedjoin_np`, `pthread_clockjoin_np` via common routine and barriers.
- **Dependencies/integration:** Uses thread-state observation support.
- **Risks/study notes:** Subtle sequencing to issue cancellation after target death but before join call.

### FILE: `sources/base-system/glibc/nptl/tst-cancel4_1.c`
- **Purpose:** Cancellation test for blocking `sendmmsg`.
- **Important symbols/config:** AF_UNIX datagram socket setup, barrier orchestration, cleanup handler through shared cancel-test framework.
- **Dependencies/integration:** Uses `tst-cancel4-common.*` harness.
- **Risks/study notes:** Notes limited portability for forcing `sendmmsg` blocking.

### FILE: `sources/base-system/glibc/nptl/tst-cancel4_2-time64.c`
- **Purpose:** Time64 build variant wrapper for `tst-cancel4_2.c`.
- **Important symbols/config:** Single include.
- **Dependencies/integration:** Build-time coverage for time64 configuration.
- **Risks/study notes:** No independent behavior.

### FILE: `sources/base-system/glibc/nptl/tst-cancel4_2.c`
- **Purpose:** Cancellation test for blocking `recvmmsg`.
- **Important symbols/config:** Socket setup, optional second barrier path, cleanup around blocking call.
- **Dependencies/integration:** Shares `tst-cancel4-common` harness.
- **Risks/study notes:** Handles `ENOSYS` as unsupported.

### FILE: `sources/base-system/glibc/nptl/tst-cancel7.c`
- **Purpose:** Cancellation cleanup/child-process interaction stress using semaphore + file lock protocol.
- **Important symbols/config:** Spawns helper via `system`, coordinates via shared `sem_t` mmap and pidfile lock checks, robust cleanup kills leftover child.
- **Dependencies/integration:** Uses support test-driver cmdline hooks.
- **Risks/study notes:** Multi-process + cancellation complexity; cleanup robustness is central.

### FILE: `sources/base-system/glibc/nptl/tst-cancelx17.c`
- **Purpose:** Variant wrapper.
- **Important symbols/config:** Includes `tst-cancel17.c`.
- **Dependencies/integration:** Alternate build flavor.
- **Risks/study notes:** No standalone logic.

### FILE: `sources/base-system/glibc/nptl/tst-cancelx7.c`
- **Purpose:** Variant wrapper.
- **Important symbols/config:** Includes `tst-cancel7.c`.
- **Dependencies/integration:** Alternate build flavor.
- **Risks/study notes:** No standalone logic.

### FILE: `sources/base-system/glibc/nptl/tst-cleanup4.c`
- **Purpose:** Test cleanup handler execution ordering across mixed modern and legacy LinuxThreads cleanup push/pop APIs.
- **Important symbols/config:** Multiple nested call graphs, cancellation during blocked read, expected arithmetic on global accumulator.
- **Dependencies/integration:** Linked with `tst-cleanup4aux.c`; uses compat symbol references to old cleanup functions.
- **Risks/study notes:** Good coverage of unwinding interop across legacy ABI paths.

### FILE: `sources/base-system/glibc/nptl/tst-cleanup4aux.c`
- **Purpose:** Auxiliary functions (built without exceptions) for cleanup4 mixed-stack testing.
- **Important symbols/config:** Additional nested functions using both legacy and modern cleanup APIs.
- **Dependencies/integration:** Called by `tst-cleanup4.c`.
- **Risks/study notes:** Ensures unwind works across translation units/compile modes.

### FILE: `sources/base-system/glibc/nptl/tst-cleanup5.c`
- **Purpose:** Verify cancellation state/type observed during cleanup/exit paths (new regression test).
- **Important symbols/config:** Tests deferred and async types through cancellation, `pthread_testcancel`, and `pthread_exit`; cleanup handler probes `pthread_setcancelstate/type`.
- **Dependencies/integration:** Uses support test framework and barriers.
- **Risks/study notes:** Intentionally touches POSIX “undefined during cleanup” area but validates glibc-safe behavior.

### FILE: `sources/base-system/glibc/nptl/tst-cleanupx4.c`
- **Purpose:** Variant wrapper.
- **Important symbols/config:** Includes `tst-cleanup4.c`.
- **Dependencies/integration:** Alternate build/test flavor.
- **Risks/study notes:** No standalone logic.

