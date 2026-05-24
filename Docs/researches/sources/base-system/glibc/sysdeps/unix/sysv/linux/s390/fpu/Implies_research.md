# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/fpu/Implies

Source group: `group-003173-d956d66c2e37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/s390/fpu/Implies`

### Purpose
This `Implies` file declares an extra sysdeps directory (`s390/fpu`) that should be pulled into resolution for this path.  
The comment states intent: override `ldbl-opt` behavior with s390-specific routines.

### Important Symbols / Configuration
- No code symbols are defined here.
- Effective configuration directive is the single entry:
  - `s390/fpu`
- The inline comment is semantically important:
  - “Override ldbl-opt with s390 specific routines.”

### Dependencies
- Depends on glibc’s sysdeps selection mechanism interpreting `Implies` files.
- Implicitly depends on the existence of matching implementations under `sysdeps/.../s390/fpu`.

### Integration Role
- Acts as a build-time routing/precedence hint, not runtime logic.
- Ensures s390 FPU-specific implementations are considered, likely replacing generic `ldbl-opt` paths for this target subtree.

### Risks
- If `s390/fpu` implementations are incomplete or diverge from expected `ldbl-opt` semantics, architecture-specific regressions can occur.
- Changes in sysdeps ordering rules could silently alter which implementation wins.

### Study Notes
- To validate effect, trace sysdeps resolution order for s390 Linux in glibc build logs.
- Cross-check which long-double-related objects/functions are sourced from `s390/fpu` versus generic `ldbl-opt`.

