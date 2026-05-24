# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power11/fpu/multiarch/Implies

Source group: `group-002959-410cb5b0eb63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power11/fpu/multiarch/Implies`

### Purpose
Declares that this Power11 LE `fpu/multiarch` sysdeps layer **implies/inherits** the directory:

`powerpc/powerpc64/le/power10/fpu/multiarch`

In glibc sysdeps resolution, this is a build-selection hint so Power11 reuses Power10 multiarch FPU implementations by default.

### Important symbols/configuration
- No code symbols are defined here.
- The only effective configuration element is the implied sysdeps path string.
- Semantics are controlled by glibc’s sysdeps/`Implies` mechanism (directory precedence and fallback composition).

### Dependencies
- Direct dependency: `powerpc/powerpc64/le/power10/fpu/multiarch` directory contents (implementations, IFUNC selections, headers/config fragments there).
- Indirect dependency: glibc build system logic that parses `Implies` files during sysdeps list construction.

### Integration role
- Acts as a **compatibility/fallback bridge** from Power11-specific tree to existing Power10 multiarch FPU code.
- Reduces duplication: Power11 can override only deltas while inheriting stable Power10 paths.

### Risks
- If Power11 needs behavior diverging from Power10 and no override exists, inherited routines may be suboptimal or incorrect for new hardware features/errata.
- Ordering/precedence mistakes in sysdeps layering could silently select unintended implementations.
- Refactors in the Power10 implied directory can impact Power11 transitively.

### Study notes
- Verify final sysdeps resolution order for a Power11 LE build to confirm which files are actually chosen.
- Compare this directory with sibling Power11 directories to identify explicit overrides vs inherited Power10 defaults.
- Track IFUNC resolver mappings in the implied tree to understand runtime dispatch consequences.

