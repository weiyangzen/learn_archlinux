# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power11/multiarch/Implies

Source group: `group-002960-a025babde5fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power11/multiarch/Implies`

### Purpose
Declares sysdeps inheritance for this target: PowerPC64 little-endian Power11 multiarch should also include the Power10 multiarch sysdeps layer.

### Important symbols / configuration
- File content: `powerpc/powerpc64/le/power10/multiarch`
- In glibc `sysdeps` resolution, `Implies` entries extend the search path/config stacking rather than defining code directly.

### Dependencies
- Directly depends on the existence and correctness of:
  - `sysdeps/powerpc/powerpc64/le/power10/multiarch`
- Indirectly depends on all implementations selected from that implied directory (optimized routines, ifunc/multiarch dispatch pieces, build fragments).

### Integration role
- Acts as a compatibility/fallback bridge so Power11 builds inherit Power10 multiarch implementations by default.
- Reduces duplication: Power11 can reuse Power10 optimized code unless explicitly overridden in Power11-specific directories.

### Risks
- If Power11 needs behavior different from Power10 and overrides are missing, inherited code may be suboptimal or incorrect for new ISA details.
- Silent coupling: changes in Power10 multiarch can affect Power11 without edits in this directory.
- Ordering/inheritance mistakes in sysdeps layering can produce unexpected symbol selection at build/runtime.

### Study notes
- Trace where Power11-specific overrides exist versus inherited Power10 implementations.
- Verify ifunc resolver precedence to confirm Power11 picks intended routines.
- When auditing performance regressions on Power11, include Power10 multiarch sources in scope due to this explicit implication.

