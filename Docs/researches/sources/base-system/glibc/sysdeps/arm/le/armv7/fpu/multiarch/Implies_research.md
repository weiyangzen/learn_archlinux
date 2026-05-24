# Research: sources/base-system/glibc/sysdeps/arm/le/armv7/fpu/multiarch/Implies

Source group: `group-002670-14f054d6f44c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/arm/le/armv7/fpu/multiarch/Implies`

### Purpose
Declares an additional sysdeps directory to include for this target variant (`arm/le/armv7/fpu/multiarch`), by listing:

`arm/armv7/fpu/multiarch`

This is a build-selection metadata file, not executable code.

### Important symbols / configuration
- No C symbols are defined here.
- Effective configuration is the implied sysdeps path:
  - `sysdeps/arm/armv7/fpu/multiarch`
- This path contains the ARMv7 FPU multiarch libm setup (e.g., `Makefile`, `s_fma*.c`, `s_fmaf*.c`), including VFPv4-specific compile flags and IFUNC-based runtime selection.

### Dependencies
- glibc sysdeps resolution mechanism (consumes `Implies` files).
- Existence of the implied directory and its sources:
  - `.../arm/armv7/fpu/multiarch/Makefile`
  - `.../arm/armv7/fpu/multiarch/s_fma.c`, `s_fmaf.c`, etc.
- Runtime hwcap dispatch logic used by those implied sources (`HWCAP_ARM_VFPv4` via arm ifunc code).

### Integration role
- Bridges little-endian ARMv7+FPU multiarch target directories to shared ARMv7 FPU multiarch implementations.
- Prevents duplication between LE/BE trees by reusing common ARMv7 FPU multiarch code.
- In practice, this inclusion enables libm `fma/fmaf` multi-version objects and runtime CPU-feature dispatch from the shared directory.

### Risks
- If the implied path is renamed/removed, build selection silently degrades into hard failures later (missing routines) or loss of optimized implementations.
- Because this is a one-line selector, mistakes are easy to overlook in review.
- Target-selection bugs here can cause wrong variant composition (performance/feature regressions rather than obvious local code errors).

### Study notes
- Big-endian counterpart (`sysdeps/arm/be/armv7/fpu/multiarch/Implies`) uses the same implied path, confirming intentional sharing across endianness-specific entry points.
- To understand impact, inspect the implied directory’s `Makefile` and IFUNC selector sources (`s_fma.c`, `s_fmaf.c`) rather than this file itself.

