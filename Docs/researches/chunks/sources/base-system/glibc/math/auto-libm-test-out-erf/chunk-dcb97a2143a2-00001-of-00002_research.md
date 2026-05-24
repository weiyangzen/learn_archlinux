## `sources/base-system/glibc/math/auto-libm-test-out-erf` (chunk 1/2)

### Purpose
Golden-output dataset for glibc’s `erf` libm tests. It records expected results across rounding modes and floating-point formats, including flags/errno expectations.

### Important Symbols / Configuration
- Operation markers: `erf <input>`, then per-mode expectations.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations:
  - `inexact-ok`
  - `underflow` / `underflow-ok`
  - `errno-erange-ok`
- Special inputs covered heavily: `0`, `-0`, `min`, `max`, `min_subnorm`, very large magnitudes, very tiny/subnormal values, and dense boundary probes around underflow/rounding transitions.

### Dependencies
- glibc `libm` `erf` implementation.
- auto-libm test generator / harness that emits per-arch, per-rounding expected outputs.
- floating-point environment and errno handling semantics (`fenv`, underflow, inexact, ERANGE behavior).

### Integration Role
Acts as a reference oracle for regression and conformance testing. CI/test runs compare computed `erf` behavior against these architecture- and rounding-specific expectations.

### Risks
- Highly brittle text baseline: small algorithm or rounding changes can cause massive diff noise.
- Architecture-specific long-double variants (`intel96`, `m68k96`, `ibm128`) increase maintenance complexity.
- Underflow/errno expectations are platform/toolchain-sensitive; easy source of false regressions.
- This chunk is truncated mid-record (`= erf downward ibm...`), so full-file conclusions must wait for chunk 2.

### Study Notes
- Confirms key math properties:
  - Oddness and signed-zero preservation (`erf(-0) = -0`).
  - Near-zero linear behavior with slope `2/sqrt(pi)` (seen as `0x1.20dd75...` scaling in tiny-input outputs).
  - Saturation toward `±1` for large `|x|`, with rounding-mode-dependent last-bit behavior.
- Valuable for understanding where underflow starts per format and how rounding direction changes ULP-level outcomes around boundaries.
