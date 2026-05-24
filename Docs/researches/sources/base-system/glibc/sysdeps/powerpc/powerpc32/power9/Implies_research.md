# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/power9/Implies

Source group: `group-002894-b6183f1741f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power9/Implies`

### Purpose
Defines sysdeps inheritance for 32-bit PowerPC POWER9 in glibc’s build-resolution system.  
An `Implies` file tells glibc to also search additional sysdeps directories when resolving implementations.

### Important symbols / configuration
- No code symbols are declared here.
- Effective configuration entries:
  - `powerpc/powerpc32/power8/fpu`
  - `powerpc/powerpc32/power8`

### Dependencies
- Depends on glibc sysdeps directory selection mechanics (`sysdeps` resolver behavior).
- Pulls in POWER8-era 32-bit implementations, including FPU-specialized variants, as fallback/base for POWER9 32-bit targets.

### Integration role
- Acts as a compatibility/inheritance bridge: POWER9 32-bit reuses POWER8 and POWER8/FPU implementations unless POWER9-specific overrides exist elsewhere.
- Helps avoid duplication by layering architecture support through prior-generation directories.

### Risks
- If POWER9-specific behavior diverges from POWER8 assumptions, inheriting POWER8 paths may silently select suboptimal or incorrect implementations.
- Ordering/contents of implied directories can affect which optimized routine is chosen, with possible performance or ABI-behavior surprises if not validated.

### Study notes
- This file is purely declarative; investigation should continue in:
  - POWER9-specific directories for actual overrides.
  - Corresponding POWER8/FPU implementation files to understand what POWER9 ultimately inherits.
- For runtime-impact analysis, trace symbol resolution order in glibc sysdeps selection for this target tuple.

