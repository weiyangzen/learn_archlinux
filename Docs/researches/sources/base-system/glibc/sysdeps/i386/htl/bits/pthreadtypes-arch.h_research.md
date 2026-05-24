# Research: sources/base-system/glibc/sysdeps/i386/htl/bits/pthreadtypes-arch.h

Source group: `group-002714-097848adc565`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/i386/htl/bits/pthreadtypes-arch.h`

### Purpose
Defines **architecture-specific pthread object size/alignment constants** for the Hurd i386 HTL port in glibc.  
This header contributes ABI-relevant layout metadata used by generic pthread type definitions.

### Important symbols / configuration
- Size macros (bytes) for opaque pthread types:
  - `__SIZEOF_PTHREAD_MUTEX_T 32`
  - `__SIZEOF_PTHREAD_ATTR_T 32`
  - `__SIZEOF_PTHREAD_RWLOCK_T 28`
  - `__SIZEOF_PTHREAD_BARRIER_T 24`
  - `__SIZEOF_PTHREAD_MUTEXATTR_T 16`
  - `__SIZEOF_PTHREAD_COND_T 20`
  - `__SIZEOF_PTHREAD_CONDATTR_T 8`
  - `__SIZEOF_PTHREAD_RWLOCKATTR_T 4`
  - `__SIZEOF_PTHREAD_BARRIERATTR_T 4`
  - `__SIZEOF_PTHREAD_ONCE_T 8`
- Alignment hooks:
  - `__LOCK_ALIGNMENT`
  - `__ONCE_ALIGNMENT`
  - Both are defined empty here (no extra arch-specific alignment constraint injected by this file).

### Dependencies
- Guarded by `_BITS_PTHREADTYPES_ARCH_H`.
- Consumed by glibc pthread type plumbing (e.g., `bits/pthreadtypes.h` path hinted by end comment), where these constants shape opaque public types.

### Integration role
Acts as the i386+HTL specialization point in `sysdeps`; generic pthread headers rely on these values to keep binary interfaces stable for this target.

### Risks
- **ABI break risk** if any `__SIZEOF_*` value changes without coordinated libc-wide transition.
- Mismatch between these constants and internal struct implementations would cause memory corruption or silent runtime faults.
- Empty alignment macros assume default alignment is sufficient for this target; changing that assumption requires careful cross-header updates.

### Study notes
- This file is purely declarative ABI metadata (no logic).
- Most useful follow-up is to trace where each `__SIZEOF_PTHREAD_*` is used in pthread typedefs and static initializers to verify consistency across HTL i386.

