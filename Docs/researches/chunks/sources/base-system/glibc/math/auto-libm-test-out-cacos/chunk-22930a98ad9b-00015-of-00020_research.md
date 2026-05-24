## `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk `00015`)
### Purpose
This chunk is auto-generated conformance output for `cacos` (complex arc-cosine) in glibc `libm`, enumerating expected results across many floating-point formats, rounding modes, and edge-case inputs.

### Important symbols/configuration in this chunk
- Test case header pattern: `cacos <real_in> <imag_in>`
- Per-mode result pattern:  
  `= cacos <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : <status>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status tags seen:
  - `inexact-ok`
  - `underflow errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure path)

### Dependencies
- Depends on glibc libm test harness and parser for this textual format.
- Relies on architecture/toolchain FP behavior (extended precision types, `ibm128`, rounding control, errno handling).
- Implicit dependency on IEEE-754 semantics including signed zero and subnormal handling.

### Integration role
- Acts as a golden-output artifact for regression checking `cacos`.
- Encodes cross-platform numeric expectations, including architecture-specific tolerance/exception behavior.
- Supports CI/port validation by catching behavior drift in rounding, underflow signaling, and sign-of-zero propagation.

### Risks and fragility points
- Extremely sensitive to platform FP details; harmless toolchain changes can produce diffs.
- `ibm128` has explicit expected failures; masking real regressions is possible if xfail scope is too broad.
- Underflow/`errno` expectations are precise and easy to break with implementation refactors.
- Large generated file size makes manual review difficult; parser robustness matters.

### Study notes
- This chunk heavily stresses near-zero and subnormal imaginary parts (`0x8p-152`, `0x4p-1076`, `0xf.8p-16388`) and signed zero combinations.
- Observed behavior is consistent with `cacos` near the origin: real part near `pi/2`, imaginary part sign-flips relative to input `imag`, with tiny-magnitude rounding/underflow differences by mode.
- Good focus areas for deeper review:
  - signed-zero behavior (`0.0` vs `-0.0`)
  - rounding-mode deltas in last bits
  - where `underflow errno-erange-ok` is expected versus plain `inexact-ok`
  - `ibm128` xfail entries around subnormal/zero-boundary cases.
