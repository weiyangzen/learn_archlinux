# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/bits/wordsize.h

Source group: `group-002863-08a7e248f551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc32/bits/wordsize.h`

### Purpose
Defines core ABI-width macros for PowerPC targets in glibc headers, selecting 32-bit vs 64-bit word size based on compiler preprocessor target macros.

### Important symbols / configuration
- `__WORDSIZE`
  - Set to `64` when `__powerpc64__` is defined.
  - Otherwise set to `32`.
- `__WORDSIZE32_SIZE_ULONG 0` (32-bit branch)
  - Indicates `unsigned long` sizing behavior relative to expected defaults for this port.
- `__WORDSIZE32_PTRDIFF_LONG 0` (32-bit branch)
  - Indicates `ptrdiff_t` is not mapped to `long` in the compatibility scheme implied by these bits headers.
- `__WORDSIZE_TIME64_COMPAT32 1`
  - Declares 32-bit compatibility handling for time64-related interfaces.

### Dependencies
- Compiler-provided architecture macro: `__powerpc64__`.
- Consumed by other glibc `bits/*` headers and libc internals that condition layout/types/ABI rules on word size and time64 compatibility.

### Integration role
Acts as a foundational configuration header in glibc’s per-arch sysdeps tree. Downstream headers and libc code use these macros to pick type definitions, structure layouts, syscall wrappers, and ABI-compatible behavior across PPC32/PPC64 builds.

### Risks
- Incorrect target macro definition (`__powerpc64__`) would mis-set ABI width and break binary compatibility.
- Changing constants here can silently alter type/layout decisions across libc headers, causing widespread ABI/runtime breakage.
- Time64 compatibility macro is especially sensitive for 32-bit user/kernel interface expectations.

### Study notes
- This file is intentionally minimal: it is a switchboard for ABI policy, not implementation logic.
- To understand impact, trace usages of `__WORDSIZE` and `__WORDSIZE_TIME64_COMPAT32` in nearby `bits/` headers and type-definition headers (e.g., size/time related typedef paths).

