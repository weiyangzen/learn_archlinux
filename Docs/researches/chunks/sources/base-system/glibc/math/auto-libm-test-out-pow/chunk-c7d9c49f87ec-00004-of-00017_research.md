## `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `00004/00017`)

### Purpose
This chunk is expected-output data for glibc `pow` libm conformance tests, focused on extreme-magnitude inputs where results underflow or overflow. It encodes per-rounding-mode, per-float-format expected values plus exception/`errno` behavior.

### Important symbols / configuration visible in this chunk
- Record shape:
  `= pow <rounding> <format> <base> <exp> : <expected> : <status-flags>`
- Rounding modes:
  `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs:
  `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers:
  `inexact-ok`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`.
- Platform expectation overrides:
  frequent `xfail:ibm128-libgcc`.
- Group headers organize boundary campaigns, e.g.:
  `pow -max -...`, `pow -max -max`, `pow -max 0xffffff`, `pow -max 0x1.fffffffffffffp+52`, `...+53`, `...+64`, `...+105`.

### Dependencies
- glibc/libm `pow` implementation behavior.
- IEEE-754 rounding-mode control (`fenv`) and exception semantics.
- C library `errno` policy (`ERANGE`) for underflow/overflow.
- Target long-double/quad variants and libgcc behavior (notably IBM128 paths).

### Integration role
This file acts as a golden baseline consumed by the auto-libm test harness. Test runners compare runtime `pow` outputs/flags against these lines across architectures and rounding modes to detect regressions in numeric edge handling.

### Risks / maintenance concerns
- High architecture sensitivity: many format-specific expected minima/maxima.
- Known technical debt: persistent `xfail:ibm128-libgcc` expectations can mask real regressions.
- Boundary fragility around large exponents and near-integer exponent cutovers (parity/sign behavior) may fail with subtle implementation changes.
- Large, repetitive generated output is hard to review manually; accidental edits are difficult to spot.

### Study notes
- Underflow pattern is consistent: directed rounding often yields `0x0p+0` except `upward`, which returns smallest positive subnormal for the format.
- Overflow pattern for negative bases reveals parity-sensitive sign (`plus_infty` vs `minus_infty`) and directed finite saturation for non-nearest modes.
- This chunk heavily exercises exponent-threshold regions around precision boundaries (`~2^52`, `2^53`, `2^64`, very large `+104/+105` style exponents), suggesting it targets integer-representability/parity corner cases in exponent handling.

