# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power11/fpu/Implies

Source group: `group-002911-42a309306a74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power11/fpu/Implies`

**Purpose**
- Declares an inheritance relationship for glibc sysdeps resolution: this Power11 big-endian FP directory *implies* `powerpc/powerpc64/be/power10/fpu`.
- Effectively reuses Power10 FP sysdep implementations as the baseline for this directory.

**Important symbols / configuration**
- No code symbols or macros are defined here.
- The only configuration signal is the implied sysdeps path string:
  - `powerpc/powerpc64/be/power10/fpu`

**Dependencies**
- Build-time dependency on the referenced sysdeps subtree existing and being valid.
- Implicit dependency on glibc’s sysdeps selection/merge mechanism honoring `Implies` files.

**Integration role**
- Acts as a lightweight compatibility/forwarding layer in architecture hierarchy.
- Helps avoid duplication by inheriting Power10 FP behavior for Power11 BE until overridden by more specific files.

**Risks**
- Silent behavioral mismatch if Power11 needs FP-specific divergences but none are provided.
- If path layout or naming changes upstream, this indirection can break selection subtly.
- Hard to detect at runtime because this is a build-time resolution rule.

**Study notes**
- To understand effective behavior, inspect `powerpc/powerpc64/be/power10/fpu` implementations and any Power11 overrides in sibling files.
- When auditing architecture-specific FP behavior, treat this file as a pointer, not an implementation unit.

