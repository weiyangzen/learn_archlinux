# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/power11/Implies

Source group: `group-002869-73446f0c0bfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power11/Implies`

### Purpose
Defines inherited sysdeps directories for the `power11` 32-bit PowerPC target in glibc’s sysdeps resolution system.  
This file tells the build machinery to reuse `power10` implementations unless `power11` provides overrides elsewhere.

### Important Symbols / Configuration
Listed implied directories (in order shown):
1. `powerpc/powerpc32/power10/fpu`
2. `powerpc/powerpc32/power10`

These are not C symbols; they are sysdeps path selectors used by glibc configuration/build logic.

### Dependencies
- Depends on the existence and correctness of:
  - `sysdeps/powerpc/powerpc32/power10/fpu`
  - `sysdeps/powerpc/powerpc32/power10`
- Depends on glibc sysdeps directory ordering/merge behavior to resolve final source selection.

### Integration Role
Acts as a compatibility/reuse bridge for `power11`:
- Pulls in floating-point and general `power10` code paths for `power11` on 32-bit PPC.
- Reduces duplication and enables incremental `power11` bring-up (only add files in `power11/` when behavior must diverge).

### Risks
- `power11` may silently inherit `power10` behavior that is suboptimal or incorrect for new ISA/microarch details.
- If sysdeps precedence is misunderstood, expected `power11` overrides might not win.
- Performance tuning may lag if no dedicated `power11` implementations are added.

### Study Notes
- Verify how `Implies` ordering interacts with actual file precedence in this glibc revision.
- Compare with neighboring `power11` directories for explicit overrides (if any).
- Check whether `power10/fpu` inclusion is still sufficient for `power11` feature set and ABI expectations.

