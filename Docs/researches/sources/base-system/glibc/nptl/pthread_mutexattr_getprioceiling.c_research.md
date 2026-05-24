# Research: sources/base-system/glibc/nptl/pthread_mutexattr_getprioceiling.c

Source group: `group-002478-558719b0e30c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/nptl/pthread_cond_broadcast.c`
- **Purpose:** Implements `pthread_cond_broadcast` using NPTL’s two-group condvar algorithm.
- **Important symbols/config:** `___pthread_cond_broadcast`, `__wrefs` waiter ref/flags, `__g_size[]`, `__g_signals[]`, `__condvar_switch_g1`.
- **Dependencies:** `pthread_cond_common.c`, futex ops, atomics, symbol versioning.
- **Integration role:** Complements `signal`/`wait`; drains current G1, optionally switches G2→G1, wakes all eligible waiters.
- **Risks / study notes:** Wake calls are conservatively broad (`INT_MAX`, TODOs on “wake only if futex waiters”); correctness relies on lock + group metadata consistency.

## `sources/base-system/glibc/nptl/pthread_cond_common.c`
- **Purpose:** Shared internals for condvar wait/signal/broadcast/destroy.
- **Important symbols/config:** `__PTHREAD_COND_MAX_GROUP_SIZE`, `__condvar_*` helpers, internal lock packed in `__g1_orig_size` low bits, `__condvar_switch_g1`.
- **Dependencies:** atomics (including wide counters), futex internals, `pthread_cond_t` layout.
- **Integration role:** Central algorithmic substrate; all condvar entrypoints include this C file for inline/static helpers.
- **Risks / study notes:** Subtle mixed-width atomic path for non-64-bit atomics; lock bit packing and unsigned-overflow semantics are high-fragility areas.

## `sources/base-system/glibc/nptl/pthread_cond_destroy.c`
- **Purpose:** Implements `pthread_cond_destroy`.
- **Important symbols/config:** sets wake-request flag in `__wrefs` (bit 2), waits for waiter refs (`wrefs >> 3`) to drain.
- **Dependencies:** `pthread_cond_common.c` (`__condvar_get_private`), futex wait, atomics.
- **Integration role:** Synchronizes destruction with last waiter confirmation (`__condvar_confirm_wakeup` in wait path).
- **Risks / study notes:** Assumes caller obeys POSIX preconditions (no active waiters/signals logically pending); otherwise behavior is outside guaranteed contract.

## `sources/base-system/glibc/nptl/pthread_cond_init.c`
- **Purpose:** Initializes condvar object and embeds attributes.
- **Important symbols/config:** zero-init object; sets `__PTHREAD_COND_SHARED_MASK` and `__PTHREAD_COND_CLOCK_MONOTONIC_MASK` into `__wrefs`.
- **Dependencies:** `pthread_condattr` internal `value` bit layout, probes/versioning.
- **Integration role:** Defines runtime mode used later by wait/signal/destroy (private/shared, clock source).
- **Risks / study notes:** Hard-coupled to attr bit encoding; comments warn pretty-printer updates needed if representation changes.

## `sources/base-system/glibc/nptl/pthread_cond_signal.c`
- **Purpose:** Implements `pthread_cond_signal`.
- **Important symbols/config:** relaxed sampling of `__wrefs`/`__wseq`, group selection (`g1`), `__condvar_switch_g1`, single futex wake.
- **Dependencies:** `pthread_cond_common.c`, futex, atomics.
- **Integration role:** Sends one logical signal to eligible waiters while preserving total-order guarantees described in wait code.
- **Risks / study notes:** Deliberately allows spurious wake implications; correctness depends on external mutex ordering, not strong MO in signal path.

## `sources/base-system/glibc/nptl/pthread_cond_wait.c`
- **Purpose:** Core condvar wait/timedwait/clockwait implementation.
- **Important symbols/config:** `__pthread_cond_wait_common`, waiter sequence (`__wseq`), cleanup handlers, cancellation path, replacement-signal logic.
- **Dependencies:** condvar common helpers, futex wait (cancelable/non-cancelable), mutex unlock/relock internals.
- **Integration role:** Defines semantics and memory-order rationale for entire condvar subsystem.
- **Risks / study notes:** High-complexity cancellation/timeouts; explicit FIXME about possible consumed wake under cancellation workaround; several non-POSIX edge-error caveats documented.

## `sources/base-system/glibc/nptl/pthread_condattr_destroy.c`
- **Purpose:** `pthread_condattr_destroy` no-op.
- **Important symbols/config:** returns `0`.
- **Dependencies:** internal attr type.
- **Integration role:** API completeness.
- **Risks / study notes:** None beyond ABI/version expectations.

## `sources/base-system/glibc/nptl/pthread_condattr_getclock.c`
- **Purpose:** Reads condattr clock id.
- **Important symbols/config:** extracts bits `[1..COND_CLOCK_BITS]` from `value`.
- **Dependencies:** shared compatibility symbol plumbing.
- **Integration role:** User-visible reflection of condvar clock attribute.
- **Risks / study notes:** Hard dependency on stable bitfield encoding.

## `sources/base-system/glibc/nptl/pthread_condattr_getpshared.c`
- **Purpose:** Reads process-shared flag from condattr.
- **Important symbols/config:** `value & 1` ↔ `PTHREAD_PROCESS_SHARED`.
- **Dependencies:** attr internal layout.
- **Integration role:** Exposes pshared setting.
- **Risks / study notes:** Encoding coupling with init/setpshared.

## `sources/base-system/glibc/nptl/pthread_condattr_init.c`
- **Purpose:** Initializes condattr defaults.
- **Important symbols/config:** default `CLOCK_REALTIME << 1`, pshared cleared.
- **Dependencies:** struct size assertions.
- **Integration role:** Baseline attribute for condvar init.
- **Risks / study notes:** Minimal; correctness tied to bit convention.

## `sources/base-system/glibc/nptl/pthread_condattr_setclock.c`
- **Purpose:** Sets condattr clock.
- **Important symbols/config:** only allows `CLOCK_REALTIME`/`CLOCK_MONOTONIC`; masks/stores bits.
- **Dependencies:** `COND_CLOCK_BITS`, asserts fit.
- **Integration role:** Input validation before condvar creation.
- **Risks / study notes:** Future clock expansion requires storage format change (explicit comment).

## `sources/base-system/glibc/nptl/pthread_condattr_setpshared.c`
- **Purpose:** Sets condattr process sharing.
- **Important symbols/config:** validates enum; stores in bit 0.
- **Dependencies:** attr layout, compatibility symbols.
- **Integration role:** Determines FUTEX_PRIVATE vs SHARED behavior later.
- **Risks / study notes:** Straightforward.

## `sources/base-system/glibc/nptl/pthread_create.c`
- **Purpose:** Main thread creation/startup/teardown engine.
- **Important symbols/config:** `__pthread_create_2_1`, `create_thread`, `start_thread`, `late_init`, PD ownership model, clone flags, signal masking, debugger events.
- **Dependencies:** stack allocator include, clone internals, TLS setup, rseq, robust-list, futex, scheduler syscalls, libthread_db hooks.
- **Integration role:** Central lifecycle coordinator from creation to final thread exit cleanup.
- **Risks / study notes:** Very concurrency-dense; PD ownership/state transitions are critical; multiple compatibility branches and failure paths deserve careful tracing.

## `sources/base-system/glibc/nptl/pthread_detach.c`
- **Purpose:** Implements `pthread_detach`.
- **Important symbols/config:** CAS on `joinstate`; handles already-detached and exiting cases.
- **Dependencies:** `__pthread_clockjoin_ex` for termination synchronization.
- **Integration role:** Transfers cleanup responsibility away from future joiner.
- **Risks / study notes:** Semantics around concurrent exit are subtle but explicitly documented.

## `sources/base-system/glibc/nptl/pthread_equal.c`
- **Purpose:** `pthread_equal` implementation.
- **Important symbols/config:** pointer/value equality of `pthread_t`.
- **Dependencies:** internal pthread typedef contract.
- **Integration role:** Trivial API wrapper.
- **Risks / study notes:** None.

## `sources/base-system/glibc/nptl/pthread_exit.c`
- **Purpose:** Implements `pthread_exit` via cancellation unwind path.
- **Important symbols/config:** checks unwinder availability in shared builds; calls `__do_cancel`.
- **Dependencies:** unwind linkage, cancellation runtime.
- **Integration role:** Standard thread termination entrypoint.
- **Risks / study notes:** Requires unwind shared object; fatal if missing.

## `sources/base-system/glibc/nptl/pthread_getaffinity.c`
- **Purpose:** Implements `pthread_getaffinity_np`.
- **Important symbols/config:** syscall `sched_getaffinity`, zeroes trailing buffer area.
- **Dependencies:** pthread descriptor (`tid`), syscall layer.
- **Integration role:** Exposes kernel CPU affinity for a thread.
- **Risks / study notes:** Kernel may return fewer bytes than caller buffer; code handles cleanup.

## `sources/base-system/glibc/nptl/pthread_getattr_default_np.c`
- **Purpose:** Returns process default pthread attributes.
- **Important symbols/config:** `__default_pthread_attr` under `__default_pthread_attr_lock`.
- **Dependencies:** attr copy helper, low-level lock.
- **Integration role:** Used by `pthread_create` when attrs omitted / C11 alias case.
- **Risks / study notes:** Locking correctness is simple and explicit.

## `sources/base-system/glibc/nptl/pthread_getattr_np.c`
- **Purpose:** Extracts live thread attributes into `pthread_attr_t`.
- **Important symbols/config:** copies sched fields/flags/guard/stack; special path for initial thread parses `/proc/self/maps`; dynamic cpuset probing.
- **Dependencies:** thread lock, affinity API, rlimit, procfs availability.
- **Integration role:** Introspection tool for runtime thread state.
- **Risks / study notes:** Procfs parsing and stack heuristics are platform-sensitive; can fail with `ENOENT`/`ENOMEM`/OS limits.

## `sources/base-system/glibc/nptl/pthread_getconcurrency.c`
- **Purpose:** Returns library concurrency hint.
- **Important symbols/config:** `__concurrency_level`.
- **Dependencies:** global variable from NPTL state.
- **Integration role:** Implements legacy POSIX hint API.
- **Risks / study notes:** Mostly advisory, often unused by modern schedulers.

## `sources/base-system/glibc/nptl/pthread_getcpuclockid.c`
- **Purpose:** Maps pthread handle to per-thread CPU clock id.
- **Important symbols/config:** descriptor validation + `make_thread_cpuclock(pd->tid, CPUCLOCK_SCHED)`.
- **Dependencies:** pthread descriptor validity helper, kernel cpuclock encoding.
- **Integration role:** bridge to `clock_gettime` on thread CPU clocks.
- **Risks / study notes:** Stale/invalid handles return `ESRCH`.

## `sources/base-system/glibc/nptl/pthread_getname.c`
- **Purpose:** Implements `pthread_getname_np`.
- **Important symbols/config:** requires `len >= 16` (`TASK_COMM_LEN`), self path via `prctl`, other threads via `/proc/self/task/<tid>/comm`.
- **Dependencies:** procfs, nocancel I/O wrappers.
- **Integration role:** Non-portable Linux thread naming API.
- **Risks / study notes:** ERANGE handling is strict; relies on procfs visibility for non-self threads.

## `sources/base-system/glibc/nptl/pthread_getschedparam.c`
- **Purpose:** Gets scheduling policy/params for thread.
- **Important symbols/config:** lazy-fetch into PD fields if flags unset; guarded by `pd->lock`.
- **Dependencies:** descriptor validation, scheduler syscalls.
- **Integration role:** read-side companion to setsched APIs and create-time inheritance.
- **Risks / study notes:** Returns `1` on syscall failures (historical oddity vs errno-style returns).

## `sources/base-system/glibc/nptl/pthread_getspecific.c`
- **Purpose:** Thread-specific data lookup.
- **Important symbols/config:** fast path first second-level block; key bounds; sequence validation against `__pthread_keys[key].seq`.
- **Dependencies:** TSD two-level storage and global key table.
- **Integration role:** Core TLS key-value retrieval path.
- **Risks / study notes:** Sequence mismatch nulls stale data to avoid key-reuse leakage.

## `sources/base-system/glibc/nptl/pthread_gettid_np.c`
- **Purpose:** Returns Linux TID for `pthread_t`.
- **Important symbols/config:** relaxed load of `pd->tid`; `<=0` => `-1`.
- **Dependencies:** pthread descriptor lifetime assumptions.
- **Integration role:** Lightweight non-portable bridge from pthread handle to kernel TID.
- **Risks / study notes:** No explicit validity check; caller can observe race with exiting thread.

## `sources/base-system/glibc/nptl/pthread_join.c`
- **Purpose:** Front wrapper for `pthread_join`.
- **Important symbols/config:** calls `__pthread_clockjoin_ex(..., cancel=true)`.
- **Dependencies:** join-common implementation.
- **Integration role:** standard join API surface.
- **Risks / study notes:** behavior delegated to common function.

## `sources/base-system/glibc/nptl/pthread_join_common.c`
- **Purpose:** Shared join/timedjoin/tryjoin wait logic.
- **Important symbols/config:** waits on `joinstate` futex until `THREAD_STATE_EXITED`, deadlock/self checks, detach check, optional cancellation, returns target `result`, frees TCB.
- **Dependencies:** futex timed waits, thread state constants, probes.
- **Integration role:** canonical join state machine.
- **Risks / study notes:** TCB free happens on successful join; stale handles after join are invalid by design.

## `sources/base-system/glibc/nptl/pthread_key_create.c`
- **Purpose:** Allocates pthread TSD key.
- **Important symbols/config:** scans `__pthread_keys`, uses seq-based `KEY_UNUSED/KEY_USABLE`, CAS claim, stores destructor.
- **Dependencies:** global key table + atomic CAS.
- **Integration role:** key lifecycle start for TSD subsystem.
- **Risks / study notes:** O(N) scan over max keys; failure returns `EAGAIN`.

## `sources/base-system/glibc/nptl/pthread_key_delete.c`
- **Purpose:** Deletes TSD key.
- **Important symbols/config:** key bounds check, seq CAS bump invalidates key.
- **Dependencies:** global key table.
- **Integration role:** key lifecycle termination.
- **Risks / study notes:** No destructor invocation on delete (POSIX semantics).

## `sources/base-system/glibc/nptl/pthread_keys.c`
- **Purpose:** Defines global key metadata array.
- **Important symbols/config:** `struct pthread_key_struct __pthread_keys[PTHREAD_KEYS_MAX]`.
- **Dependencies:** shared by key create/delete/getspecific/setspecific/destruct paths.
- **Integration role:** central registry for TSD keys and destructors.
- **Risks / study notes:** Global mutable contention point.

## `sources/base-system/glibc/nptl/pthread_kill.c`
- **Purpose:** Implements `pthread_kill` and internal variants.
- **Important symbols/config:** self fast path with `gettid`; non-self path blocks signals + `exit_lock`; `pd->exiting` handling; internal-signal filtering.
- **Dependencies:** tgkill syscall, signal mask helpers, pthread descriptor fields.
- **Integration role:** safe targeted signal delivery respecting thread exit races.
- **Risks / study notes:** Compatibility variant returns `ESRCH` in no-TID case; modern path suppresses misleading errors.

## `sources/base-system/glibc/nptl/pthread_kill_other_threads.c`
- **Purpose:** Legacy compatibility stub for removed functionality.
- **Important symbols/config:** empty `__pthread_kill_other_threads_np`.
- **Dependencies:** only old symbol-compat gating.
- **Integration role:** ABI preservation for ancient binaries.
- **Risks / study notes:** Intentionally no-op.

## `sources/base-system/glibc/nptl/pthread_mutex_cond_lock.c`
- **Purpose:** Special mutex lock variant for condvar re-lock path.
- **Important symbols/config:** macro overrides (`NO_INCR`, `LLL_ROBUST_MUTEX_LOCK_MODIFIER=FUTEX_WAITERS`) then includes `pthread_mutex_lock.c`.
- **Dependencies:** shared lock implementation via include-time specialization.
- **Integration role:** ensures condvar-related locking preserves futex waiter semantics and user-count behavior.
- **Risks / study notes:** Macro-based code generation is powerful but brittle for maintenance.

## `sources/base-system/glibc/nptl/pthread_mutex_conf.c`
- **Purpose:** Initializes pthread-related tunables.
- **Important symbols/config:** `__mutex_aconf.spin_count`, stack cache size, stack hugetlb callbacks via `TUNABLE_GET`.
- **Dependencies:** glibc tunables framework, nptl stack globals.
- **Integration role:** runtime perf/config knobs for mutex spinning and stack management.
- **Risks / study notes:** Mis-tuned values can hurt latency or memory use.

## `sources/base-system/glibc/nptl/pthread_mutex_consistent.c`
- **Purpose:** Implements robust mutex recovery (`pthread_mutex_consistent`).
- **Important symbols/config:** requires robust kind + owner `PTHREAD_MUTEX_INCONSISTENT`; sets owner to caller tid.
- **Dependencies:** robust mutex state bits, thread-local tid.
- **Integration role:** transitions recovered robust mutex back to consistent state.
- **Risks / study notes:** Wrong state returns `EINVAL`; caller must follow robust protocol carefully.

## `sources/base-system/glibc/nptl/pthread_mutex_destroy.c`
- **Purpose:** Destroys mutex.
- **Important symbols/config:** rejects busy non-robust mutex (`__nusers != 0`); stores invalid `__kind = -1`.
- **Dependencies:** mutex internal layout and robust-kind semantics.
- **Integration role:** lifecycle teardown + poison marker.
- **Risks / study notes:** Post-destroy use is UB; relaxed MO is intentional.

## `sources/base-system/glibc/nptl/pthread_mutex_getprioceiling.c`
- **Purpose:** Reads runtime mutex priority ceiling.
- **Important symbols/config:** validates PRIO_PROTECT kind; extracts ceiling bits from `__lock`.
- **Dependencies:** PP mutex bitfield encoding.
- **Integration role:** part of priority-protect API surface.
- **Risks / study notes:** EINVAL for non-PP mutexes.

## `sources/base-system/glibc/nptl/pthread_mutex_init.c`
- **Purpose:** Initializes mutex from attrs/defaults.
- **Important symbols/config:** validates protocol/robust combos, optional PI support probe, sets kind bits, pshared bit, priority ceiling in `__lock`.
- **Dependencies:** futex PI availability, scheduler priority globals, attr bitfields.
- **Integration role:** canonical mutex object constructor for all lock/unlock paths.
- **Risks / study notes:** Complex feature matrix (robust + PI + PP + pshared); unsupported combos return `ENOTSUP`.

## `sources/base-system/glibc/nptl/pthread_mutex_lock.c`
- **Purpose:** Main `pthread_mutex_lock` implementation (normal, recursive, errorcheck, adaptive, robust, PI, PP).
- **Important symbols/config:** fast path by `PTHREAD_MUTEX_TYPE`; fallback `__pthread_mutex_lock_full`; robust-list enqueue/dequeue contracts; FUTEX_WAITERS handling.
- **Dependencies:** futex operations, low-level locks, thread tid, robust infrastructure.
- **Integration role:** core synchronization primitive; also reused via macro specialization by condvar lock variant.
- **Risks / study notes:** Most concurrency-sensitive mutex code; multiple FIXME comments around destruction/robust interactions worth deep review.

## `sources/base-system/glibc/nptl/pthread_mutex_setprioceiling.c`
- **Purpose:** Sets runtime priority ceiling.
- **Important symbols/config:** validates range against FIFO min/max; may lock mutex bypassing PP protocol; updates ceiling bits and wakes waiters.
- **Dependencies:** scheduler priority globals, futex wait/wake.
- **Integration role:** mutable PP policy control.
- **Risks / study notes:** Interacts with caller’s current priority and recursive/errorcheck semantics; easy misuse in realtime settings.

## `sources/base-system/glibc/nptl/pthread_mutex_timedlock.c`
- **Purpose:** Timed/clocked mutex lock (`timedlock`, `clocklock`) with shared full logic.
- **Important symbols/config:** `__pthread_mutex_clocklock_common`; supports same mutex families as lock, with timeout handling.
- **Dependencies:** futex abstimed waits, clock-id validation, robust/PI/PP internals.
- **Integration role:** timed acquisition API surface built atop core mutex semantics.
- **Risks / study notes:** Timeout validation occurs only on blocking paths in some cases; numerous type-specific branches mirror lock complexity.

## `sources/base-system/glibc/nptl/pthread_mutex_trylock.c`
- **Purpose:** Non-blocking mutex acquisition.
- **Important symbols/config:** branch per mutex type, robust/PI/PP handling, returns `EBUSY` when contended.
- **Dependencies:** CAS/trylock primitives, robust list ops.
- **Integration role:** fast fail acquisition path used heavily in lock-free-ish patterns.
- **Risks / study notes:** Similar corner-case complexity as lock; correctness depends on consistent owner/count updates.

## `sources/base-system/glibc/nptl/pthread_mutex_unlock.c`
- **Purpose:** Main unlock path (`__pthread_mutex_unlock_usercnt` + full slow path).
- **Important symbols/config:** type dispatch, owner checks, robust consistency transitions to NOTRECOVERABLE, PI unlock via kernel when needed.
- **Dependencies:** low-level unlocks, futex wake/unlock_pi, robust list bookkeeping.
- **Integration role:** complements lock paths, enforces permission and recovery semantics.
- **Risks / study notes:** Documented FIXME about robust op_pending vs mutex destruction requirements is a key correctness caveat.

## `sources/base-system/glibc/nptl/pthread_mutexattr_destroy.c`
- **Purpose:** `pthread_mutexattr_destroy` no-op.
- **Important symbols/config:** returns `0`.
- **Dependencies:** ABI/version compat only.
- **Integration role:** attribute lifecycle completeness.
- **Risks / study notes:** none.

## `sources/base-system/glibc/nptl/pthread_mutexattr_getprioceiling.c`
- **Purpose:** Reads attr priority ceiling.
- **Important symbols/config:** extracts ceiling bits; adjusts default floor using FIFO min priority init.
- **Dependencies:** priority globals init helper.
- **Integration role:** attr introspection.
- **Risks / study notes:** Implicit defaulting behavior may surprise readers expecting raw stored value.

## `sources/base-system/glibc/nptl/pthread_mutexattr_getprotocol.c`
- **Purpose:** Reads attr protocol (`NONE/INHERIT/PROTECT`).
- **Important symbols/config:** bitmask extraction.
- **Dependencies:** mutexkind encoding.
- **Integration role:** attr introspection.
- **Risks / study notes:** straightforward.

## `sources/base-system/glibc/nptl/pthread_mutexattr_getpshared.c`
- **Purpose:** Reads attr process-sharing mode.
- **Important symbols/config:** checks `PTHREAD_MUTEXATTR_FLAG_PSHARED`.
- **Dependencies:** mutexkind flags.
- **Integration role:** attr introspection.
- **Risks / study notes:** straightforward.

## `sources/base-system/glibc/nptl/pthread_mutexattr_getrobust.c`
- **Purpose:** Reads attr robustness mode.
- **Important symbols/config:** checks robust flag and maps to `STALLED_NP`/`ROBUST_NP`.
- **Dependencies:** mutexkind flags + compat symbols.
- **Integration role:** attr introspection.
- **Risks / study notes:** uses GNU NP constants; portability caveat.

## `sources/base-system/glibc/nptl/pthread_mutexattr_gettype.c`
- **Purpose:** Reads mutex type from attrs.
- **Important symbols/config:** returns `mutexkind` excluding flag bits.
- **Dependencies:** bit layout contract.
- **Integration role:** attr introspection for normal/recursive/errorcheck/adaptive.
- **Risks / study notes:** none.

## `sources/base-system/glibc/nptl/pthread_mutexattr_init.c`
- **Purpose:** Initializes mutex attrs to defaults.
- **Important symbols/config:** default `PTHREAD_MUTEX_NORMAL`; optional memset for representation mismatch.
- **Dependencies:** struct size assertions.
- **Integration role:** base config used by mutex init.
- **Risks / study notes:** comment references bit 31 convention for pshared flag.

## `sources/base-system/glibc/nptl/pthread_mutexattr_setprioceiling.c`
- **Purpose:** Sets attr priority ceiling with validation.
- **Important symbols/config:** validates against FIFO min/max and mask width; writes masked bits.
- **Dependencies:** scheduler priority globals.
- **Integration role:** setup path for PP mutex creation.
- **Risks / study notes:** invalid ranges return `EINVAL`; requires initialized scheduler bounds.

## `sources/base-system/glibc/nptl/pthread_mutexattr_setprotocol.c`
- **Purpose:** Sets attr protocol.
- **Important symbols/config:** accepts only `PRIO_NONE/INHERIT/PROTECT`; updates protocol bits.
- **Dependencies:** mutexkind encoding.
- **Integration role:** chooses PI/PP behavior used by mutex init.
- **Risks / study notes:** straightforward validation.

## `sources/base-system/glibc/nptl/pthread_mutexattr_setpshared.c`
- **Purpose:** Sets attr process-shared mode.
- **Important symbols/config:** validates enum, toggles pshared flag bit.
- **Dependencies:** attr internals.
- **Integration role:** controls private/shared futex behavior in created mutexes.
- **Risks / study notes:** none.

## `sources/base-system/glibc/nptl/pthread_mutexattr_setrobust.c`
- **Purpose:** Sets attr robust/stalled behavior.
- **Important symbols/config:** validates robustness arg; toggles robust flag bit.
- **Dependencies:** robust flag conventions + compat symbols.
- **Integration role:** enables robust mutex semantics during init.
- **Risks / study notes:** robust semantics are Linux-specific and involve recovery obligations.

## `sources/base-system/glibc/nptl/pthread_mutexattr_settype.c`
- **Purpose:** Sets mutex type in attrs.
- **Important symbols/config:** range-checks type (`NORMAL..ADAPTIVE_NP`), preserves flag bits.
- **Dependencies:** type enum and encoding.
- **Integration role:** primary selector for runtime lock behavior.
- **Risks / study notes:** invalid type returns `EINVAL`.

## `sources/base-system/glibc/nptl/pthread_once.c`
- **Purpose:** Implements one-time initialization primitive.
- **Important symbols/config:** states: uninit / in-progress with `__fork_generation` / done; slow path CAS + futex wait; cleanup resets state on cancellation.
- **Dependencies:** atomics, futex wait/wake, fork generation global.
- **Integration role:** foundational lazy-init primitive across libc and user code.
- **Risks / study notes:** documented ABA risk if fork generation wraps after massive forks; cancellation-safe reset logic is critical.

## `sources/base-system/glibc/nptl/pthread_rwlock_clockrdlock.c`
- **Purpose:** `pthread_rwlock_clockrdlock` wrapper.
- **Important symbols/config:** forwards to `__pthread_rwlock_rdlock_full64`.
- **Dependencies:** `pthread_rwlock_common.c`, timesize compatibility shims.
- **Integration role:** read-lock timed-by-clock API entrypoint.
- **Risks / study notes:** logic lives in shared common file; this file is mostly ABI plumbing.

## `sources/base-system/glibc/nptl/pthread_rwlock_clockwrlock.c`
- **Purpose:** `pthread_rwlock_clockwrlock` wrapper.
- **Important symbols/config:** forwards to `__pthread_rwlock_wrlock_full64`.
- **Dependencies:** `pthread_rwlock_common.c`, timesize compatibility.
- **Integration role:** write-lock timed-by-clock API entrypoint.
- **Risks / study notes:** same as read variant: wrapper-level risk is low; core behavior in common implementation.

