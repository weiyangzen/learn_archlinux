# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power6x/fpu/multiarch/Implies

Source group: `group-002932-f5dfbfacec3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power6x/fpu/multiarch/Implies`

- **Purpose**: Declares one sysdeps inheritance edge for this directory. Its only entry is `powerpc/powerpc64/be/power6/fpu/multiarch`, so `power6x` FPU multiarch reuses `power6` FPU multiarch baseline.
- **Important symbols/configuration**:
  - File type is declarative (`Implies`), not code.
  - Effective token: `powerpc/powerpc64/be/power6/fpu/multiarch`.
  - Consumed by glibc configure sysdeps expansion logic (`Implies`, `Implies-before`, `Implies-after` handling).
- **Dependencies**:
  - Depends on existence of the referenced sysdeps directory.
  - In this tree, that target itself implies `power5+/fpu/multiarch` (and then `power5/...`), forming a fallback chain.
- **Integration role**:
  - Participates in build-time sysdeps ordering and implementation selection for PowerPC64 big-endian FPU multiarch.
  - Helps avoid duplication by inheriting lower-generation implementations when `power6x` does not provide overrides.
- **Risks**:
  - If the referenced path is removed/renamed, configure emits a warning about nonexistent implied path and selection may silently fall back differently.
  - Changing implied order can alter which optimized implementation wins in multiarch resolution.
- **Study notes**:
  - Treat this as part of a directed inheritance graph, not an isolated file.
  - For behavior analysis, inspect adjacent chain files (`power6`, `power5+`) and resulting `sysnames` order during configure debug runs.

