# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power10/fpu/Implies

Source group: `group-002907-dae74851fdd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power10/fpu/Implies`

**Purpose**
- This `Implies` file declares that the Power10 big-endian FPU sysdeps layer reuses/extends the sysdeps from `powerpc/powerpc64/be/power9/fpu`.
- In glibc sysdeps resolution, `Implies` acts as a hierarchy link rather than code.

**Important symbols/configuration**
- No functions, macros, or variables are defined here.
- Single configuration directive present:
  - `powerpc/powerpc64/be/power9/fpu`

**Dependencies**
- Direct dependency on the referenced sysdeps directory:
  - `sysdeps/powerpc/powerpc64/be/power9/fpu`
- Indirectly depends on whatever implementations and tunings are selected there (likely FPU-related routines optimized for prior CPU generation).

**Integration role**
- Helps glibc’s sysdeps selection mechanism compose architecture-specific implementations for Power10 by inheriting Power9 BE FPU defaults where not overridden.
- Reduces duplication by making Power10 fallback to a known prior-generation baseline.

**Risks**
- If Power10 requires behavior/perf differences not explicitly overridden elsewhere, inheriting Power9 implementations may hide missing optimizations.
- Refactors/moves of the Power9 path can silently break inheritance if this path is not updated.

**Study notes**
- To fully understand effective behavior, inspect:
  1. `sysdeps/powerpc/powerpc64/be/power10/fpu/` for overrides.
  2. `sysdeps/powerpc/powerpc64/be/power9/fpu/` for inherited implementations.
  3. Build/sysdeps resolution docs/scripts to confirm precedence and fallback order.

