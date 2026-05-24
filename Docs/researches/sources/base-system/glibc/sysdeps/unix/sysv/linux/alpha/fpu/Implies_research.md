# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/fpu/Implies

Source group: `group-003073-0dae6abee9e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/fpu/Implies`

- **Purpose**: This `Implies` file declares an additional sysdeps requirement for the Linux/alpha FPU path in glibc.  
- **Important symbols/configuration**: The single entry `alpha/fpu` is the key configuration signal. The comment indicates it is used to **override `ldbl-opt`** with Alpha-specific routines.
- **Dependencies**: It depends on the existence of the `alpha/fpu` sysdeps subtree and its implementations being selectable by glibc’s sysdeps resolution mechanism.
- **Integration role**: During glibc build/sysdeps selection, this file injects `alpha/fpu` into the implied dependency chain so architecture-specific floating-point/`long double` behavior takes precedence over generic `ldbl-opt`.
- **Risks**:
  - If `alpha/fpu` implementations are incomplete or diverge from generic expectations, Alpha builds may get inconsistent `long double` behavior.
  - Ordering/precedence mistakes in sysdeps can silently select wrong routines.
- **Study notes**:
  - Verify where `ldbl-opt` is normally chosen and how this implication changes final routine selection.
  - Cross-check corresponding Alpha FPU source files for ABI/precision assumptions.
  - Useful follow-up: inspect neighboring `Implies` files in other architectures to compare override patterns.

