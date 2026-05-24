# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power11/multiarch/Implies

Source group: `group-002913-89afae2f4745`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power11/multiarch/Implies`

### Purpose
Declares an inheritance relationship for this sysdeps layer: Power11 big-endian multiarch support *implies* the Power10 big-endian multiarch directory.

### Important symbols/configuration
- No code symbols are defined here.
- Single directive/path:
  - `powerpc/powerpc64/be/power10/multiarch`
- In glibc `sysdeps` resolution terms (inference), this controls search/selection precedence so Power11 can reuse Power10 multiarch implementations when no Power11-specific override exists.

### Dependencies
- Directly depends on the presence and correctness of:
  - `sysdeps/powerpc/powerpc64/be/power10/multiarch`
- Indirectly depends on glibc build machinery that parses `Implies` files during sysdeps composition.

### Integration role
Acts as a thin linkage node in the architecture hierarchy, connecting a newer CPU-family directory (Power11) to the prior generation baseline (Power10) to minimize duplication and preserve fallback behavior.

### Risks
- If the implied path is renamed/removed, fallback resolution may break at configure/build time or silently lose optimized coverage.
- Misordered or incorrect implications in adjacent layers could cause wrong implementation selection for multiarch routines.

### Study notes
- Verify where Power11-specific overrides live relative to this implied base.
- Cross-check neighboring `Implies` files (Power10/Power9, LE vs BE) to confirm consistent hierarchy design.
- Confirm final sysdeps resolution order in build logs when auditing dispatch behavior.

