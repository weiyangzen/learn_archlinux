# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power11/Implies

Source group: `group-002910-9995f97a7fdc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power11/Implies`

### Purpose
Declares sysdeps inheritance for the `power11` big-endian (`be`) target in glibc.  
This `Implies` file says `power11` should reuse `power10` sysdeps layers.

### Important symbols / configuration
No code symbols; only two implied dependency paths, in order:

1. `powerpc/powerpc64/be/power10/fpu`
2. `powerpc/powerpc64/be/power10`

This is configuration-by-directory selection in glibc’s sysdeps mechanism.

### Dependencies
Build resolution depends on those two referenced sysdeps directories existing and providing compatible implementations/config fragments for the `power11` target.

### Integration role
Acts as a compatibility/reuse bridge: unless `power11` provides overrides elsewhere, it inherits `power10` (including FPU-specific) behavior for this architecture slice.

### Risks
- Inheritance drift: `power11` may silently use `power10` behavior if no explicit overrides are added.
- Ordering sensitivity: path order can affect which implementation wins when multiple candidates exist.
- Arch-scope mismatch risk if future `power11` BE-specific differences are not captured outside this file.

### Study notes
- Compare with adjacent `Implies` files for other POWER generations to confirm inheritance pattern.
- Verify whether `power11` has override files in nearby sysdeps directories; if absent, fallback is intentional.

