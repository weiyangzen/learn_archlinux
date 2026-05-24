# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power4/Implies

Source group: `group-002914-b0780cf30780`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power4/Implies`

- **Purpose**
  - Declares additional `sysdeps` directories that should be pulled into glibc’s resolution order when targeting **powerpc64 big-endian power4**.
  - This is build-selection metadata, not executable code.

- **Important symbols / configuration**
  - File entries:
    - `powerpc/powerpc64/power4`
    - `powerpc/power4/fpu`
    - `powerpc/power4`
  - In glibc `configure`, `Implies` entries are expanded into `sysdeps/...` candidates and merged into `sysnames` ordering (with parent-directory fallback logic).

- **Dependencies**
  - Depends on the existence of referenced `sysdeps` directories.
  - In this local tree:
    - `powerpc/powerpc64/power4`: present.
    - `powerpc/power4`: present.
    - `powerpc/power4/fpu`: **not present** (at least in checked snapshot), which would trigger a configure warning if unresolved.
  - Nearby chain also includes `be/power4/fpu/Implies -> powerpc/powerpc64/fpu`.

- **Integration role**
  - Connects architecture-specific tuning layers:
    - 64-bit POWER4 optimized routines (`powerpc64/power4`),
    - shared POWER4 base (`powerpc/power4`),
    - intended FPU-specialized layer (`power4/fpu`).
  - Influences which asm/C overrides win over generic implementations.

- **Risks**
  - Stale or missing implied path can silently degrade optimization coverage (or at least emit warnings), depending on what alternative directories are found.
  - Ordering mistakes in `Implies` files can change override precedence and produce subtle performance/behavior differences.

- **Study notes**
  - Validate this file together with:
    - `sysdeps/powerpc/powerpc64/be/power4/fpu/Implies`
    - `sysdeps/powerpc/powerpc64/be/power4/multiarch/Implies`
    - `configure.ac` sysdeps expansion loop (`Implies`, `Implies-before`, `Implies-after`).
  - For this repo snapshot, verify whether `powerpc/power4/fpu` is intentionally absent (pruned tree) or an actual mismatch.

