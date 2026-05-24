# Research: sources/base-system/glibc/math/auto-libm-test-out-ctan

Source group: `group-002444-db46329dcf7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/math/auto-libm-test-out-ctan`

**Purpose**
- Auto-generated expected-results dataset for `ctan` (complex tangent) in glibc/libm test runs.
- Encodes correctness across many FP formats, rounding modes, and edge-case inputs (zeros, huge values, near poles, min/subnormal ranges).

**Important symbols/configuration in this file**
- Case header format: `ctan <real> <imag>` defines one input pair.
- Result rows:  
  `= ctan <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <status-tags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags include behavior/exception expectations: `inexact-ok`, `underflow`, `underflow-ok`, `errno-erange-ok`, and known expected failures like `xfail:ibm128-libgcc`.

**Dependencies**
- Consumed by glibc’s auto-libm test harness/parser for complex-math verification.
- Semantics depend on IEEE-754 behavior, runtime rounding mode control (`fenv`), and platform long-double/quad implementations.
- `ibm128` expectations partially depend on libgcc behavior (explicitly documented via `xfail:ibm128-libgcc`).

**Integration role**
- Acts as a golden-output oracle for regression testing `ctan` across architectures/toolchains.
- Validates not just numeric outputs but also FP-exception/errno side effects and signed-zero behavior.
- Supports cross-format consistency checks and guards against silent behavior drift in libm changes.

**Risks**
- Highly brittle to toolchain/platform variation (especially extended/IBM long double paths).
- Large static oracle is hard to review manually; accidental regen drift can hide meaningful regressions.
- `xfail` entries can become stale (either masking fixed issues or missing new divergences).

**Study notes**
- This file is primarily about **conformance envelope**, not algorithm source.
- Notable stress regions covered: near-`pi/2` real parts (large-magnitude outputs), very large arguments (argument reduction pressure), and min/subnormal domains (rounding + underflow signaling).
- Pay attention to signed zero and direction-dependent least-significant-bit changes under different rounding modes; those are intentional and part of pass criteria.

