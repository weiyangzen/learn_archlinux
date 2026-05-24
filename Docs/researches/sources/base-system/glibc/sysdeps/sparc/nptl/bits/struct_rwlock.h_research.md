# Research: sources/base-system/glibc/sysdeps/sparc/nptl/bits/struct_rwlock.h

Source group: `group-003030-e451594be0b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/sparc/nptl/bits/struct_rwlock.h`

### Purpose
Defines the SPARC architecture-specific internal layout of `pthread_rwlock_t` (`struct __pthread_rwlock_arch_t`) for glibc NPTL, including ABI-stable field ordering and static initializer macros for 32-bit vs 64-bit word size.

### Important symbols / configuration
- `struct __pthread_rwlock_arch_t`
  - Core state fields: `__readers`, `__writers`, `__wrphase_futex`, `__writers_futex`.
  - Extra reserved/padding fields: `__pad3`, `__pad4`, plus architecture-width-specific pads.
  - Ownership/sharing metadata: `__cur_writer`, `__shared`.
  - `__flags` has an explicit ABI constraint: must remain at its current struct position.
- `__WORDSIZE` controls layout split:
  - `__WORDSIZE == 64`: wider pad fields (`unsigned long int __pad1/__pad2`), `__flags` as `unsigned int`.
  - Else (32-bit): byte-sized pad/shared/flags block before `__cur_writer`.
- `__PTHREAD_RWLOCK_INITIALIZER(__flags)`
  - Expands to positional zero-initialization plus provided flags.
  - Different argument ordering/count for 64-bit vs 32-bit to match exact struct layout.

### Dependencies
- Compile-time dependence on `__WORDSIZE` (from glibc/toolchain headers).
- Consumed by NPTL rwlock implementation and pthread public type definitions requiring exact binary representation.
- No function logic here; strictly data layout contract.

### Integration role
This header is part of SPARC `sysdeps` and participates in architecture-specific ABI for pthread rwlocks. It bridges:
- user-visible static initializers (`PTHREAD_RWLOCK_INITIALIZER` path),
- internal runtime locking/futex logic that reads/writes these fields.

Any mismatch with implementation files or other headers would break lock behavior or ABI compatibility.

### Risks
- **ABI break risk**: moving/retyping `__flags` or changing field order/size breaks binary compatibility (explicitly warned in comments).
- **Initializer drift**: if struct changes but `__PTHREAD_RWLOCK_INITIALIZER` is not updated exactly, static rwlocks become misinitialized.
- **Cross-wordsize subtlety**: 32/64-bit layouts differ significantly; bugs may appear only on one ABI variant.

### Study notes
- Treat this as an ABI definition, not an optimization target.
- To understand semantics of each counter/futex field, pair with SPARC/NPTL rwlock operation code (`pthread_rwlock_*` and low-level lock/futex paths).
- Verify how `__flags` values are defined elsewhere (rwlock kinds, preference policies) to map initializer usage to runtime behavior.

