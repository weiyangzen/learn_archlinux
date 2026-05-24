# Research: sources/base-system/glibc/sysdeps/htl/pt-barrierattr-getpshared.c

Source group: `group-002702-1fdeafe783cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/htl/Implies`
- **Purpose & integration:** Declares `pthread` as an implied sysdeps capability for `htl`; ensures pthread-related sysdeps selection is active.
- **Key config/deps:** Single token `pthread`; consumed by glibc sysdeps resolution.
- **Risks/study notes:** Very low risk; ordering effects come from sysdeps mechanism, not this file content.

### `sources/base-system/glibc/sysdeps/htl/Makeconfig`
- **Purpose & integration:** Wires HTL thread libraries into global glibc build/link config (shared/static/bounded thread libs, `librt` composition, runtime search path).
- **Key config/deps:** `have-thread-library=yes`, `have-anl-library=yes`, `shared-thread-library`, `static-thread-library` includes `htl`, `machuser`, `hurduser`; conditional `librt` under `build-shared`; `rpath-dirs += htl`.
- **Risks/study notes:** Static link composition is fragile if dependency archive order changes; mixed shared/static `librt` behavior is a common integration pitfall.

### `sources/base-system/glibc/sysdeps/htl/Makefile`
- **Purpose & integration:** Per-subdir build hooks for HTL-specific routines and flags.
- **Key config/deps:** Adds `timer_routines` in `rt`; injects `LIBPTHREAD_VERSION="HTL $(version)"` for `posix/confstr.c`; adds `pt-static-tls` to `elf` loader routines.
- **Risks/study notes:** Subdir guards must match top-level build graph; missing routine registration causes link-time symbol gaps.

### `sources/base-system/glibc/sysdeps/htl/Subdirs`
- **Purpose & integration:** Registers `htl` as a glibc subdirectory to build.
- **Key config/deps:** Single token `htl`.
- **Risks/study notes:** Minimal, but omission breaks all HTL object production.

### `sources/base-system/glibc/sysdeps/htl/Versions`
- **Purpose & integration:** Symbol version map additions for HTL-related exports in `libc`.
- **Key config/deps:** `GLIBC_2.2` exports selected Mach/MIG helpers and pthread spin APIs; `GLIBC_PRIVATE` exposes `__vm_map`.
- **Risks/study notes:** ABI-sensitive; moving symbols across versions is breaking.

### `sources/base-system/glibc/sysdeps/htl/c11-thread.h`
- **Purpose & integration:** Declares version tags for C11 threads availability under HTL.
- **Key config/deps:** `C11_THREADS_INTRODUCED GLIBC_2_32`, `C11_THREADS_IN_LIBC GLIBC_2_43`.
- **Risks/study notes:** Used for feature/version gating; wrong tags create ABI/documentation mismatch.

### `sources/base-system/glibc/sysdeps/htl/configure`
- **Purpose & integration:** Generated autoconf fragment that defines HTL pthread backend macro in build config.
- **Key config/deps:** Appends `#define __PTHREAD_HTL 1` to `confdefs.h`.
- **Risks/study notes:** Generated file; edits should happen in `configure.ac`.

### `sources/base-system/glibc/sysdeps/htl/configure.ac`
- **Purpose & integration:** Source autoconf fragment for HTL backend selection.
- **Key config/deps:** `AC_DEFINE(__PTHREAD_HTL)`.
- **Risks/study notes:** Changing this affects platform feature macro surface globally.

### `sources/base-system/glibc/sysdeps/htl/dl-support.c`
- **Purpose & integration:** Extends dynamic loader support for static libc with HTL thread tracking globals.
- **Key config/deps:** Includes `elf/dl-support.c`; defines `_dl_pthread_num_threads`, `_dl_pthread_threads`, and `__mach_rwlock` for thread table.
- **Risks/study notes:** Loader/thread table correctness is critical for TLS init and signal/thread interactions.

### `sources/base-system/glibc/sysdeps/htl/dl-thread_gscope_wait.c`
- **Purpose & integration:** Implements loader-side wait for threads using global scope lookup (`__thread_gscope_wait`).
- **Key config/deps:** Uses `GL(dl_pthread_threads[_lock])`, TLS layout macros (`TLS_TCB_AT_TP`/`TLS_DTV_AT_TP`), atomic CAS, `lll_wait`.
- **Risks/study notes:** Concurrency-sensitive; relies on exact gscope flag transitions to avoid missed wakeups or hangs.

### `sources/base-system/glibc/sysdeps/htl/flockfile.c`
- **Purpose & integration:** HTL implementation of `flockfile` by locking stream recursive lock.
- **Key config/deps:** `_IO_lock_lock(*stream->_lock)`; symbol plumbing via `versioned_symbol`/`compat_symbol` across libc/libpthread.
- **Risks/study notes:** ABI aliasing/version blocks are the main complexity; core lock behavior is straightforward.

### `sources/base-system/glibc/sysdeps/htl/ftrylockfile.c`
- **Purpose & integration:** HTL implementation of nonblocking stream lock attempt.
- **Key config/deps:** `_IO_lock_trylock(*stream->_lock)` with compatibility symbol exports.
- **Risks/study notes:** Return semantics must match stdio expectations across compatibility versions.

### `sources/base-system/glibc/sysdeps/htl/funlockfile.c`
- **Purpose & integration:** HTL implementation of stream unlock.
- **Key config/deps:** `_IO_lock_unlock(*stream->_lock)`; libc hidden/compat aliases similar to `flockfile`.
- **Risks/study notes:** Incorrect unlock pairing could break recursive lock accounting in stdio.

### `sources/base-system/glibc/sysdeps/htl/futex-internal.h`
- **Purpose & integration:** Stub internal futex header for HTL path.
- **Key config/deps:** Includes `<pthread.h>`; intentionally minimal (`STUB_FUTEX_INTERNAL_H`).
- **Risks/study notes:** Signals that generic futex internals are not used directly here; callers must rely on HTL primitives.

### `sources/base-system/glibc/sysdeps/htl/libc-lock.h`
- **Purpose & integration:** Overrides libc cleanup-region macros to HTL cancellation-handler stack mechanics.
- **Key config/deps:** Uses `__pthread_get_cleanup_stack`, `struct __pthread_cancelation_handler`, macros `__libc_cleanup_*`.
- **Risks/study notes:** Macro correctness is critical for cancellation safety; scope/bracing assumptions can be brittle.

### `sources/base-system/glibc/sysdeps/htl/libc-lockP.h`
- **Purpose & integration:** HTL private libc lock adapter: rwlock typedef/macros + hidden declarations of internal pthread entry points.
- **Key config/deps:** Maps `__libc_rwlock_*` to `__pthread_rwlock_*`; weak pthread alias logic for non-libpthread objects.
- **Risks/study notes:** Weak-reference optimization paths can differ between PIC/non-PIC; subtle call/PLT behavior impacts performance and correctness.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-destroy.c`
- **Purpose & integration:** `pthread_attr_destroy` no-op implementation for HTL attr layout.
- **Key config/deps:** Returns 0; versioned as `GLIBC_2_21` with compat to `GLIBC_2_12`.
- **Risks/study notes:** Assumes no dynamic ownership in `pthread_attr_t`.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-getdetachstate.c`
- **Purpose & integration:** Getter for `attr->__detachstate`.
- **Key config/deps:** Direct field read, returns 0; libc symbol versioned.
- **Risks/study notes:** No validation of pointers beyond ABI contract.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-getguardsize.c`
- **Purpose & integration:** Getter for thread guard size.
- **Key config/deps:** Reads `attr->__guardsize`; versioned in `libpthread` (`GLIBC_2_41`).
- **Risks/study notes:** Library placement differs from many attr functions; ABI migration detail.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-getinheritsched.c`
- **Purpose & integration:** Getter for inheritance scheduling attribute.
- **Key config/deps:** Reads `attr->__inheritsched`; returns 0; versioned in libc.
- **Risks/study notes:** Pure accessor.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-getschedparam.c`
- **Purpose & integration:** Getter for `sched_priority` from stored attr schedparam.
- **Key config/deps:** Copies `attr->__schedparam.__sched_priority`.
- **Risks/study notes:** HTL appears to support limited scheduling controls elsewhere; this getter still reports stored value.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-getschedpolicy.c`
- **Purpose & integration:** Getter for scheduling policy in attr.
- **Key config/deps:** Reads `attr->__schedpolicy`.
- **Risks/study notes:** Keeps policy plumbing consistent even where set APIs may reject non-defaults.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-getscope.c`
- **Purpose & integration:** Getter for contention scope.
- **Key config/deps:** Reads `attr->__contentionscope`.
- **Risks/study notes:** Scope values can include unsupported states; setter governs acceptance.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-getstack.c`
- **Purpose & integration:** Combined getter for stack addr + size via existing specific getters.
- **Key config/deps:** Calls `__pthread_attr_getstackaddr` and `__pthread_attr_getstacksize`; hidden def + `GLIBC_2_41`.
- **Risks/study notes:** Relies on lower-level getters for semantics.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-getstackaddr.c`
- **Purpose & integration:** Getter for stack base address.
- **Key config/deps:** `*stackaddr = attr->__stackaddr`; hidden symbol, versioned.
- **Risks/study notes:** Historical API is legacy-prone but preserved for ABI.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-getstacksize.c`
- **Purpose & integration:** Getter for stack size.
- **Key config/deps:** `*stacksize = attr->__stacksize`; hidden symbol/versioned.
- **Risks/study notes:** No range checking in getter path.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-init.c`
- **Purpose & integration:** Initializes attr from global default.
- **Key config/deps:** `ASSERT_TYPE_SIZE`, copy `__pthread_default_attr`.
- **Risks/study notes:** Depends on struct-size ABI constants being correct for target arch.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-setdetachstate.c`
- **Purpose & integration:** Setter validating joinable/detached values.
- **Key config/deps:** Accepts `PTHREAD_CREATE_{DETACHED,JOINABLE}`, else `EINVAL`.
- **Risks/study notes:** Standard validation logic; no side effects beyond field write.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-setguardsize.c`
- **Purpose & integration:** Setter for guard size.
- **Key config/deps:** Unconditionally writes `attr->__guardsize`; versioned in libpthread.
- **Risks/study notes:** No minimum-page validation here; behavior depends on later stack setup.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-setinheritsched.c`
- **Purpose & integration:** Setter validating inherit-sched mode.
- **Key config/deps:** Accepts `PTHREAD_INHERIT_SCHED`/`PTHREAD_EXPLICIT_SCHED`, else `EINVAL`.
- **Risks/study notes:** Narrow validation only, no scheduler capability checks.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-setschedparam.c`
- **Purpose & integration:** Setter for sched param with HTL limitation.
- **Key config/deps:** Only accepts default priority (`__pthread_default_attr`); otherwise `ENOTSUP`.
- **Risks/study notes:** Important functional limitation: non-default priorities rejected.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-setschedpolicy.c`
- **Purpose & integration:** Setter for scheduling policy with HTL limitations.
- **Key config/deps:** Allows `SCHED_OTHER`; returns `ENOTSUP` for `SCHED_FIFO/RR`; `EINVAL` otherwise.
- **Risks/study notes:** Real-time policies unsupported in this layer.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-setscope.c`
- **Purpose & integration:** Setter for contention scope with default-only support.
- **Key config/deps:** Accepts only default scope; explicitly returns `ENOTSUP` for `PROCESS/SYSTEM` alternatives if non-default.
- **Risks/study notes:** Indicates limited scope model despite API surface.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-setstack.c`
- **Purpose & integration:** Atomic-ish composition of stack size + addr setting with rollback.
- **Key config/deps:** Saves old size, sets new size then addr; on addr failure restores size and asserts restoration success.
- **Risks/study notes:** Good consistency pattern; relies on underlying setters to report meaningful errors.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-setstackaddr.c`
- **Purpose & integration:** Setter for stack address.
- **Key config/deps:** Direct assignment; hidden def + versioning.
- **Risks/study notes:** No address validation here.

### `sources/base-system/glibc/sysdeps/htl/pt-attr-setstacksize.c`
- **Purpose & integration:** Setter for stack size.
- **Key config/deps:** Direct assignment, always success.
- **Risks/study notes:** No `PTHREAD_STACK_MIN` enforcement in this function.

### `sources/base-system/glibc/sysdeps/htl/pt-attr.c`
- **Purpose & integration:** Defines global default pthread attributes.
- **Key config/deps:** Defaults: priority 0, `PTHREAD_SCOPE_SYSTEM`, `PTHREAD_CREATE_JOINABLE`, `PTHREAD_EXPLICIT_SCHED`, `SCHED_OTHER`, guardsize=`PAGESIZE` fallback 1.
- **Risks/study notes:** Default guardsize fallback to 1 when `PAGESIZE` absent is notable and worth verifying per target.

### `sources/base-system/glibc/sysdeps/htl/pt-barrier-destroy.c`
- **Purpose & integration:** Barrier destroy no-op.
- **Key config/deps:** Returns 0; `GLIBC_2_42`.
- **Risks/study notes:** No runtime checks for waiters/resources; assumes external correctness.

### `sources/base-system/glibc/sysdeps/htl/pt-barrier-init.c`
- **Purpose & integration:** Initializes barrier state and optional copied attrs.
- **Key config/deps:** Validates `count>0`; sets spinlock/pending/count; allocates `barrier->__attr` only for non-default attrs.
- **Risks/study notes:** Allocates heap memory for non-default attrs, but destroy path is no-op (potential leak if not handled elsewhere).

### `sources/base-system/glibc/sysdeps/htl/pt-barrier-wait.c`
- **Purpose & integration:** Core barrier wait/release logic with queueing.
- **Key config/deps:** Uses spinlock, decrements `__pending`, enqueues blocked threads, wakes all when last arrives; returns `PTHREAD_BARRIER_SERIAL_THREAD` to one thread.
- **Risks/study notes:** Uses VLA `wakeups[n]`; correctness depends on queue invariants and wakeup ordering.

### `sources/base-system/glibc/sysdeps/htl/pt-barrier.c`
- **Purpose & integration:** Default barrier attributes object.
- **Key config/deps:** `__pshared = PTHREAD_PROCESS_PRIVATE`.
- **Risks/study notes:** Process-shared barriers are not supported in setter path.

### `sources/base-system/glibc/sysdeps/htl/pt-barrierattr-destroy.c`
- **Purpose & integration:** Barrierattr destroy no-op.
- **Key config/deps:** Returns 0; hidden/versioned.
- **Risks/study notes:** Safe for POD attr objects.

### `sources/base-system/glibc/sysdeps/htl/pt-barrierattr-getpshared.c`
- **Purpose & integration:** Getter for barrier `pshared`.
- **Key config/deps:** Reads `attr->__pshared`.
- **Risks/study notes:** Straight accessor.

### `sources/base-system/glibc/sysdeps/htl/pt-barrierattr-init.c`
- **Purpose & integration:** Initializes barrierattr to default.
- **Key config/deps:** Type-size assert + copy `__pthread_default_barrierattr`.
- **Risks/study notes:** ABI size checks guard against header/runtime mismatch.

### `sources/base-system/glibc/sysdeps/htl/pt-barrierattr-setpshared.c`
- **Purpose & integration:** Setter for barrier process-sharing with limited support.
- **Key config/deps:** Allows only `PTHREAD_PROCESS_PRIVATE`; `PTHREAD_PROCESS_SHARED` => `ENOTSUP`; has `stub_warning`.
- **Risks/study notes:** Explicit functional gap for inter-process barriers.

### `sources/base-system/glibc/sysdeps/htl/pt-cond-brdcast.c`
- **Purpose & integration:** Broadcast wakeup for all waiters on condition variable.
- **Key config/deps:** Dequeues all under spinlock, wakes each outside lock to enable preemption.
- **Risks/study notes:** O(n) wake loop; correctness depends on queue link discipline.

### `sources/base-system/glibc/sysdeps/htl/pt-cond-destroy.c`
- **Purpose & integration:** Safe condvar destruction with waiter reference tracking.
- **Key config/deps:** Sets wake-request bit in `__wrefs`, checks queue empty, waits via `__gsync_wait` until waiter refs drain.
- **Risks/study notes:** Destruction protocol is subtle; race handling relies on atomic MO and `__wrefs` encoding.

### `sources/base-system/glibc/sysdeps/htl/pt-cond-init.c`
- **Purpose & integration:** Initializes condvar and optional dynamic attr copy.
- **Key config/deps:** Starts from `__PTHREAD_COND_INITIALIZER`; mallocs/copies non-default attr.
- **Risks/study notes:** Like barrier/rwlock init, attr allocation implies lifecycle ownership concerns.

### `sources/base-system/glibc/sysdeps/htl/pt-cond-signal.c`
- **Purpose & integration:** Wakes one waiting thread if present.
- **Key config/deps:** Dequeues head waiter under lock, then wakes outside lock.
- **Risks/study notes:** Fairness depends on queue order semantics.

### `sources/base-system/glibc/sysdeps/htl/pt-cond-timedwait.c`
- **Purpose & integration:** Main condition wait engine (timed, untimed, clock-specific) with cancellation integration.
- **Key config/deps:** `__pthread_cond_timedwait_internal`; manages waiter queue, waiter refs (`__wrefs`), mutex release/reacquire, timeout drain, cancellation hook (`cancel_hook`), clock selection from attr/default.
- **Risks/study notes:** Highest-complexity synchronization path; cancellation/timing races and memory-ordering correctness are key audit points.

### `sources/base-system/glibc/sysdeps/htl/pt-cond-wait.c`
- **Purpose & integration:** Simple wrapper for untimed wait using internal timedwait engine.
- **Key config/deps:** Calls `__pthread_cond_timedwait_internal(cond, mutex, -1, 0)`.
- **Risks/study notes:** Behavior entirely inherited from internal implementation.

### `sources/base-system/glibc/sysdeps/htl/pt-cond.c`
- **Purpose & integration:** Default condition attribute definition.
- **Key config/deps:** `__pshared=PTHREAD_PROCESS_PRIVATE`, `__clock=CLOCK_REALTIME`.
- **Risks/study notes:** Default clock choice matters for timed waits unless caller sets attr clock.

### `sources/base-system/glibc/sysdeps/htl/pt-condattr-destroy.c`
- **Purpose & integration:** Condattr destroy no-op.
- **Key config/deps:** Returns 0.
- **Risks/study notes:** POD lifecycle only.

### `sources/base-system/glibc/sysdeps/htl/pt-condattr-getclock.c`
- **Purpose & integration:** Getter for condattr clock.
- **Key config/deps:** Reads `attr->__clock`; versioned to `GLIBC_2_41`.
- **Risks/study notes:** Symbol version migration detail similar to other later APIs.

### `sources/base-system/glibc/sysdeps/htl/pt-condattr-getpshared.c`
- **Purpose & integration:** Getter for condattr process-sharing.
- **Key config/deps:** Reads `attr->__pshared`; versioned in libpthread at `GLIBC_2_41`.
- **Risks/study notes:** Keep track of library/version placement for ABI checks.

### `sources/base-system/glibc/sysdeps/htl/pt-condattr-init.c`
- **Purpose & integration:** Initializes condattr from default template.
- **Key config/deps:** `ASSERT_TYPE_SIZE`, copy `__pthread_default_condattr`.
- **Risks/study notes:** Standard attr-init pattern.

### `sources/base-system/glibc/sysdeps/htl/pt-condattr-setclock.c`
- **Purpose & integration:** Sets condattr clock with runtime availability check for `CLOCK_MONOTONIC`.
- **Key config/deps:** Accepts `CLOCK_REALTIME`; for `CLOCK_MONOTONIC` probes once via `__clock_gettime`.
- **Risks/study notes:** Uses static `avail` cache without explicit synchronization; benign race likely acceptable but worth noting.

### `sources/base-system/glibc/sysdeps/htl/pt-condattr-setpshared.c`
- **Purpose & integration:** Sets condattr process-sharing with private-only support.
- **Key config/deps:** `PTHREAD_PROCESS_PRIVATE` accepted; `PROCESS_SHARED` => `ENOTSUP`; `stub_warning`.
- **Risks/study notes:** Inter-process condvars unsupported through this path.

### `sources/base-system/glibc/sysdeps/htl/pt-destroy-specific.c`
- **Purpose & integration:** Runs thread-specific data destructors on thread teardown.
- **Key config/deps:** Iterates key table under recursive key lock; clears entries before destructor call; loops until no values remain; yields between rounds.
- **Risks/study notes:** Destructor reentrancy and repeated-pass semantics are important; lock must be recursive (as designed in `pt-key.h`).

### `sources/base-system/glibc/sysdeps/htl/pt-equal.c`
- **Purpose & integration:** Implements `pthread_equal` as ID equality test.
- **Key config/deps:** Returns `__t1 == __t2`.
- **Risks/study notes:** Assumes `pthread_t` identity semantics are direct-comparable in HTL ABI.

### `sources/base-system/glibc/sysdeps/htl/pt-getconcurrency.c`
- **Purpose & integration:** Returns concurrency hint value.
- **Key config/deps:** Reads global `__pthread_concurrency`.
- **Risks/study notes:** Hint only; no scheduler enforcement.

### `sources/base-system/glibc/sysdeps/htl/pt-getcpuclockid.c`
- **Purpose & integration:** Exposes per-thread CPU clock id when available.
- **Key config/deps:** Returns `CLOCK_THREAD_CPUTIME_ID` if defined, else `ENOSYS`; marked `stub_warning`.
- **Risks/study notes:** May report generic clock rather than thread-specific kernel object semantics.

### `sources/base-system/glibc/sysdeps/htl/pt-getschedparam.c`
- **Purpose & integration:** Retrieves scheduling parameters in limited HTL model.
- **Key config/deps:** Always reports `SCHED_OTHER` and priority `0`.
- **Risks/study notes:** Not reflective of richer scheduling state; compatibility shim behavior.

### `sources/base-system/glibc/sysdeps/htl/pt-getspecific.c`
- **Purpose & integration:** Returns TLS key value for current thread with static/dynamic storage split.
- **Key config/deps:** Validates key range against `__pthread_key_count`; uses `_pthread_self`, `PTHREAD_STATIC_KEYS`, per-thread dynamic array.
- **Risks/study notes:** No key-table lock during read; design assumes benign races with delete semantics.

### `sources/base-system/glibc/sysdeps/htl/pt-init-specific.c`
- **Purpose & integration:** Initializes per-thread key storage containers.
- **Key config/deps:** Zeros dynamic pointer/size and static array.
- **Risks/study notes:** Must run early for each thread before `setspecific`.

### `sources/base-system/glibc/sysdeps/htl/pt-internal.h`
- **Purpose & integration:** Core HTL internal contract: thread descriptor, queues, lifecycle APIs, sync APIs, defaults, semaphore encoding.
- **Key config/deps:** Defines `struct __pthread`, queue helpers/macros, global thread table accessors (`GL(dl_pthread_threads)`), many internal prototypes, `struct new_sem` and related compile-time assertions.
- **Risks/study notes:** Central high-risk header; any field/layout change affects many translation units and ABI assumptions.

### `sources/base-system/glibc/sysdeps/htl/pt-key-create.c`
- **Purpose & integration:** Allocates pthread TLS keys with dynamic destructor table growth.
- **Key config/deps:** Globals for key lock/once/destructor table; search-hint index; reuse invalid slots; resize from static to heap table.
- **Risks/study notes:** Heavy shared-state logic; correctness depends on recursive lock and careful invalid-count bookkeeping.

### `sources/base-system/glibc/sysdeps/htl/pt-key-delete.c`
- **Purpose & integration:** Deletes key and clears corresponding values across all known threads.
- **Key config/deps:** Validates key under key lock; marks destructor slot invalid; scans `GL(dl_pthread_threads)` under loader rwlock and zeroes per-thread slots.
- **Risks/study notes:** Global scan cost scales with thread table; concurrent `setspecific` interplay should be reviewed.

### `sources/base-system/glibc/sysdeps/htl/pt-key.h`
- **Purpose & integration:** Internal key subsystem definitions and lazy recursive-lock initialization helper.
- **Key config/deps:** `PTHREAD_STATIC_KEYS=4`, key member expansion macro, globals declarations, inline `__pthread_key_lock_ready` with `pthread_once`.
- **Risks/study notes:** Early-boot allocator constraints explicitly handled via static key slots.

### `sources/base-system/glibc/sysdeps/htl/pt-once.c`
- **Purpose & integration:** `pthread_once` implementation using spin lock + acquire/release run flag.
- **Key config/deps:** `once_control->__run` atomic fast path; cleanup handler unlocks if init routine is cancelled.
- **Risks/study notes:** Correctness under cancellation is key; memory ordering appears intentionally explicit.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlock-attr.c`
- **Purpose & integration:** Defines default rwlock attributes.
- **Key config/deps:** `__pshared=PTHREAD_PROCESS_PRIVATE`.
- **Risks/study notes:** Process-shared path unsupported elsewhere.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlock-destroy.c`
- **Purpose & integration:** Rwlock destroy no-op.
- **Key config/deps:** Returns 0.
- **Risks/study notes:** If non-default attrs allocate memory in init, no free here is notable.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlock-init.c`
- **Purpose & integration:** Initializes rwlock and copies non-default attrs.
- **Key config/deps:** Starts from `__PTHREAD_RWLOCK_INITIALIZER`; mallocs `rwlock->__attr` for non-default attr.
- **Risks/study notes:** Potential attr-memory lifetime leak if no paired free path exists.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlock-rdlock.c`
- **Purpose & integration:** Blocking read-lock wrapper.
- **Key config/deps:** Delegates to `__pthread_rwlock_timedrdlock_internal(rwlock, -1, 0)`.
- **Risks/study notes:** Real behavior resides in timed internal implementation.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlock-timedrdlock.c`
- **Purpose & integration:** Core timed/clocked read-lock acquisition logic.
- **Key config/deps:** Handles immediate acquire, shared-reader increments, reader queueing, timeout/cancel-like wake drain, `clockrdlock` and `timedrdlock` wrappers.
- **Risks/study notes:** Complex queue ownership transfer semantics; wakeup-drain path must avoid lost wakeups.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlock-timedwrlock.c`
- **Purpose & integration:** Core timed/clocked write-lock acquisition logic.
- **Key config/deps:** Similar queue+timeout pattern as read path but writer queue only; wrapper exports for timed/clock variants.
- **Risks/study notes:** Writer fairness/ordering depends on unlock policy and queue discipline.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlock-tryrdlock.c`
- **Purpose & integration:** Nonblocking read-lock attempt.
- **Key config/deps:** Acquires internal spin lock; succeeds if lock free or reader-held; else `EBUSY`.
- **Risks/study notes:** Reader preference may starve writers depending on workload.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlock-trywrlock.c`
- **Purpose & integration:** Nonblocking write-lock attempt.
- **Key config/deps:** Succeeds only if `__held` can be taken immediately; else `EBUSY`.
- **Risks/study notes:** Straightforward; relies on consistent held/readers invariants.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlock-unlock.c`
- **Purpose & integration:** Releases rwlock and transfers ownership to queued waiter(s).
- **Key config/deps:** Decrements reader count; prefers writer queue; otherwise wakes all queued readers and increments `__readers`; unlocks `__held` only when nobody waiting.
- **Risks/study notes:** Fairness policy is writer-first; uses VLA for wake list and ownership-transfer semantics that are race-sensitive.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlock-wrlock.c`
- **Purpose & integration:** Blocking write-lock wrapper.
- **Key config/deps:** Delegates to `__pthread_rwlock_timedwrlock_internal(rwlock, -1, 0)`.
- **Risks/study notes:** Logic centralized in timed writer lock file.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlockattr-destroy.c`
- **Purpose & integration:** rwlockattr destroy no-op.
- **Key config/deps:** Returns 0.
- **Risks/study notes:** POD object semantics.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlockattr-getpshared.c`
- **Purpose & integration:** Getter for rwlockattr `pshared`.
- **Key config/deps:** Reads `attr->__pshared`.
- **Risks/study notes:** Accessor only.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlockattr-init.c`
- **Purpose & integration:** Initializes rwlockattr defaults.
- **Key config/deps:** Type-size assert and copy from `__pthread_default_rwlockattr`.
- **Risks/study notes:** Standard pattern.

### `sources/base-system/glibc/sysdeps/htl/pt-rwlockattr-setpshared.c`
- **Purpose & integration:** Sets rwlockattr process-sharing with private-only support.
- **Key config/deps:** `PRIVATE` accepted; `SHARED` returns `ENOTSUP`; `stub_warning`.
- **Risks/study notes:** No inter-process rwlock support here.

### `sources/base-system/glibc/sysdeps/htl/pt-setconcurrency.c`
- **Purpose & integration:** Stores thread concurrency hint.
- **Key config/deps:** Global `int __pthread_concurrency`; setter validates nonnegative.
- **Risks/study notes:** Pure hint; no synchronization around reads/writes.

### `sources/base-system/glibc/sysdeps/htl/pt-setschedparam.c`
- **Purpose & integration:** Scheduling-parameter setter stub.
- **Key config/deps:** Returns `ENOSYS`; `stub_warning`.
- **Risks/study notes:** Significant feature gap vs full POSIX expectations.

### `sources/base-system/glibc/sysdeps/htl/pt-setschedprio.c`
- **Purpose & integration:** Thread priority setter stub.
- **Key config/deps:** Returns `ENOSYS`; versioned `GLIBC_2_43`; `stub_warning`.
- **Risks/study notes:** Same scheduling capability limitation.

### `sources/base-system/glibc/sysdeps/htl/pt-setspecific.c`
- **Purpose & integration:** Sets thread-specific value with static-fast path and dynamic expansion.
- **Key config/deps:** Validates key range, uses static slots for first 4 keys, reallocates per-thread array with amortized `2*key+1` growth.
- **Risks/study notes:** Allocation failures return `ENOMEM`; concurrent key deletion semantics need careful reasoning.

### `sources/base-system/glibc/sysdeps/htl/pt-startup.c`
- **Purpose & integration:** Placeholder thread startup hook.
- **Key config/deps:** Empty `__pthread_startup`.
- **Risks/study notes:** Intended extension point; currently no per-thread startup action.

### `sources/base-system/glibc/sysdeps/htl/pt-static-tls.c`
- **Purpose & integration:** Initializes static TLS block for newly loaded modules across existing threads.
- **Key config/deps:** Computes TLS destination using `TLS_TCB_AT_TP`/`TLS_DTV_AT_TP`, copies init image and zero-fills remainder; iterates `GL(dl_pthread_threads)` under write lock.
- **Risks/study notes:** Loader/TLS correctness critical; wrong offsets corrupt per-thread memory.

### `sources/base-system/glibc/sysdeps/htl/pthread.h`
- **Purpose & integration:** Public HTL pthread API header and constants/types declarations.
- **Key config/deps:** Declares pthread, mutex, cond, rwlock, barrier, TLS key, once, scheduling, cancellation, GNU extensions; maps macros to arch `bits/*`.
- **Risks/study notes:** ABI contract surface; function availability may exceed backend capabilities (some stubs/ENOTSUP in implementation).

### `sources/base-system/glibc/sysdeps/htl/pthreadP.h`
- **Purpose & integration:** Internal libc-facing pthread prototypes, hidden aliases, and helper macros for HTL.
- **Key config/deps:** Large declaration set for internal `__pthread_*` symbols, `ASSERT_TYPE_SIZE`, cleanup macro bridges.
- **Risks/study notes:** Mismatch between this header and implementations causes internal link/visibility failures.

### `sources/base-system/glibc/sysdeps/htl/pthread_atfork_compat.h`
- **Purpose & integration:** Version window constants for legacy dynamic `pthread_atfork` compatibility.
- **Key config/deps:** Introduced `GLIBC_2_12`, obsoleted `GLIBC_2_23`.
- **Risks/study notes:** Pure ABI bookkeeping.

### `sources/base-system/glibc/sysdeps/htl/raise.c`
- **Purpose & integration:** `raise` implementation prefers `pthread_kill(pthread_self(), sig)` when pthread runtime exists, else falls back to `kill(getpid(), sig)`.
- **Key config/deps:** Weak refs to pthread symbols and loader thread table (`GL(dl_pthread_threads)`).
- **Risks/study notes:** Dual-path behavior depends on runtime symbol availability; important for early/static contexts.

### `sources/base-system/glibc/sysdeps/htl/resolv-libc.h`
- **Purpose & integration:** Marks async name lookup (`ANL`) availability in libc versioning for HTL.
- **Key config/deps:** `ANL_IN_LIBC GLIBC_2_44`.
- **Risks/study notes:** Version tag coordination only.

### `sources/base-system/glibc/sysdeps/htl/rt-libc.h`
- **Purpose & integration:** Marks realtime (`rt`) APIs moved/available in libc for HTL.
- **Key config/deps:** `RT_IN_LIBC GLIBC_2_44`.
- **Risks/study notes:** ABI/version metadata.

### `sources/base-system/glibc/sysdeps/htl/sem-destroy.c`
- **Purpose & integration:** Destroys semaphore if no waiters remain.
- **Key config/deps:** Checks waiter bits/counters in `struct new_sem` (64-bit or 32-bit encoding variants); returns `EBUSY` via `__hurd_fail` if waiters exist.
- **Risks/study notes:** Waiter encoding correctness is essential to avoid premature destroy.

### `sources/base-system/glibc/sysdeps/htl/sem-getvalue.c`
- **Purpose & integration:** Reads current semaphore token count.
- **Key config/deps:** Extracts count from encoded `new_sem` atomics using per-encoding masks/shifts.
- **Risks/study notes:** Returns raw count semantics (not negative waiter count style).

### `sources/base-system/glibc/sysdeps/htl/sem-init.c`
- **Purpose & integration:** Initializes unnamed semaphore object.
- **Key config/deps:** Optional `SEM_VALUE_MAX` validation; stores `__SEMAPHORE_INITIALIZER(value, pshared)` in `new_sem`.
- **Risks/study notes:** No explicit rejection of `pshared` values here; behavior depends on downstream primitives.

### `sources/base-system/glibc/sysdeps/htl/sem-post.c`
- **Purpose & integration:** Increments semaphore and wakes one waiter when needed.
- **Key config/deps:** Atomic increment with overflow check; wake via `__lll_wake`; handles both 64-bit and 32-bit semaphore encodings.
- **Risks/study notes:** Overflow and waiter-flag transitions are critical lock-free correctness points.

### `sources/base-system/glibc/sysdeps/htl/sem-timedwait.c`
- **Purpose & integration:** Core blocking semaphore wait logic (timed, clock-specific, cancellation-aware).
- **Key config/deps:** Fast path via `__sem_waitfast`; cancellation cleanup handlers; 64-bit and 32-bit waiter-accounting algorithms; uses Hurd low-level waits (`__lll_*_intr`).
- **Risks/study notes:** High-complexity lock-free/cancellation code path; prime candidate for deep race/ordering review.

### `sources/base-system/glibc/sysdeps/htl/sem-trywait.c`
- **Purpose & integration:** Nonblocking semaphore decrement.
- **Key config/deps:** Calls `__sem_waitfast(isem, 1)`; maps failure to `EAGAIN`.
- **Risks/study notes:** Behavior depends entirely on correctness of shared fast-path primitive.

### `sources/base-system/glibc/sysdeps/htl/sem-wait.c`
- **Purpose & integration:** Untimed semaphore wait wrapper.
- **Key config/deps:** Delegates to `__sem_timedwait_internal(..., CLOCK_REALTIME, NULL)`.
- **Risks/study notes:** Full semantics inherited from timedwait engine.

### `sources/base-system/glibc/sysdeps/htl/sem-waitfast.c`
- **Purpose & integration:** Lock-free fast decrement attempt used by wait/trywait paths.
- **Key config/deps:** CAS loop over encoded semaphore count (64-bit or 32-bit); `definitive_result` controls retry policy.
- **Risks/study notes:** Small but critical primitive; any CAS/mask bug cascades to all semaphore ops.

### `sources/base-system/glibc/sysdeps/htl/stdio-lock.h`
- **Purpose & integration:** Defines stdio lock type/macros on HTL using recursive libc locks and cleanup-region wrappers.
- **Key config/deps:** `_IO_lock_t` via `__libc_lock_define_recursive`; `_IO_acquire_lock/_IO_release_lock` macros integrate `_IO_funlockfile` cleanup.
- **Risks/study notes:** Macro expansion/cancellation integration must stay consistent with `libc-lock.h` overrides.

### `sources/base-system/glibc/sysdeps/htl/thrd_current.c`
- **Purpose & integration:** C11 `thrd_current` implementation under HTL.
- **Key config/deps:** Returns `__pthread_self()` when loader thread table exists; otherwise `0`.
- **Risks/study notes:** Early-init/no-thread-runtime path returns null thread id sentinel.

### `sources/base-system/glibc/sysdeps/htl/timer_routines.c`
- **Purpose & integration:** POSIX timer helper runtime: timer/thread pools, queueing, worker thread loop, fork reinit, delivery (`SIGEV_*`).
- **Key config/deps:** Global arrays `thread_array`, `__timer_array`; mutex/once; list helpers; thread lifecycle helpers; timer expiry scheduling; atfork registration.
- **Risks/study notes:** Large concurrency-heavy subsystem; queue ordering, thread replacement on forced termination, and fork reinitialization are key study areas.

### `sources/base-system/glibc/sysdeps/htl/timer_routines.h`
- **Purpose & integration:** HTL-specific fast comparator for `pthread_attr_t` equality used by timer thread matching.
- **Key config/deps:** Inline field-by-field comparison of internal `struct __pthread_attr`.
- **Risks/study notes:** Depends on direct internal layout access; fragile if attr internals evolve without updating comparator.

