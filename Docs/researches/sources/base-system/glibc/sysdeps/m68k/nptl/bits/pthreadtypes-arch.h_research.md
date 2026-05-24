# Research: sources/base-system/glibc/sysdeps/m68k/nptl/bits/pthreadtypes-arch.h

Source group: `group-002782-026c9c8bdd3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/m68k/nptl/bits/pthreadtypes-arch.h`

### Purpose
Architecture-specific ABI contract for m68k NPTL pthread object layouts in glibc.  
It defines fixed sizes and alignment requirements used by higher-level pthread type declarations.

### Important symbols / configuration
- Size macros:
  - `__SIZEOF_PTHREAD_ATTR_T 36`
  - `__SIZEOF_PTHREAD_MUTEX_T 24`
  - `__SIZEOF_PTHREAD_MUTEXATTR_T 4`
  - `__SIZEOF_PTHREAD_COND_T 48`
  - `__SIZEOF_PTHREAD_CONDATTR_T 4`
  - `__SIZEOF_PTHREAD_RWLOCK_T 32`
  - `__SIZEOF_PTHREAD_RWLOCKATTR_T 8`
  - `__SIZEOF_PTHREAD_BARRIER_T 20`
  - `__SIZEOF_PTHREAD_BARRIERATTR_T 4`
- Alignment macros:
  - `__LOCK_ALIGNMENT __attribute__((__aligned__(4)))`
  - `__ONCE_ALIGNMENT __attribute__((__aligned__(4)))`
- Includes `<bits/endian.h>` (available for arch-dependent context; not directly referenced in this snippet).

### Dependencies
- Consumed by glibc pthread internal/public type machinery (`bits/pthreadtypes*.h` chain).
- Depends on compiler support for GCC-style `__attribute__((aligned))`.

### Integration role
Provides m68k-specific constants so `pthread_*` opaque types have correct binary size/alignment across libc and applications, preserving ABI compatibility.

### Risks
- Any size/alignment change is ABI-sensitive and can break binary compatibility.
- Mismatch with actual internal struct layouts would cause memory corruption or synchronization failures.
- 4-byte alignment assumptions must remain valid for supported m68k variants/toolchains.

### Study notes
- Treat this file as ABI metadata, not algorithmic logic.
- Cross-check with generic `bits/pthreadtypes.h` to see where these macros materialize into unions/opaque storage.

---

## FILE: `sources/base-system/glibc/sysdeps/m68k/nptl/bits/semaphore.h`

### Purpose
Defines m68k semaphore type storage shape for glibc and enforces include discipline (`<semaphore.h>` only).

### Important symbols / configuration
- Include guard misuse check:
  - Errors unless `_SEMAPHORE_H` is set by top-level header.
- `__SIZEOF_SEM_T 16`
- `SEM_FAILED ((sem_t *) 0)` for `sem_open` failure sentinel.
- `sem_t` definition:
  - Union with `char __size[16]` (opaque fixed storage)
  - `long int __align __attribute__((aligned(4)))` (alignment anchor)

### Dependencies
- Relies on top-level `<semaphore.h>` include path and glibc header layering.
- Uses GCC-style alignment attribute.

### Integration role
Supplies concrete `sem_t` binary representation for m68k so semaphore APIs can pass opaque objects with stable size/alignment across translation units and binaries.

### Risks
- `sem_t` size/alignment drift would break ABI and possibly shared-memory semaphore interoperability.
- `SEM_FAILED` as null pointer must stay consistent with `sem_open` contract.
- Direct inclusion of bits header is intentionally blocked; bypassing this convention can cause fragile builds.

### Study notes
- This file is type-ABI glue; behavior lives in semaphore implementation code elsewhere.
- Compare against other architectures to understand per-arch `sem_t` footprint differences and ABI constraints.

