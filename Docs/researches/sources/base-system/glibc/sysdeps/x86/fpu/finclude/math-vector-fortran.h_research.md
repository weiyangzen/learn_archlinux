# Research: sources/base-system/glibc/sysdeps/x86/fpu/finclude/math-vector-fortran.h

Source group: `group-003223-bf2b4b34ccaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/x86/fpu/finclude/math-vector-fortran.h`

**Purpose**
- Fortran include file that advertises SIMD-capable math builtins to GCC for x86 targets in glibc’s math-vector setup.
- It is declarative metadata, not algorithmic implementation.

**Important symbols/configuration**
- Repeated directive form: `!GCC$ builtin (<name>) attributes simd (notinbranch) if('<target>')`.
- Target guards are duplicated for two ABIs: `if('x86_64')` and `if('x32')`.
- Covered functions include trig, inverse trig, hyperbolic, logs/exponentials, powers, error functions, and helpers (`sin/cos/sincos`, `log/log2/log10/log1p`, `exp/exp2/exp10/expm1`, `pow`, `hypot`, `erf/erfc`, etc.).
- Both double and float variants are listed (`foo` and `foof`), indicating vectorizable mappings for both precisions.

**Dependencies**
- GCC Fortran directive handling (`!GCC$`) and support for `builtin ... attributes simd`.
- Availability of corresponding scalar/vector math entry points in the x86 glibc/libm vector ecosystem.
- ABI/target recognition for `x86_64` and `x32`.

**Integration role**
- Bridges Fortran frontend vectorization hints to glibc/libm vector math on x86.
- Helps compiler/runtime choose vector math calls in vectorized loops (especially non-branch contexts via `notinbranch`).

**Risks**
- High maintenance duplication (same long list repeated for two targets); easy to drift when adding/removing functions.
- Toolchain sensitivity: behavior depends on GCC directive semantics and target support.
- Function-set portability issues (for example `exp10*` availability/behavior can vary across toolchains/environments).
- `notinbranch` limits applicability to contexts where branch-safe vector variants are not required.

**Study notes**
- Treat this file as a target-specific capability table.
- To understand runtime impact, cross-check where these builtins resolve in x86 vector libm sources and which ISA-specific implementations back each function.
- If auditing updates, verify parity between `x86_64` and `x32` blocks and between `foo`/`foof` pairs.

