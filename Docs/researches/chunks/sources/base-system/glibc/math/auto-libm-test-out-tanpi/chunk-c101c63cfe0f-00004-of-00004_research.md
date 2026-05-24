## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-tanpi` (chunk 4/4)

### Purpose
This chunk is generated **expected-output data** for glibc `tanpi` libm tests (`tan(pi*x)`), not implementation code.  
It records per-case expected results across FP formats and rounding modes, including exception/xfail metadata.

### Important Symbols / Data Conventions
- Case header: `tanpi <input>`
- Result row pattern:  
  `= tanpi <rounding> <fp-format> <input> : <expected> : <tags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats seen: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status tags:
  - `inexact-ok` (inexact exception expected/acceptable)
  - `xfail:ibm128-libgcc` (known expected failure tied to ibm128/libgcc path)

### Dependencies
- glibc libm test harness that consumes `auto-libm-test-out-*` baselines.
- Toolchain/runtime FP behavior (notably `libgcc` for `ibm128`).
- Platform-specific long-double variants (`intel96`, `m68k96`) and IEEE rounding-mode support.

### Integration Role
- Acts as a regression oracle for `tanpi` correctness and rounding behavior.
- Verifies cross-format consistency, signed zero behavior (`-0x0p+0` appears), and near-boundary rounding outcomes.
- Encodes known portability gaps via `xfail` rather than hard failures.

### Risks / Fragility
- Highly sensitive to compiler/libgcc/arch FP differences; minor toolchain shifts can churn baselines.
- `xfail:ibm128-libgcc` entries indicate unresolved compatibility debt that can mask real regressions in that lane.
- Large-magnitude and near-critical inputs (e.g., around `...p+108`, dense neighboring hex values) are numerically delicate and prone to rounding-mode divergence.

### Study Notes
- This tail chunk emphasizes:
  - very large negative arguments with many `xfail:ibm128-libgcc` (especially non-nearest modes),
  - dense local sweeps around specific negatives (e.g., `-0x3.a8c5...`, `-0x1.a8c117...`) to validate ulp-level rounding transitions.
- Useful audit approach: diff by `(input, format)` across four rounding modes to spot sign flips, 1-ulp jumps, and mode-specific anomalies.
