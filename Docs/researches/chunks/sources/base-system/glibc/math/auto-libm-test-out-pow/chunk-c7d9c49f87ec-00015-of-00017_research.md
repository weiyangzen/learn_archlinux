## `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `00015/00017`)

- **Purpose**
  - Generated `pow` conformance output used as a golden-reference dataset for `libm` testing, focused on extreme precision/rounding/underflow behavior.

- **Important symbols/configuration visible in this chunk**
  - Operation signature pattern: `= pow <rounding-mode> <fp-format> <x> <y> : <expected> : <flags>`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers: `inexact-ok`, `underflow`, `errno-erange`, `errno-erange-ok`, `xfail:ibm128-libgcc`.

- **What this chunk is testing**
  - Near-1 sensitivity with tiny exponents (`min_subnorm`, `-min_subnorm`) for bases around `0.99` and `1.01`, showing one-ULP direction changes by rounding mode.
  - Massive-magnitude/near-limit cases (e.g., very large bases with tiny negative exponents) where results straddle exactly `1.0` vs predecessor.
  - Underflow boundary sweeps for `pow(2, negative fractional exponents)` around binary64 (`-1022.x`) and extended/quad (`-16382.x`) limits.
  - Symmetry checks with reciprocal base cases such as `pow(0.5, positive exponent)` mirroring `pow(2, negative exponent)`.

- **Dependencies and integration role**
  - Depends on glibc math test generation + runtime test harness that compares actual `pow` outputs/flags/`errno` to this file.
  - Depends on architecture/type-specific long double implementations (`intel96`, `m68k96`, `ibm128`) and rounding-mode control in floating-point environment.
  - `xfail:ibm128-libgcc` entries indicate known toolchain/runtime deviations integrated into expected-results policy.

- **Risks / maintenance concerns**
  - Highly platform-sensitive: rounding, underflow signaling, and `errno` behavior can differ across ABI/toolchain revisions.
  - `xfail` expectations can stale out (fixed upstream but still marked expected-fail, or regressions masked).
  - File is generated and huge; manual edits are error-prone and can desynchronize from generator logic.

- **Study notes**
  - Key reading strategy: treat this as a machine oracle, not algorithm source.
  - Most informative regions are transition zones: values just above/below 1, and exponent thresholds where zero/subnormal/normal boundaries flip.
  - Cross-format comparisons here are useful for diagnosing long-double backend differences and underflow-flag policy mismatches.
