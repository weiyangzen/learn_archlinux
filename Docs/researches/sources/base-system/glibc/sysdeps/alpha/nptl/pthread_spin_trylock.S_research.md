# Research: sources/base-system/glibc/sysdeps/alpha/nptl/pthread_spin_trylock.S

Source group: `group-002643-311c7e2c9920`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/alpha/nptl/pthread-offsets.h`
- **Purpose**: Defines fixed field offsets used by low-level NPTL/Alpha code for pthread object internals.
- **Important symbols/config**:
  - `__PTHREAD_MUTEX_KIND_OFFSET 16`
  - `__PTHREAD_RWLOCK_FLAGS_OFFSET 48`
- **Dependencies**: Implicitly tied to internal layout of `pthread_mutex_t` / `pthread_rwlock_t` in glibc for Alpha.
- **Integration role**: Acts as ABI-sensitive glue for assembly or macro code that cannot use C `offsetof`.
- **Risks**: Any struct layout change without updating these constants causes silent memory corruption or wrong lock behavior.
- **Study notes**: Verify these values against the current Alpha pthread type definitions when auditing ABI changes.

## `sources/base-system/glibc/sysdeps/alpha/nptl/pthread_spin_lock.S`
- **Purpose**: Alpha assembly implementation of blocking spin lock acquisition (`pthread_spin_lock`).
- **Important symbols/config**:
  - Entry: `__pthread_spin_lock`
  - Export/versioning: `versioned_symbol(... pthread_spin_lock, GLIBC_2_34)` plus compat alias for `GLIBC_2_2` in `libpthread`.
  - Uses Alpha LL/SC pair: `ldl_l` + `stl_c`; barrier `mb` on success.
- **Dependencies**:
  - `shlib-compat.h` macros for symbol versioning/compatibility.
  - Alpha memory model and instruction semantics.
- **Integration role**: Provides architecture-specific fast path for NPTL spinlock primitive, consumed by POSIX thread APIs.
- **Risks**:
  - Busy-wait loop can burn CPU under contention.
  - Correctness depends on `mb` placement and LL/SC retry logic.
  - Fairness/starvation is not guaranteed.
- **Study notes**: Compare with other arch implementations for memory-order guarantees; confirm whether lock value protocol is strictly `0` unlocked / `1` locked.

## `sources/base-system/glibc/sysdeps/alpha/nptl/pthread_spin_trylock.S`
- **Purpose**: Alpha assembly implementation of non-blocking spin lock attempt (`pthread_spin_trylock`).
- **Important symbols/config**:
  - Entry: `__pthread_spin_trylock`
  - Returns `0` on success, `EBUSY` if already locked.
  - Includes `<bits/errno.h>` with `_ERRNO_H` guard trick.
  - Same symbol versioning pattern as spin_lock (`GLIBC_2_34` + compat `GLIBC_2_2`).
- **Dependencies**:
  - `shlib-compat.h`, `bits/errno.h`.
  - Alpha LL/SC instructions and memory barrier `mb`.
- **Integration role**: Supplies POSIX trylock semantics in arch-specific low-level path.
- **Risks**:
  - LL/SC store-conditional failure path loops internally (`br 0b`), so “try” is non-blocking on lock state but may still retry transiently on contention.
  - Misinterpreting return conventions could break callers.
- **Study notes**: Check callers assume errno-style return code (not `-1`/`errno`) per pthread API conventions.

## `sources/base-system/glibc/sysdeps/alpha/nptl/pthreaddef.h`
- **Purpose**: Defines Alpha-specific pthread/NPTL stack and frame defaults.
- **Important symbols/config**:
  - `ARCH_STACK_DEFAULT_SIZE` = 4 MiB
  - `ARCH_MIN_GUARD_SIZE` = 0
  - `STACK_ALIGN` = 16
  - `MINIMAL_REST_STACK` = 4096
  - `CURRENT_STACK_FRAME` = `__builtin_frame_address(0)`
- **Dependencies**: Relies on ABI-required stack alignment and compiler builtins.
- **Integration role**: Central per-arch tuning point for thread creation defaults and minimum usable stack constraints.
- **Risks**:
  - Small default/minimum values may interact poorly with deep recursion or large TLS/descriptor overhead.
  - Guard size `0` implies reduced overflow detection unless overridden elsewhere.
- **Study notes**: Cross-check where these macros feed into thread attribute initialization and guard-page setup.

## `sources/base-system/glibc/sysdeps/alpha/nptl/tls.h`
- **Purpose**: Core Alpha NPTL TLS/TCB contract: thread pointer model, DTV access, `THREAD_SELF`, and gscope synchronization helpers.
- **Important symbols/config**:
  - TLS layout: `TLS_DTV_AT_TP 1`, `TLS_TCB_AT_TP 0`
  - `tcbhead_t { dtv_t *dtv; void *__private; }`
  - Size macros: `TLS_INIT_TCB_SIZE`, `TLS_TCB_SIZE`, `TLS_PRE_TCB_SIZE`
  - Thread-pointer ops: `TLS_INIT_TP`, `TLS_DEFINE_INIT_TP`, `THREAD_DTV`, `THREAD_SELF`
  - Debug contract: `DB_THREAD_SELF` register description for `libthread_db`
  - Gscope flags and helpers:
    - `THREAD_GSCOPE_FLAG_{UNUSED,USED,WAIT}`
    - `THREAD_GSCOPE_RESET_FLAG()` uses `atomic_exchange_release` and `lll_futex_wake`
    - `THREAD_GSCOPE_SET_FLAG()` stores used + `atomic_write_barrier`
- **Dependencies**:
  - Internal headers: `dl-sysdep.h`, `dl-dtv.h`, `sysdep.h`, `nptl/descr.h`, `tcb-access.h`
  - Atomic/futex low-level primitives and compiler builtins for thread pointer access.
- **Integration role**: Defines how all Alpha glibc/NPTL code locates per-thread state, initializes TLS for new threads, and coordinates dynamic loader global-scope synchronization.
- **Risks**:
  - Extremely ABI-sensitive pointer arithmetic (`THREAD_SELF` as `tp - 1` struct).
  - Memory-ordering bugs in gscope flag handling could deadlock loader/thread interactions.
  - Tooling/debugger coupling via `DB_THREAD_SELF` can break introspection if layout/register assumptions change.
- **Study notes**:
  - Track this with `struct pthread` layout changes.
  - Validate clone/TLS init path uses `TLS_DEFINE_INIT_TP` consistently.
  - Audit futex wake path for missed wakeups under concurrent flag transitions.

