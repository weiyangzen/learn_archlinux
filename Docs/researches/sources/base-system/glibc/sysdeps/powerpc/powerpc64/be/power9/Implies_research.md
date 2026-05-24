# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power9/Implies

Source group: `group-002942-fcb64902da29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/power9/Implies`

### Purpose
This `Implies` file declares additional sysdeps directories that should be pulled in when targeting **PowerPC64 big-endian Power9** in glibc. It is part of glibc’s sysdeps resolution mechanism (inheritance/composition of arch-specific implementations).

### Important symbols/configuration
- No code symbols are defined here.
- Effective configuration is the ordered list of implied sysdeps paths:
  1. `powerpc/powerpc64/power9`
  2. `powerpc/powerpc64/be/power8/fpu`
  3. `powerpc/powerpc64/be/power8`

### Dependencies
This target depends on implementation fragments from:
- Generic/arch-level Power9 support for `powerpc64`
- Big-endian Power8 FPU-specialized code
- Big-endian Power8 baseline code

### Integration role
It bridges Power9 BE selection to existing Power8 BE layers, indicating reuse/fallback rather than a fully isolated Power9 BE tree. In practice, this affects which optimized assembly/C implementations glibc picks during build for this target.

### Risks
- BE/LE directory confusion can silently select wrong implementations if path layout changes.
- Power9 inheriting Power8 BE FPU paths may miss newer optimizations if not overridden elsewhere.
- Ordering sensitivity: sysdeps search precedence can change behavior if implied paths are edited.

### Study notes
- Compare with neighboring `Implies` files for `powerpc64/le/power9` and `.../be/power8` to confirm intended inheritance differences.
- Trace where these directories provide overlapping objects to understand which implementation wins by precedence.

