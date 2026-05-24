# Research: sources/base-system/glibc/sysdeps/mips/nptl/bits/pthreadtypes-arch.h

Source group: `group-002837-cda3db1665f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/mips/nptl/bits/pthreadtypes-arch.h`

- **Purpose**: Defines MIPS-specific size/alignment constants for opaque pthread-related types used by glibc/NPTL ABI.
- **Important symbols/config**:
  - `_MIPS_SIM == _ABI64` selects 64-bit ABI layouts.
  - Size macros: `__SIZEOF_PTHREAD_ATTR_T`, `__SIZEOF_PTHREAD_MUTEX_T`, `__SIZEOF_PTHREAD_RWLOCK_T`, `__SIZEOF_PTHREAD_BARRIER_T`.
  - Fixed-size macros across ABIs: `__SIZEOF_PTHREAD_MUTEXATTR_T`, `__SIZEOF_PTHREAD_COND_T`, `__SIZEOF_PTHREAD_CONDATTR_T`, `__SIZEOF_PTHREAD_RWLOCKATTR_T`, `__SIZEOF_PTHREAD_BARRIERATTR_T`.
  - `__LOCK_ALIGNMENT`, `__ONCE_ALIGNMENT` are defined but empty (platform does not request extra alignment here).
- **Dependencies**:
  - Includes `<bits/endian.h>`.
  - Relies on toolchain-provided MIPS ABI macros (`_MIPS_SIM`, `_ABI64`).
- **Integration role**:
  - Feeds generic pthread type definitions so public `pthread_*` opaque objects have correct binary size on MIPS.
  - Supports cross-object ABI compatibility between libc and user binaries.
- **Risks**:
  - Any size change is ABI-breaking for statically allocated pthread objects.
  - Silent mismatch between these sizes and internal struct definitions would corrupt synchronization primitives.
- **Study notes**:
  - Correlate each `__SIZEOF_*` macro with corresponding internal arch structs (`struct_mutex.h`, `struct_rwlock.h`) to verify exact packing expectations.

### `sources/base-system/glibc/sysdeps/mips/nptl/bits/semaphore.h`

- **Purpose**: MIPS arch definition of `sem_t` storage size and alignment for POSIX semaphores.
- **Important symbols/config**:
  - Header guard enforces inclusion through `<semaphore.h>` (`#error` on direct include).
  - `_MIPS_SIM == _ABI64` chooses `__SIZEOF_SEM_T` as `32`, else `16`.
  - `SEM_FAILED` is defined as `((sem_t *) 0)`.
  - `sem_t` is an opaque union with `char __size[...]` and `long int __align`.
- **Dependencies**:
  - Depends on `_MIPS_SIM` and `_ABI64`.
  - Consumed by higher-level semaphore APIs in glibc.
- **Integration role**:
  - Guarantees user-visible `sem_t` has ABI-stable size/alignment while hiding internals.
- **Risks**:
  - Changing `__SIZEOF_SEM_T` breaks ABI and may invalidate shared-memory semaphore layouts.
  - `SEM_FAILED` as null pointer is conventional but callers must still check `errno` for cause.
- **Study notes**:
  - Compare with semaphore internal implementation to ensure opaque storage remains sufficient for both private and process-shared semantics.

### `sources/base-system/glibc/sysdeps/mips/nptl/bits/struct_mutex.h`

- **Purpose**: Declares MIPS internal layout of `struct __pthread_mutex_s` and static initializer macro.
- **Important symbols/config**:
  - Fields: `__lock`, `__count`, `__owner`, `__kind`, plus ABI-specific user/spin/list fields.
  - Critical ABI comment: `__kind` position must not move (static initializer compatibility).
  - `_ABI64` path uses `__pthread_list_t __list` and sets `__PTHREAD_MUTEX_HAVE_PREV 1`.
  - non-`_ABI64` path uses union of `int __spins` and `__pthread_slist_t __list`, `__PTHREAD_MUTEX_HAVE_PREV 0`.
  - `__PTHREAD_MUTEX_INITIALIZER(__kind)` differs by ABI to match struct layout.
- **Dependencies**:
  - Requires definitions of `__pthread_list_t` / `__pthread_slist_t` from surrounding pthread internals.
  - Controlled by `_MIPS_SIM == _ABI64`.
- **Integration role**:
  - Core internal mutex representation used by pthread locking fastpaths and futex-based logic.
  - Static initializer macro must exactly match struct order for `PTHREAD_MUTEX_INITIALIZER`.
- **Risks**:
  - Field reorder/size changes are high-risk ABI breaks and can misinitialize statically defined mutexes.
  - 32-bit unioned `__spins`/`__list` implies tighter packing constraints and potential subtle bugs if assumptions drift.
- **Study notes**:
  - Validate this struct size against `__SIZEOF_PTHREAD_MUTEX_T` in `pthreadtypes-arch.h` (40 for ABI64, 24 otherwise).

### `sources/base-system/glibc/sysdeps/mips/nptl/bits/struct_rwlock.h`

- **Purpose**: Defines MIPS internal rwlock structure layout and static initializer macro with ABI and endianness variants.
- **Important symbols/config**:
  - Common counters/futex words: `__readers`, `__writers`, `__wrphase_futex`, `__writers_futex`, `__pad3`, `__pad4`.
  - `_ABI64` adds wide padding plus `__cur_writer`, `__shared`, and `__flags` near tail.
  - non-`_ABI64` packs byte fields differently by `__BYTE_ORDER` to keep `__flags` at ABI-required position.
  - Comments explicitly mark `__flags` as position-sensitive for binary compatibility.
  - `__PTHREAD_RWLOCK_INITIALIZER(__flags)` has ABI/endian-specific element ordering.
- **Dependencies**:
  - Compile-time macros: `_MIPS_SIM`, `_ABI64`, `__BYTE_ORDER`, `__BIG_ENDIAN`.
  - Used by pthread rwlock internals and public static initializers.
- **Integration role**:
  - Encodes architecture-specific rwlock memory contract for fastpath state and futex interaction.
  - Endianness-specific packing preserves legacy ABI byte offsets in 32-bit mode.
- **Risks**:
  - Any shift in `__flags` offset breaks static initializer and ABI compatibility.
  - Endianness-specific layouts are easy to regress if refactored without byte-level tests.
- **Study notes**:
  - Cross-check final struct size with `__SIZEOF_PTHREAD_RWLOCK_T` (56 ABI64, 32 otherwise).
  - Inspect where `__flags` semantics are interpreted to understand why exact byte position matters.

