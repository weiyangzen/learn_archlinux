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
