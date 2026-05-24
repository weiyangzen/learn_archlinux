# Research: sources/base-system/glibc/sysdeps/x86/nptl/bits/pthreadtypes-arch.h

Source group: `group-003227-d6e7d5c667f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/x86/nptl/bits/pthreadtypes-arch.h`

- **Purpose**: Defines x86 architecture-specific ABI sizes/alignment-related macros for pthread public types (`pthread_mutex_t`, `pthread_attr_t`, `pthread_rwlock_t`, etc.) used by glibc/NPTL headers.
- **Important symbols/config**:
  - Size macros: `__SIZEOF_PTHREAD_MUTEX_T`, `__SIZEOF_PTHREAD_ATTR_T`, `__SIZEOF_PTHREAD_RWLOCK_T`, `__SIZEOF_PTHREAD_BARRIER_T`, plus attr/cond variants.
  - Architecture split:
    - `__x86_64__ && __WORDSIZE==64` (native x86_64 LP64)
    - `__x86_64__ && __WORDSIZE!=64` (x32 ABI case)
    - non-`__x86_64__` (i386)
  - `__LOCK_ALIGNMENT`, `__ONCE_ALIGNMENT` are defined but empty on this target.
  - i386-only calling convention tweak: `__cleanup_fct_attribute __attribute__((__regparm__(1)))`.
- **Dependencies**:
  - Direct: `<bits/wordsize.h>`.
  - Indirect: consumed by pthread type declarations in glibc headers that must match internal struct definitions.
- **Integration role**:
  - This file is a core ABI contract layer: compile-time sizes here must stay consistent with internal structs and initializers in arch-specific NPTL headers/objects.
- **Risks**:
  - Any size mismatch with actual internal layout can cause ABI breakage, memory corruption, or failed static initializers across shared-library boundaries.
  - x32 path is easy to overlook; changing only LP64 values would silently break that ABI variant.
- **Study notes**:
  - Track alongside `struct_mutex.h`, `struct_rwlock.h`, and pthread public typedef headers to verify size/layout coherence.
  - Treat these macros as externally observable ABI, not implementation-only constants.

## `sources/base-system/glibc/sysdeps/x86/nptl/bits/struct_mutex.h`

- **Purpose**: Declares internal x86 layout of `struct __pthread_mutex_s` and provides architecture-specific static initializer macro.
- **Important symbols/config**:
  - Fields: `__lock`, `__count`, `__owner`, `__kind`, plus arch-dependent `__nusers`, `__spins`, reserved fields, and wait-list linkage.
  - ABI-critical comment: `__kind` must remain at its position for static initializer compatibility.
  - Arch split:
    - x86_64 uses `__pthread_list_t __list` and sets `__PTHREAD_MUTEX_HAVE_PREV 1`.
    - i386 uses union of spin-data and `__pthread_slist_t`, with `__PTHREAD_MUTEX_HAVE_PREV 0`.
  - Initializer macro: `__PTHREAD_MUTEX_INITIALIZER(__kind)` emits raw field sequence matching layout.
- **Dependencies**:
  - Requires definitions of `__pthread_list_t` / `__pthread_slist_t` from surrounding pthread internal headers.
  - Coupled to size macros in `pthreadtypes-arch.h`.
- **Integration role**:
  - Backend representation for public `pthread_mutex_t`; lock algorithms and futex paths rely on exact field offsets/layout.
- **Risks**:
  - Reordering or resizing fields breaks binary compatibility and static initializers in existing binaries.
  - The union-based i386 layout increases risk of subtle aliasing/interpretation bugs if touched.
- **Study notes**:
  - Verify field offsets against assembly/C fast paths.
  - Confirm initializer expansions match zeroed/expected state transitions in mutex initialization code.

## `sources/base-system/glibc/sysdeps/x86/nptl/bits/struct_rwlock.h`

- **Purpose**: Defines internal architecture-specific rwlock structure (`__pthread_rwlock_arch_t`) and static initializer.
- **Important symbols/config**:
  - Core counters/futex words: `__readers`, `__writers`, `__wrphase_futex`, `__writers_futex`.
  - Arch-dependent trailing layout:
    - x86_64: `__cur_writer`, `__shared`, padding (`__pad1`, `__pad2` as `unsigned long`), `__flags` at fixed ABI position.
    - i386: compact byte fields for `__flags/__shared/pads`, then `__cur_writer`.
  - ABI-critical note: `__flags` position must remain fixed.
  - Initializer macro: `__PTHREAD_RWLOCK_INITIALIZER(__flags)` with arch-specific field order.
- **Dependencies**:
  - Consumed by pthread rwlock implementation and public type wrappers; must align with type-size macros from arch pthread type headers.
- **Integration role**:
  - Serves as concrete storage contract for rwlock state machine and futex synchronization paths.
- **Risks**:
  - Moving `__flags` or changing padding/field types can break ABI and static initializers.
  - Cross-arch differences make backports/refactors error-prone if assumptions from one layout leak into another.
- **Study notes**:
  - Map each field to rwlock algorithm phases (reader/writer counts and futex wait points).
  - Check that initialization and runtime code use architecture-appropriate field widths/order.

