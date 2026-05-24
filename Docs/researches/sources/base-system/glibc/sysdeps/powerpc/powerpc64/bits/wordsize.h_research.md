# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/bits/wordsize.h

Source group: `group-002946-ce53b54b6127`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/bits/wordsize.h`

### Purpose
Defines ABI-width macros for PowerPC builds in glibc, selecting 64-bit vs 32-bit model from compiler predefines. This is a low-level architecture contract header consumed by other glibc headers.

### Important symbols / configuration
- `__WORDSIZE`
  - Set to `64` when `__powerpc64__` is defined.
  - Otherwise set to `32`.
- `__WORDSIZE32_SIZE_ULONG` = `0` (32-bit path)
- `__WORDSIZE32_PTRDIFF_LONG` = `0` (32-bit path)
- `__WORDSIZE_TIME64_COMPAT32` = `1` (always)

Interpretation from values:
- `..._SIZE_ULONG` / `..._PTRDIFF_LONG` being `0` indicate 32-bit mode does **not** use `unsigned long` / `long` as size/pointer-difference carrier in the compatibility mapping expected by glibc internals.
- `__WORDSIZE_TIME64_COMPAT32=1` signals 32-bit compatibility considerations for 64-bit time handling.

### Dependencies
- Relies on compiler predefined macro: `__powerpc64__`.
- No direct includes here, but this file is typically included transitively by glibc public/internal headers that branch on `__WORDSIZE` and time ABI flags.

### Integration role
Acts as an architecture-specific selector under `sysdeps` for PPC64 targets. It feeds compile-time decisions for:
- type layout assumptions,
- ABI-sensitive struct/typedef exposure,
- time-related compatibility behavior across 32/64-bit interfaces.

### Risks
- Incorrect compiler target or missing `__powerpc64__` define would select wrong ABI width, causing subtle ABI breakage.
- Consumers may over-assume semantics of `__WORDSIZE32_*` flags; wrong interpretation can break cross-arch portability.
- Time64 compatibility macro is globally set here; mismatched expectations in downstream code can produce mixed ABI behavior.

### Study notes
- Verify where `__WORDSIZE32_SIZE_ULONG`, `__WORDSIZE32_PTRDIFF_LONG`, and `__WORDSIZE_TIME64_COMPAT32` are consumed in nearby glibc headers to confirm ABI impact.
- Cross-check with other arch `bits/wordsize.h` variants to understand glibc’s normalization strategy for 32-bit compatibility and time64 transition.

