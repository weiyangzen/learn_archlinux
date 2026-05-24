# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power9/fpu/Implies

Source group: `group-002943-455cc840f2d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power9/fpu/Implies`

### Purpose
This `Implies` file declares sysdeps inheritance for the **PowerPC64 big-endian Power9 FPU** directory. In glibc’s sysdeps resolution, it pulls in additional implementation layers that this directory depends on.

### Important symbols / configuration
- No code symbols or macros are defined here.
- Effective configuration is the ordered list of implied sysdeps paths:
  1. `powerpc/powerpc64/power9/fpu`
  2. `powerpc/powerpc64/be/power8/fpu`

### Dependencies
- Depends on glibc’s sysdeps build-selection mechanism understanding `Implies`.
- Depends on both referenced directories existing and providing compatible FPU-related implementations for this target.

### Integration role
- Acts as a **composition node**: combines generic/arch Power9 FPU support with big-endian Power8 FPU layer.
- Influences which optimized source files and assembly routines are chosen for this target during glibc build.

### Risks
- Ordering mistakes in `Implies` can cause unexpected override precedence.
- ABI/endianness-sensitive FPU routines inherited from Power8 BE path could conflict with newer Power9 expectations if not carefully maintained.
- Silent behavior changes are possible when implied directories evolve.

### Study notes
- To understand actual runtime impact, inspect resolved sysdeps file selection (which objects/functions are picked after inheritance).
- Compare with neighboring `Implies` files (e.g., LE or non-Power9 variants) to see intended layering strategy and override rules.

