# Research: sources/base-system/glibc/sysdeps/alpha/nptl/bits/struct_rwlock.h

Source group: `group-002644-069785aecfee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/alpha/nptl/bits/struct_rwlock.h`

### Purpose
Defines the Alpha-architecture internal layout for `pthread_rwlock_t` in glibc NPTL (`struct __pthread_rwlock_arch_t`) plus its static initializer macro. This is ABI-sensitive infrastructure, not public API behavior code.

### Important symbols / configuration
- `struct __pthread_rwlock_arch_t`
  - Core state fields:
    - `__readers`, `__writers`: reader/writer counters/state.
    - `__wrphase_futex`, `__writers_futex`: futex-backed wait/wake coordination words.
    - `__cur_writer`: current writer thread identifier/state.
    - `__shared`: process-shared/private attribute state.
  - Reserved/padding fields:
    - `__pad1`, `__pad2`, `__pad3`, `__pad4` for alignment/future-proofing/ABI layout stability.
  - `__flags`:
    - Explicitly documented as position-fixed for binary compatibility.
- `#define __PTHREAD_RWLOCK_INITIALIZER(__flags)`
  - Positional initializer matching the struct field order; all zeros except tail `__flags`.

### Dependencies
- Internal glibc pthread/NPTL rwlock implementation code that reads/writes these fields.
- Linux futex-based synchronization paths (implied by `*_futex` members).
- Architecture-specific ABI contracts for Alpha (`sysdeps/alpha/...`).

### Integration role
This header is a low-level contract between:
1. rwlock algorithms in NPTL,
2. architecture-specific object layout/size/alignment,
3. static initialization sites using `__PTHREAD_RWLOCK_INITIALIZER`.
Any mismatch breaks lock semantics or ABI compatibility across libc/user binaries.

### Risks
- **ABI break risk (high):** reordering/removing/changing field types (especially `__flags` position) can break existing binaries.
- **Initializer coupling risk:** struct layout and macro must remain synchronized; drift causes incorrect runtime state.
- **Concurrency correctness risk:** misinterpreting futex/state fields in other code can create deadlocks/starvation.
- **Portability risk:** Alpha-specific structure should not be assumed equivalent to other architectures.

### Study notes
- Treat this as an ABI definition first, algorithm detail second.
- When researching rwlock behavior, pair this file with Alpha NPTL rwlock operation code (`pthread_rwlock_*` and low-level lock/futex paths) to map each field to transitions.
- The explicit compatibility note on `__flags` is a key maintenance constraint and likely tied to historical glibc symbol/ABI stability guarantees.

