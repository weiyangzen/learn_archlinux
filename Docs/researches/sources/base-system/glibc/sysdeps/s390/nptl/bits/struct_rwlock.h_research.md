# Research: sources/base-system/glibc/sysdeps/s390/nptl/bits/struct_rwlock.h

Source group: `group-003011-0010de93fc28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/s390/nptl/bits/struct_mutex.h`

**Purpose**
Defines the s390 internal layout of `struct __pthread_mutex_s` and its static initializer macro used by glibc/NPTL mutex internals.

**Important symbols / configuration**
- `struct __pthread_mutex_s` fields:
  - `__lock`: lock word (fast-path/contended state carrier).
  - `__count`: recursion/adaptive-related count storage.
  - `__owner`: owning thread id/state marker.
  - `__nusers`: user/reference count metadata.
  - `__kind`: mutex type/behavior selector; comment states fixed ABI position.
  - `__spins`, `__glibc_reserved`: tuning/reserved short fields.
  - `__list` (`__pthread_list_t`): waiter/queue linkage.
- `#define __PTHREAD_MUTEX_HAVE_PREV 1`: indicates list nodes include prev linkage.
- `__PTHREAD_MUTEX_INITIALIZER(__kind)`: positional static initializer matching this exact field order.

**Dependencies**
- Depends on definition of `__pthread_list_t` from surrounding pthread internal headers.
- Consumed by pthread/NPTL code paths that interpret mutex internals and by static initializers in exported pthread APIs.

**Integration role**
Architecture-specific ABI contract for mutex binary layout on s390; bridges public pthread objects and internal lock/futex logic.

**Risks**
- Reordering/changing field sizes breaks ABI and static initializer compatibility.
- Moving `__kind` violates explicit compatibility guarantee.
- Modifying reserved/padding-like fields can break forward/backward compatibility assumptions.

**Study notes**
- Track all reads/writes of `__kind`, `__lock`, and `__list` in s390 NPTL code to map fast/slow paths.
- Compare with generic and other-arch `struct_mutex.h` to identify s390-specific deltas.

---

## FILE: `sources/base-system/glibc/sysdeps/s390/nptl/bits/struct_rwlock.h`

**Purpose**
Defines the s390 internal rwlock structure `__pthread_rwlock_arch_t` and static initializer for glibc pthread rwlocks.

**Important symbols / configuration**
- `struct __pthread_rwlock_arch_t` fields include:
  - `__readers`, `__writers`: reader/writer counters.
  - `__wrphase_futex`, `__writers_futex`: futex-facing synchronization words.
  - `__cur_writer`: current writer tracking.
  - `__shared`: process-shared/private mode marker.
  - `__pad1`, `__pad2`, `__pad3`, `__pad4`: reserved/alignment/ABI-stability space.
  - `__flags`: behavior flags; comment states fixed ABI position.
- `__PTHREAD_RWLOCK_INITIALIZER(__flags)`: positional initializer with `__flags` last.

**Dependencies**
- Used by NPTL rwlock implementation and static `PTHREAD_RWLOCK_INITIALIZER`-style initialization flows.
- Coupled to futex-based waiting/wakeup code via dedicated futex fields.

**Integration role**
Provides s390-specific rwlock object layout required by pthread ABI while enabling internal rwlock algorithm state tracking.

**Risks**
- Any layout/position changes (especially `__flags`) can break binary compatibility.
- Misuse of pad/reserved fields risks ABI drift across glibc versions.
- Counter/futex field semantic mismatch could cause deadlock/starvation bugs in lock algorithm code.

**Study notes**
- Follow call sites that manipulate `__wrphase_futex` and `__writers_futex` to understand phase transitions.
- Compare with non-s390 rwlock layouts to spot architecture-specific ABI constraints vs generic logic.

