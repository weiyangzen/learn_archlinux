# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power11/fpu/Implies

Source group: `group-002958-26d291b33cbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power11/fpu/Implies`

- **Purpose**
  - Declares a sysdeps fallback/inheritance edge for glibc: `power11/fpu` implies `powerpc/powerpc64/le/power10/fpu`.
  - This means POWER11 LE FPU code selection can reuse POWER10 LE FPU implementations when no POWER11-specific override exists in this layer.

- **Important symbols/configuration**
  - No functions/macros are defined here.
  - The only meaningful entry is the implied sysdeps path string:
    - `powerpc/powerpc64/le/power10/fpu`

- **Dependencies**
  - Direct dependency: `powerpc/powerpc64/le/power10/fpu`.
  - Observed nearby chain suggests further transitive fallback through older generations (`power10/fpu -> power9/fpu`, etc.), controlled by other `Implies` files.

- **Integration role**
  - Acts as build-configuration glue in the architecture hierarchy (`sysdeps/.../power11/fpu`).
  - Keeps POWER11 bring-up incremental by inheriting tested POWER10 FPU paths unless explicitly replaced.

- **Risks**
  - If POWER11 requires different FPU behavior/perf tuning, this inheritance can silently keep older behavior until overrides are added.
  - Duplicate implication also exists at `.../power11/Implies` pointing to `power10/fpu`; that is likely intentional but increases maintenance sensitivity when retargeting.

- **Study notes**
  - Compare with:
    - `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power11/Implies`
    - `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power10/fpu/Implies`
  - Review `multiarch/Implies` under the same subtree to understand runtime dispatch layering versus base fallback layering.

