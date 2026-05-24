# Research: sources/base-system/glibc/sysdeps/alpha/alphaev67/fpu/Implies

Source group: `group-002639-1007d69c2314`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/alpha/alphaev67/fpu/Implies`

### Purpose
This `Implies` file declares that the `alphaev67/fpu` sysdeps layer should also include `alpha/alphaev6/fpu`. In glibc’s sysdeps resolution model, this is a compatibility/inheritance link rather than executable code.

### Important Symbols / Configuration
- No code symbols are defined here.
- Single directive-like entry:
  - `alpha/alphaev6/fpu`
- Effective meaning: when selecting `sysdeps/alpha/alphaev67/fpu`, also pull in implementations/config from `sysdeps/alpha/alphaev6/fpu`.

### Dependencies
- Build-system dependency on glibc sysdeps selection logic that parses `Implies`.
- Directory dependency on existence and correctness of `sysdeps/alpha/alphaev6/fpu`.

### Integration Role
- Connects EV67 FPU specialization to EV6 FPU baseline, reducing duplication.
- Ensures fallback/shared FPU behavior is inherited unless EV67 overrides specific pieces elsewhere.

### Risks
- If implied path changes or is removed, EV67 builds may lose required FPU definitions.
- Misunderstanding inheritance order can cause subtle ABI/behavior regressions if overrides are expected but absent.
- Architecture-specific paths like this are easy to break during refactors due to low test coverage on Alpha targets.

### Study Notes
- Treat this as a sysdeps graph edge, not a feature toggle.
- To understand real behavior, inspect files under `sysdeps/alpha/alphaev6/fpu` and any EV67-local overrides in the same subtree.
- Verify precedence rules in glibc sysdeps resolution when tracing which implementation is finally selected.

