# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power10/Implies

Source group: `group-002906-5fe38f765da9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power10/Implies`

**Purpose**
- Declares inherited sysdeps directories for the `power10` big-endian (`be`) PowerPC64 target in glibc.
- In glibc sysdeps resolution, `Implies` extends the search/selection chain so this target reuses implementations from earlier levels.

**Important symbols / configuration**
- This file contains only two dependency lines (no code, macros, or functions):
  - `powerpc/powerpc64/be/power9/fpu`
  - `powerpc/powerpc64/be/power9`
- No local tunables or symbol definitions are introduced here.

**Dependencies**
- Directly depends on the two listed sysdeps directories.
- Indirect behavior depends on what those directories provide (optimized routines, ABI-specific implementations, FPU paths, etc.).

**Integration role**
- Acts as a glue/config node in glibc’s architecture hierarchy: `power10/be` inherits `power9` and `power9/fpu` implementations unless overridden elsewhere in `power10`.
- Helps avoid duplication by reusing proven `power9` sysdeps for `power10` big-endian builds.

**Risks**
- If `power10` requires behavior/perf differences not overridden locally, inheritance may silently use suboptimal or incorrect `power9` paths.
- Ordering/specificity issues in sysdeps resolution can be subtle; changes in inherited directories may affect `power10` unexpectedly.

**Study notes**
- For full impact, inspect sibling `power10` sysdeps files and nearby `Implies` files to see what is overridden vs inherited.
- Cross-check with `sysdeps` selection docs/build logs to confirm final resolved files for a `powerpc64be power10` build target.

