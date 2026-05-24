# Research: sources/base-system/glibc/sysdeps/aarch64/nptl/bits/pthreadtypes-arch.h

Source group: `group-002633-c344f0a8759d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/aarch64/nptl/bits/pthreadtypes-arch.h`

- **Purpose:** Defines AArch64-specific ABI sizes/alignment macros for opaque pthread-related types used by public headers (`pthread_t` family internals in NPTL).
- **Important symbols/configuration:**
  - `__SIZEOF_PTHREAD_ATTR_T 64`
  - `__SIZEOF_PTHREAD_MUTEX_T 48`
  - `__SIZEOF_PTHREAD_COND_T 48`
  - `__SIZEOF_PTHREAD_RWLOCK_T 56`
  - Other attr/barrier size macros set to `8`/`32` as listed.
  - `__LOCK_ALIGNMENT` and `__ONCE_ALIGNMENT` are defined empty (no extra arch-specific alignment override here).
- **Dependencies:** Includes `<bits/endian.h>` and is consumed by glibc pthread type-definition headers for layout-compatible opaque unions/structs.
- **Integration role:** Hard ABI contract for AArch64 pthread object sizes; must match implementation structs and static initializers across libc and user binaries.
- **Risks:** Any size/alignment change is ABI-breaking for statically allocated pthread objects, cross-version linking, and language/runtime bindings that assume libc layout.
- **Study notes:** Treat these macros as architecture ABI constants, not tunables. Cross-check with internal structs like rwlock/mutex definitions when auditing compatibility.

## `sources/base-system/glibc/sysdeps/aarch64/nptl/bits/semaphore.h`

- **Purpose:** Defines AArch64 `sem_t` storage contract and related constants for POSIX semaphores in glibc NPTL.
- **Important symbols/configuration:**
  - Include guard enforcement: errors if included directly instead of `<semaphore.h>`.
  - `__SIZEOF_SEM_T 32`
  - `SEM_FAILED ((sem_t *) 0)` for `sem_open` failure sentinel.
  - `sem_t` as union of `char __size[32]` and `long long int __align` (opaque storage + alignment guarantee).
- **Dependencies:** Intended to be reached via public `<semaphore.h>`; depends on type visibility from that include path.
- **Integration role:** Exposes the fixed user-visible binary representation of semaphore objects while hiding internals.
- **Risks:** Changing `__SIZEOF_SEM_T` or alignment member breaks ABI and possibly shared-memory/interprocess semaphore compatibility.
- **Study notes:** Opaque union pattern is classic glibc ABI technique: size/alignment are public, semantic fields remain private.

## `sources/base-system/glibc/sysdeps/aarch64/nptl/bits/struct_rwlock.h`

- **Purpose:** Declares internal AArch64 rwlock state layout (`__pthread_rwlock_arch_t`) and initializer macro used by NPTL internals/public static init paths.
- **Important symbols/configuration:**
  - Struct fields track reader/writer counts and futex words: `__readers`, `__writers`, `__wrphase_futex`, `__writers_futex`.
  - Control/state fields: `__cur_writer`, `__shared`, `__flags`.
  - Padding/reserved fields: `__pad1`, `__pad2`, `__pad3`, `__pad4` for layout/ABI evolution.
  - `__PTHREAD_RWLOCK_INITIALIZER(__flags)` expands to zeroed state plus final flags value.
- **Dependencies:** Used by pthread rwlock type machinery; tied to futex-based rwlock implementation assumptions and size macro `__SIZEOF_PTHREAD_RWLOCK_T` from arch pthread types.
- **Integration role:** Core bridge between public opaque rwlock object storage and low-level lock algorithm state representation.
- **Risks:** Field reorder/type-size change can silently break ABI and static initializer correctness; futex-word placement must remain consistent with lock/unlock/wake code.
- **Study notes:** Verify exact struct size/alignment against `__SIZEOF_PTHREAD_RWLOCK_T` during audits; padding fields often indicate forward-compatibility planning.

