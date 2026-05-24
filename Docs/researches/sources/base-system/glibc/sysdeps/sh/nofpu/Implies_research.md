# Research: sources/base-system/glibc/sysdeps/sh/nofpu/Implies

Source group: `group-003020-1b7b0832cc84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/sh/nofpu/Implies`

### Purpose
This `Implies` file declares an additional sysdeps dependency for the SuperH (`sh`) no-FPU variant in glibc.  
Its single line:

- `ieee754/soft-fp`

means this sysdeps branch should also include the software floating-point implementation layer.

### Important Symbols / Configuration
- No code symbols are defined here.
- The key configuration token is the sysdeps path `ieee754/soft-fp`, which influences glibc’s sysdeps resolution/selection during build configuration.

### Dependencies
- Depends on glibc’s sysdeps mechanism understanding `Implies` files.
- Pulls in the `ieee754/soft-fp` subtree (software emulation support for IEEE-754 operations) for targets without hardware FP.

### Integration Role
- Acts as a build-time linkage point between:
  - architecture-specific path: `sysdeps/sh/nofpu`
  - generic soft-float implementation path: `sysdeps/ieee754/soft-fp`
- Ensures no-FPU SH builds get the required floating-point behavior via software routines.

### Risks
- If this entry is missing or wrong, no-FPU targets may fail to build or exhibit missing/incorrect FP behavior.
- Soft-fp path selection can affect ABI/performance expectations; incorrect sysdeps composition may cause subtle runtime issues.

### Study Notes
- `Implies` files in glibc are declarative dependency hints, not executable logic.
- For deeper tracing, follow sysdeps resolution order in glibc build docs/scripts and inspect what objects from `ieee754/soft-fp` are selected for `sh/nofpu`.

