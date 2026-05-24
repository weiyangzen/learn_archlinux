# Research: sources/base-system/glibc/sysdeps/powerpc/nptl/bits/struct_rwlock.h

Source group: `group-002853-02652a7924d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/nptl/bits/struct_mutex.h`

**Purpose**
Defines PowerPC-specific internal layout of `pthread_mutex_t` (`struct __pthread_mutex_s`) used by glibc NPTL, including ABI-stable field ordering and static initializer macros.

**Important symbols / configuration**
- `struct __pthread_mutex_s`: core mutex state fields:
  - `__lock`, `__count`, `__owner`
  - `__kind` (explicitly fixed-position for binary compatibility)
  - `__nusers`, `__spins`, reserved fields, wait-list linkage
- `#if __WORDSIZE == 64` split:
  - 64-bit uses `__pthread_list_t __list`, `__spins` as direct field, `__PTHREAD_MUTEX_HAVE_PREV 1`
  - 32-bit uses union of spin metadata and `__pthread_slist_t __list`, `__PTHREAD_MUTEX_HAVE_PREV 0`
- `__PTHREAD_MUTEX_INITIALIZER(__kind)` macro encodes per-ABI zero/default layout.

**Dependencies**
- Relies on architecture/data-model macro `__WORDSIZE`.
- Relies on thread list types `__pthread_list_t` / `__pthread_slist_t` from surrounding pthread internal headers.
- Consumed by pthread/NPTL mutex implementation code that assumes exact offsets and initializer order.

**Integration role**
Acts as ABI contract between headers, libpthread/glibc internals, and statically initialized mutex objects in user binaries. Field order and macro expansion must match low-level lock/futex code expectations.

**Risks**
- Reordering/changing `__kind` position breaks static initializer ABI.
- Any size/layout drift across 32/64-bit variants can break binary compatibility or corrupt lock state.
- Alias macro `#define __spins __data.__data_spins` on 32-bit can hide struct/union coupling complexity.

**Study notes**
- Track where `__kind` is decoded (normal/errorcheck/recursive/robust/adaptive behavior).
- Cross-check with futex wait-list usage and robust mutex handling to understand why list type differs by word size.
- Compare with other arches to isolate PowerPC-specific versus generic NPTL constraints.

---

### FILE: `sources/base-system/glibc/sysdeps/powerpc/nptl/bits/struct_rwlock.h`

**Purpose**
Defines PowerPC-specific internal rwlock layout (`struct __pthread_rwlock_arch_t`) and static initializer form for glibc NPTL read-write locks.

**Important symbols / configuration**
- `struct __pthread_rwlock_arch_t` key fields:
  - Counters/state: `__readers`, `__writers`
  - Futex words: `__wrphase_futex`, `__writers_futex`
  - Owner/control: `__cur_writer`, `__shared`, `__flags`
  - Padding fields (`__pad1`..`__pad4`) to preserve layout/alignment
- `__flags` must remain at current position for binary compatibility.
- `#if __WORDSIZE == 64` changes packing/order:
  - 64-bit stores `__flags` as `unsigned int` near tail.
  - 32-bit packs `__shared`/`__flags` as `unsigned char` before `__cur_writer`.
- `__PTHREAD_RWLOCK_INITIALIZER(__flags)` provides ABI-correct static initialization sequence.

**Dependencies**
- Depends on `__WORDSIZE` and glibc/NPTL rwlock algorithm assumptions.
- Tied to futex-based synchronization paths expecting these specific futex/state fields.

**Integration role**
Provides the architecture-level memory layout consumed by rwlock fast/slow paths and by compile-time static initializers in applications and libraries linked against glibc.

**Risks**
- Moving `__flags` or changing type widths can silently break ABI.
- Padding fields imply strict alignment/offset assumptions; “cleanup” edits are dangerous.
- Mixed-size fields on 32-bit increase risk of accidental packing/serialization mistakes in low-level code.

**Study notes**
- Map each field to rwlock state transitions (reader admission, writer handoff, phase changes).
- Inspect futex wait/wake call sites to see exact semantics of `__wrphase_futex` vs `__writers_futex`.
- Verify how `__shared` and `__flags` combine with process-shared/private behavior and rwlock attributes.

