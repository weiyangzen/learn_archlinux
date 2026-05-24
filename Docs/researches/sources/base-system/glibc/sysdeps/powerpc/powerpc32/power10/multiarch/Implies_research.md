# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/power10/multiarch/Implies

Source group: `group-002868-99b02d3926aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power10/multiarch/Implies`

**Purpose**
- Declares that the `power10` 32-bit PowerPC multiarch sysdeps layer *inherits* from `powerpc/powerpc32/power9/multiarch`.
- This is a build-time sysdeps resolution rule, not executable code.

**Important symbols / configuration**
- No functions, macros, or variables are defined here.
- Single configuration entry:
  - `powerpc/powerpc32/power9/multiarch`

**Dependencies**
- Depends on the existence and correctness of the referenced sysdeps directory (`.../power9/multiarch`).
- Relies on glibc’s sysdeps selection mechanism understanding `Implies` chaining.

**Integration role**
- Integrates `power10` with prior `power9` multiarch implementations, allowing fallback/reuse of optimized routines where no Power10-specific override exists.
- Helps avoid code duplication while preserving architecture-specific dispatch layering.

**Risks**
- If the referenced path changes or is removed, sysdeps resolution can fail or lose expected optimized implementations.
- Inheritance may silently pull in older-generation behavior; without explicit Power10 overrides, performance/features may lag intended hardware tuning.

**Study notes**
- Treat this as a hierarchy/linkage artifact in glibc’s architecture port structure.
- To understand effective behavior, inspect both:
  1. `power10/multiarch` overrides
  2. inherited `power9/multiarch` implementations
- Useful follow-up: map which symbols are actually overridden at Power10 level vs inherited unchanged.

