# Research: sources/base-system/glibc/math/auto-libm-test-out-cbrt

Source group: `group-002437-a637d4fcb961`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/math/auto-libm-test-out-cbrt`

- **Purpose**: Auto-generated expected-results matrix for `cbrt` in glibc libm tests, spanning many inputs, FP formats, and rounding modes.
- **Important symbols/configuration**:
  - Function under test: `cbrt`.
  - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Status tags: `inexact-ok`, `overflow errno-erange-ok`, `underflow errno-erange-ok`, `xfail:ibm128-libgcc`.
  - Special case labels: `max`, `min`, `min_subnorm`, signed-zero cases.
- **Dependencies**:
  - Depends on IEEE-754 behavior (rounding/sign-of-zero/subnormals/exceptions).
  - Depends on per-target long-double/quad implementations and `libgcc` behavior for some `ibm128` paths.
- **Integration role**:
  - Serves as oracle output for regression tests; validates numerics and exception semantics across architectures/toolchains.
  - Encodes platform expectations including known failures (`xfail`) rather than forcing strict pass everywhere.
- **Risks**:
  - Very sensitive to backend/runtime numeric changes; small ulp shifts can invalidate many lines.
  - `ibm128` `xfail` expectations can hide regressions if not periodically revalidated.
  - Parsing/maintenance risk due to sheer output size and dense edge-case coverage.
- **Study notes**:
  - Key behavioral checkpoints visible here: signed-zero preservation (`cbrt -0 -> -0`), exact powers/cubes, subnormal scaling, boundary max/min handling.
  - Good candidate for diff-based triage: classify failures by `(format, rounding mode, exception tag)` first.

### FILE: `sources/base-system/glibc/math/auto-libm-test-out-ccos`

- **Purpose**: Auto-generated expected-results matrix for complex cosine (`ccos`) over complex inputs, including extreme-magnitude stress cases.
- **Important symbols/configuration**:
  - Function under test: `ccos` with two inputs (real, imag) and two outputs (real, imag).
  - Same format and rounding-mode matrix as above.
  - Status/exception annotations: `inexact-ok`, `overflow errno-erange-ok`, `underflow errno-erange-ok`, `xfail:ibm128-libgcc`.
  - Special values: signed zero combinations, tiny/subnormal inputs, large imaginary parts causing huge magnitudes.
- **Dependencies**:
  - Depends on complex libm implementation quality and stable transcendental argument reduction/scaling.
  - Depends on target FP formats and runtime exception/errno mapping.
- **Integration role**:
  - Regression oracle for complex-function correctness and error handling under all rounding modes.
  - Captures symmetry/sign behavior for signed-zero inputs and expected overflow/underflow surfaces.
- **Risks**:
  - Complex outputs amplify tiny backend differences; likely high churn across compilers/FP backends.
  - Overflow/underflow boundaries are platform-sensitive; mismatched errno or infinity sign can fail tests.
  - Existing `ibm128` xfails indicate known instability area.
- **Study notes**:
  - Dataset clearly exercises symmetry/parity patterns (`±real`, `±imag`) and sign propagation in output imaginary part.
  - Extreme-imaginary inputs intentionally probe exponential growth in `ccos` components and corresponding overflow handling.

