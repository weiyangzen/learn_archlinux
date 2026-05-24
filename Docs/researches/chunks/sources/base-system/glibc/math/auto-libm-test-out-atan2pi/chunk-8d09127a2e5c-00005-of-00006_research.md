## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-atan2pi` (chunk `00005/00006`)

### Purpose
This chunk is generated test oracle data for `atan2pi` in glibc math tests: expected outputs for many `(y, x)` edge-case inputs across float formats and rounding modes, including expected exception behavior.

### Important symbols / configuration in this chunk
- Test record pattern:  
  `= atan2pi <rounding> <format> <y> <x> : <expected> : <status flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered repeatedly: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Scenario headers (examples in this chunk):  
  `atan2pi min -max`, `atan2pi -min -max`, `atan2pi 1 max`, `atan2pi min max`, `atan2pi min 1`, `atan2pi -min 1`, `atan2pi min_subnorm ...`, etc.
- Status/expectation tags:
  - Accuracy/flags: `inexact-ok`
  - Underflow behavior: `underflow`, `errno-erange`, `errno-erange-ok`
  - Known expected failures: `xfail:ibm128-libgcc`

### Dependencies
- Depends on glibc/libm test harness parsing this exact textual schema.
- Semantically tied to IEEE-754 behavior plus platform-specific extended formats (`intel96`, `m68k96`, `ibm128`) and libc/libgcc handling of errno/underflow.

### Integration role
- Acts as golden expected-output data for regression validation of `atan2pi`.
- Encodes cross-architecture compatibility expectations and exceptions, especially for subnormal/near-zero and huge-magnitude ratio cases.
- Captures rounding-direction-sensitive last-bit differences and sign-of-zero/underflow outcomes.

### Risks / fragility
- Highly brittle to formatting or numeric literal changes; even tiny ULP shifts can fail tests.
- Cross-toolchain variance is explicit (`xfail:ibm128-libgcc`), indicating non-uniform behavior and maintenance burden.
- Mixed `errno-erange` vs `errno-erange-ok` expectations can cause false regressions if runtime/libm errno policy changes.

### Study notes
- Focus on patterns rather than individual lines:
  - Small `|y/x|` with large `x` drives near-zero outputs, often underflowing to `0` except `upward/downward` minimum-subnormal cases.
  - Sign of `y` controls sign of tiny outputs and near-`±1` quadrant results when `x` is large negative.
  - `tonearest` often lands on zero in underflow zones, while directed modes produce signed minimal subnormals.
- `ibm128` entries frequently differ in underflow handling and are marked with targeted `xfail`, likely intentional portability accommodations.
