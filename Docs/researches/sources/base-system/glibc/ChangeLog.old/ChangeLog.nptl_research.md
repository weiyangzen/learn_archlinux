# Research: sources/base-system/glibc/ChangeLog.old/ChangeLog.nptl

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/ChangeLog.old/ChangeLog.nptl`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.nptl/chunk-81bf9864b67c-00001-of-00002_research.md` |
| 2 | 262144-513882 | `Docs/researches/chunks/sources/base-system/glibc/ChangeLog.old/ChangeLog.nptl/chunk-81bf9864b67c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-81bf9864b67c-00001-of-00002`

# Chunk Research: `sources/base-system/glibc/ChangeLog.old/ChangeLog.nptl` (chunk-81bf9864b67c-00001-of-00002)

## Scope
- Source file: `sources/base-system/glibc/ChangeLog.old/ChangeLog.nptl`
- Byte range analyzed: `0-262144`
- Chunk type: historical changelog text (not executable source code)
- Visible range in this chunk:
  - Starts at file header plus entries beginning `2014-02-28`.
  - Ends at `2004-08-31` in a **truncated entry** (`* p`), so continuation is in the next chunk.

## High-Level Coverage
This chunk documents NPTL/libpthread changes across roughly 2014 back to 2004, with heavy concentration in:
- build/test Makefile maintenance,
- pthread core operations (create/join/cancel, mutex/rwlock/condvar),
- semaphore and timer internals,
- low-level futex locking,
- per-architecture `sysdeps` assembly/header adjustments.

Observed density signals from this chunk:
- ~6753 lines, ~654 date headers, ~2427 bullet change lines.
- Most frequently touched files include `Makefile`, `allocatestack.c`, `pthread_create.c`, `pthreadP.h`, multiple `lowlevellock.*`, and arch-specific condvar/sem assembly files.

## Visible APIs / Interfaces
Because this is changelog prose, APIs are identified from referenced symbols/functions.

### Public / user-visible families (representative)
- Condition variable APIs:
  - `pthread_cond_init`, `pthread_cond_destroy`, `pthread_cond_wait`, `pthread_cond_timedwait`, `pthread_cond_signal`, `pthread_cond_broadcast`
  - `pthread_condattr_setclock`, `pthread_condattr_getclock`
- Mutex APIs:
  - `pthread_mutex_init`, `pthread_mutex_lock`, `pthread_mutex_trylock`, `pthread_mutex_timedlock`, `pthread_mutex_unlock`
  - `pthread_mutexattr_settype` and related mutexattr operations
- RW lock APIs:
  - `pthread_rwlock_init`, `pthread_rwlock_rdlock`, `pthread_rwlock_wrlock`, `pthread_rwlock_timedrdlock`, `pthread_rwlock_timedwrlock`, `pthread_rwlock_tryrdlock`, `pthread_rwlock_trywrlock`, `pthread_rwlock_unlock`
- Thread lifecycle/cancellation/signal APIs:
  - `pthread_create`, `pthread_join`, `pthread_cancel`, `pthread_setcancelstate`, `pthread_setcanceltype`, `pthread_kill`, `pthread_sigqueue`
  - non-portable operations such as `pthread_getattr_np`, `pthread_setname_np`, affinity variants, and setxid-related pthread wrappers
- Semaphores and timers:
  - `sem_init`, `sem_wait`, `sem_trywait`, `sem_timedwait`, `sem_post`, `sem_open`, `sem_close`, `sem_unlink`
  - `timer_create`, `timer_gettime`, `timer_settime`, `timer_getoverrun`, `timer_delete`

### Internal / ABI-facing interfaces (representative)
- NPTL internals: `__pthread_create_2_1`, `__pthread_cond_*`, `__pthread_mutex_*`, `__pthread_rwlock_*`, `__pthread_setcancel*`, `__pthread_get_minstack`
- Low-level lock/futex layer: `__lll_*` family (`__lll_lock_wait`, `__lll_unlock_wake`, timed/robust variants)
- Semaphore compat/version internals: `__new_sem_*`, `__old_sem_*`
- Versioning surface: `Versions` updates and `GLIBC_PRIVATE` mentions

## Config / Build / Data Signals

### Build/test configuration patterns seen
- Build knobs and rule mechanics in `Makefile`:
  - `generated-dirs` assignment change (`+=` vs `=`)
  - use of `$(evaluate-test)` for test rules
  - switch from `cross-compiling` gating to `run-built-tests` gating in one area
  - wrapper command changes (`host-built-program-cmd` -> `host-test-program-cmd`)
- Frequently touched flags/targets:
  - `CFLAGS-*`, `CPPFLAGS*`, `LDFLAGS-*`
  - `tests`, `tests-static`, `test-wrapper-env`, `extra-objs`, `omit-deps`, `libpthread-routines`

### Data-structure / layout evolution (from log text)
- Condition variable internals:
  - repeated changes around `pthread_cond_t` fields such as `__nwaiters` and clock-bit encoding (`COND_CLOCK_BITS`)
  - synchronized updates across several architecture-specific `bits/pthreadtypes.h`
- Thread stack/TCB/TLS-related internals:
  - `struct tcbhead_t`, stack allocation/reclamation paths (`allocatestack.c`), and TLS/header updates referenced frequently
- Robust lock plumbing:
  - references to robust list setup and kernel robust lock support checks (`__NR_set_robust_list` handling)

## Control Flow / Behavior (Inferred from Change Entries)
This file is not code, so flow is inferred from stated edits.

- Condvar wait/signal/broadcast behavior is repeatedly tuned across C and assembly paths, indicating ongoing synchronization correctness work (waiter accounting, wakeup sequencing, clock selection behavior).
- Requeue PI and futex command selection are adjusted (`USE_REQUEUE_PI`, `FUTEX_WAIT_REQUEUE_PI`, `FUTEX_CMP_REQUEUE_PI` contexts), implying lock handoff and contention-path behavior changes.
- Cancellation handling and cleanup sequencing are revised in multiple places (`cleanup_*`, cancel state/type wrappers, cancellation tests), indicating control-flow hardening for cancellation points.
- Thread creation/startup and teardown paths (`create_thread`, `start_thread`, stack management) are repeatedly touched, suggesting lifecycle race/resource fixes.
- Build-system control flow for tests evolves to better separate runnable vs non-runnable test scenarios during cross/host builds.

## Dependencies and Coupling
Strong dependency surfaces visible in this chunk:
- Linux futex subsystem and constants:
  - `FUTEX_WAIT`, `FUTEX_WAKE`, `FUTEX_PRIVATE_FLAG`, `FUTEX_WAIT_BITSET`, `FUTEX_CLOCK_REALTIME`, PI requeue/lock variants
- Kernel/syscall assumptions:
  - feature guards such as `__ASSUME_PRIVATE_FUTEX`, `__ASSUME_POSIX_TIMERS`, and explicit syscall identifiers like `__NR_set_robust_list`
- Architecture-specific coupling:
  - extensive edits under `sysdeps/unix/sysv/linux/{x86_64,i386,sh,s390,sparc,powerpc,alpha,ia64,...}`
- Runtime/glibc internals:
  - `rtld-lowlevel.h`, TLS headers, and unwind/libgcc interactions (`unwind-forcedunwind.c` include adjustments)

## Risks / Regression Themes
Potential risk themes implied by this chunk:
- Concurrency correctness risk:
  - frequent low-level condvar/futex/mutex/rwlock edits in both C and assembly are race-prone.
- ABI and compatibility risk:
  - versioned/private symbols and old/new semaphore or condvar internals can break behavior if mixed incorrectly.
- Cross-architecture drift risk:
  - parallel edits across many architecture directories increase chance of semantic mismatch.
- Build/test orchestration risk:
  - changes to test wrappers and run conditions can silently hide regressions if gating is wrong.

## Unresolved / Cross-Chunk References
- **Hard boundary truncation at end of chunk:** final entry (`2004-08-31`) is cut off at `* p`, so full file list and rationale continue in chunk `00002`.
- Many bullets use shorthand `Likewise.` and depend on preceding bullets/date blocks; some meaning requires reading adjacent entries (often across chunk boundary when a block is split).
- Bug IDs and historical context references (e.g., BZ entries) are listed without full diagnostics here; root-cause details are outside this chunk.

## Notes For Merged Per-File Research
- This chunk should be merged with `chunk-81bf9864b67c-00002-of-00002` before any final file-level synthesis.
- Do not treat this changelog as authoritative current implementation; it is a historical change narrative and must be cross-checked with current source files when deriving behavior.

### Chunk 2: `chunk-81bf9864b67c-00002-of-00002`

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
