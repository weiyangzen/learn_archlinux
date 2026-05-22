# Chunk Research: `ChangeLog.nptl` (chunk-81bf9864b67c-00002-of-00002)

## Scope
- Source: `sources/base-system/glibc/ChangeLog.old/ChangeLog.nptl`
- Byte range: `262144-513882`
- Content type: historical changelog entries (not implementation source)
- Observed date span in this chunk: **2004-08-30 down to 2002-10-04**
- Chunk begins mid-entry (first line starts with `thread_cond_destroy.c (__pthread_cond_destroy)`), so opening context is in chunk `...00001-of-00002`.

## High-Level Themes
- Core NPTL stabilization period focused on:
  - condvar/futex correctness
  - cancellation and unwind integration
  - rwlock/mutex/sem correctness under contention and timeout edge cases
  - symbol-versioning and compatibility paths
  - architecture bring-up/port parity (i386, x86_64, ia64, s390, sh, sparc, powerpc, alpha)
  - rapid test-suite expansion (`tst-*` additions across most subsystems)

## Visible APIs / Config / Data Surfaces

### Public APIs explicitly touched
- Condition variable APIs:
  - `pthread_cond_init/destroy/wait/timedwait/signal/broadcast`
  - `pthread_condattr_setclock`, `pthread_condattr_getclock`
- RW lock APIs:
  - `pthread_rwlock_rdlock/wrlock/unlock/timedrdlock/timedwrlock`
- Mutex APIs:
  - `pthread_mutex_*`, `pthread_mutexattr_*`
- Cancellation and lifecycle APIs:
  - `pthread_cancel`, `pthread_join`, `pthread_timedjoin_np`, `pthread_once`
- Affinity and clock APIs:
  - `pthread_getaffinity_np`, `pthread_setaffinity_np`
  - `pthread_attr_getaffinity_np`, `pthread_attr_setaffinity_np`
  - `pthread_getcpuclockid`
- Semaphore APIs:
  - `sem_init/destroy/getvalue/open/unlink/post/wait/trywait/timedwait`
- Timer/message queue surfaces:
  - `timer_create/delete/gettime/settime/getoverrun`
  - `mq_notify` and related limits/macros

### ABI/versioning surfaces
- Repeated `Versions` updates and symbol moves across `GLIBC_2.0`, `GLIBC_2.1`, `GLIBC_2.2`, `GLIBC_2.3.2`, `GLIBC_2.3.3`, and private exports.
- Introduction/refinement of compat symbol paths for old/new condvar interfaces:
  - `old_pthread_cond_*`
  - `__pthread_cond_*_2_0`
  - dual exports like `pthread_cond_*@GLIBC_2.0` and `pthread_cond_*@@GLIBC_2.3.2`

### Internal config/data model changes visible in log
- `pthread_cond_t` internal layout repeatedly changed:
  - fields like `__clock`, `__futex`, `__broadcast_seq`, `__mutex`, waiter counters
  - bit encoding in condattr value (`COND_CLOCK_BITS`)
- `struct pthread` evolution:
  - reordering hot fields (`tid`, cleanup-related fields, cancel state bits)
  - additions like `pid`, `reported_guardsize`, resolver state, multiple-threads markers
- `pthread_mutex_t`/`pthread_rwlock_t` internals:
  - ownership semantics shift to TID-based tracking
  - addition/use of fields like `__nusers` and `__writer` type/layout corrections
- Type/opaque-ness adjustments:
  - `pthread_t` made opaque/non-integer in affected headers
  - `sem_t` representation hiding and internal struct routing through internal headers
- Constant/feature macro exposure updates:
  - `_POSIX_CLOCK_SELECTION`, `_POSIX_MONOTONIC_CLOCK`, `_POSIX_MESSAGE_PASSING`, `_POSIX_THREAD_PRIORITY_SCHEDULING`
  - `MQ_PRIO_MAX`, `TTY_NAME_MAX`, `LOGIN_NAME_MAX`

## Control Flow and Behavioral Changes (inferred from changelog text)

### Condvar/wakeup flow
- Multiple fixes to condvar wait/timedwait cleanup paths, lock release/reacquire ordering, and destruction race behavior.
- `pthread_cond_destroy` path tightened to return `EBUSY` when waiters still pending and to coordinate with waiter decrement/signaling.
- Futex word handling migrated away from sequence-low-word shortcuts toward dedicated `__futex` tracking.

### Futex requeue strategy
- Cross-arch shift from `FUTEX_REQUEUE` to `FUTEX_CMP_REQUEUE` with compare value plumbing (`val` parameter) and fallback wake-all behavior on errors.
- Implies stronger correctness constraints around requeue races.

### Cancellation/unwind flow
- Progressive migration toward exception-based cleanup/unwind:
  - new unwind/cleanup files, hidden aliases, jmpbuf-unwind per-arch variants
  - forced-unwind requirements enforced in configure for some builds
- Cancelability windows adjusted around blocking operations (`join`, `timedjoin`, sem waits, syscall wrappers).
- Signal handling for cancel/timer (`SIGCANCEL`, `SIGTIMER`) repeatedly tightened.

### Thread creation / TLS / clone behavior
- `clone` flag logic changed several times (`CLONE_STOPPED`, `CLONE_SYSVSEM`, detach behavior, stop/resume synchronization).
- `set_tid_address` integration and `tid/pid` handling reworked; transition from `tkill` preference toward `tgkill` when available.
- Stack/TLS allocation and alignment logic repeatedly refined, including cached stack reuse, guardsize reporting, static TLS init, and arch map flags.

### Atfork and helper-thread behavior
- `fork/register-atfork/unregister-atfork` underwent major rewrites and lockless/refcount signaling changes.
- Timer helper thread lifecycle/signaling and failure-mode handling updated in several passes.

## Dependency and Coupling Map
- Strong kernel coupling:
  - futex syscall behavior and operands
  - `clone`/`set_tid_address`/`tgkill`/`tkill` behavior
  - timer and signal syscall variants
- Strong architecture coupling:
  - many assembly/sysdep implementations per architecture with repeated semantic alignment work
- Build-system coupling:
  - Makefile rules and CFLAGS for unwind/exceptions/cancellation wrappers are integral to behavior
- ABI coupling:
  - symbol version scripts and compat aliases directly govern runtime compatibility
- Test coupling:
  - large number of newly added regression tests indicates behavior validation depends heavily on suite coverage

## Risks Identified from This Chunk
- ABI risk:
  - frequent symbol-version and struct layout transitions (especially condvars) increase binary-compat risk if mixed artifacts are used.
- Concurrency race risk:
  - condvar destroy/wait/signaling and futex requeue changes target race-prone logic; regressions here are severe (deadlock/lost wakeup).
- Cancellation safety risk:
  - moving cancellation boundaries and unwind behavior can leak locks/resources or mis-handle cleanup if any path is missed.
- Architecture skew risk:
  - parallel edits across many assembly backends can drift semantically and diverge behavior by architecture.
- Semantic drift from repeated rewrites:
  - subsystems like low-level lock/sem/cond and atfork were rewritten multiple times in this interval.

## Unresolved Cross-Chunk References
- Opening entry is truncated at chunk boundary:
  - starts in prior chunk; complete rationale/file list for that first change is not fully visible here.
- Many entries use shorthand `Likewise.`:
  - full per-file specifics require nearby bullets or earlier lines, sometimes likely in previous chunk segment.
- Bug/report references and release notes:
  - IDs and reports (`BZ #284`, “Reported by ...”, `nptl 0.2/0.3 released`) lack full diagnostic context in this chunk alone.
- Some major migrations are only partially reconstructable here:
  - e.g., condvar ABI compatibility split, cancellation wrapper introduction/removal waves, port bootstrap sequences.

## Researcher Notes for Merge Stage
- This chunk is heavily implementation-significant despite being changelog text; it captures behavior/ABI transitions that should be preserved in final per-file synthesis.
- Merge should explicitly stitch:
  - condvar ABI/version timeline
  - cancellation/unwind timeline
  - futex requeue model changes
  - per-arch bring-up and later convergence passes
- Do not infer exact final code state from any single entry; treat as timeline deltas requiring aggregation across both chunks.
