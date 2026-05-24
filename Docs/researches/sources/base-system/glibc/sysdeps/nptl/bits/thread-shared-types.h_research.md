# Research: sources/base-system/glibc/sysdeps/nptl/bits/thread-shared-types.h

Source group: `group-002840-a9e780f30203`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/nptl/bits/pthreadtypes-arch.h`

- **Purpose**: Generic architecture-dependent size/alignment contract for pthread public types; feeds opaque type layouts without exposing internals.
- **Important symbols/config**: `__SIZEOF_PTHREAD_*` macros, `__LOCK_ALIGNMENT`, `__ONCE_ALIGNMENT`, `__WORDSIZE` split (`64` vs non-`64`) for key object sizes.
- **Dependencies**: Includes `<bits/wordsize.h>` only; consumed by `thread-shared-types.h`.
- **Integration role**: Acts as the ABI “dimensions” layer used by unions in `pthreadtypes.h` and internal structs in `thread-shared-types.h`.
- **Risks**: Any size/alignment mismatch vs real struct definitions breaks ABI and static initializers across libc/user binaries.
- **Study notes**: Verify coherence with `struct_mutex.h`, `struct_rwlock.h`, and `__pthread_cond_s` effective size on LP32/LP64.

## `sources/base-system/glibc/sysdeps/nptl/bits/pthreadtypes.h`

- **Purpose**: Defines common pthread typedefs (opaque unions/scalars) for public API surface.
- **Important symbols/config**: `pthread_t`, `pthread_mutex_t`, `pthread_cond_t`, `pthread_attr_t`, `pthread_key_t`, `pthread_once_t`, plus gated `pthread_rwlock_*`, `pthread_spinlock_t`, `pthread_barrier_*`.
- **Feature gating**: `__USE_UNIX98`, `__USE_XOPEN2K` decide availability of rwlocks/spinlocks/barriers.
- **Dependencies**: Pulls `<bits/thread-shared-types.h>` for internal structs/macros and size constants from arch header chain.
- **Integration role**: Bridges internal NPTL structs (`__pthread_mutex_s`, `__pthread_cond_s`, `__pthread_rwlock_arch_t`) into stable user-visible opaque types with fixed size/alignment.
- **Risks**: ABI fragility from union `__size`/`__align` changes; conditional exposure must match headers/features expected by callers.
- **Study notes**: Track how compile-time feature macros alter API and binary compatibility for consumers.

## `sources/base-system/glibc/sysdeps/nptl/bits/struct_mutex.h`

- **Purpose**: Generic internal layout for mutex object used by POSIX pthread mutexes and C11 `mtx_t`.
- **Important symbols/config**: `struct __pthread_mutex_s` fields (`__lock`, `__count`, `__owner`, `__nusers`, `__kind`, `__spins`, wait-list), `__PTHREAD_MUTEX_HAVE_PREV`, `__PTHREAD_MUTEX_INITIALIZER(__kind)`.
- **ABI-sensitive details**: Comment explicitly requires `__kind` fixed position for static initializer compatibility; LP32/LP64 field arrangement differs.
- **Dependencies**: Relies on `__WORDSIZE`, `__LOCK_ALIGNMENT`, and list types from `thread-shared-types.h`.
- **Integration role**: Underpins `pthread_mutex_t` union data member in `pthreadtypes.h` and static init macro behavior.
- **Risks**: Reordering or resizing fields can break mutex initialization semantics and binary compatibility; destroy path mutates `__kind` to `-1` (state transition sensitivity).
- **Study notes**: Compare initializer macro expansions against struct layout per word size to validate ABI correctness.

## `sources/base-system/glibc/sysdeps/nptl/bits/struct_rwlock.h`

- **Purpose**: Generic internal layout for pthread read-write lock state.
- **Important symbols/config**: `struct __pthread_rwlock_arch_t` counters/futex words, embedded flag/shared bytes, `__cur_writer`; `__PTHREAD_RWLOCK_INITIALIZER(__flags)`.
- **Endian sensitivity**: Byte order (`__BYTE_ORDER`) controls placement of `__flags`/`__shared` and initializer argument order.
- **Dependencies**: Includes `<bits/endian.h>`; consumed via `thread-shared-types.h` and exposed through `pthread_rwlock_t` in `pthreadtypes.h`.
- **Integration role**: Provides fixed 32-byte generic rwlock representation across LP32/LP64 while preserving ABI-required `FLAGS` position semantics.
- **Risks**: Endianness mistakes would corrupt lock flags/shared semantics; initializer ordering is a common subtle ABI/runtime bug source.
- **Study notes**: Validate big-endian/little-endian static initializer mapping against field offsets.

## `sources/base-system/glibc/sysdeps/nptl/bits/thread-shared-types.h`

- **Purpose**: Central shared internal threading type layer for POSIX + C11 primitives; ties arch sizing, internal structs, and common helper types together.
- **Important symbols/config**: Required `__SIZEOF_PTHREAD_*` contract list, `__LOCK_ALIGNMENT`, `__ONCE_ALIGNMENT`, internal list types (`__pthread_list_t`, `__pthread_slist_t`), `struct __pthread_cond_s`, `__once_flag`, `__ONCE_FLAG_INIT`.
- **Dependencies**: Includes `<bits/pthreadtypes-arch.h>`, `<bits/atomic_wide_counter.h>`, `<bits/struct_mutex.h>`, `<bits/struct_rwlock.h>`.
- **Integration role**: Supplies internal struct definitions consumed by `pthreadtypes.h` unions and static initialization macros across libc threading interfaces.
- **Risks**: This is a convergence point; inconsistencies between required size macros and included struct definitions propagate ABI breakage broadly.
- **Study notes**: `__pthread_cond_s` uses wide atomic counters and generation arrays; check its size/alignment against `__SIZEOF_PTHREAD_COND_T` and lock-alignment macro effects.

