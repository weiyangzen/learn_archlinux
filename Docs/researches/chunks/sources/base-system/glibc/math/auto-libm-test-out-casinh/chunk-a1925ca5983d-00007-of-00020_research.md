## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (`chunk-a1925ca5983d-00007-of-00020`)

- **Purpose:** This chunk is auto-generated reference output for `casinh` (complex inverse hyperbolic sine) in glibc/libm tests. It records expected results across floating-point formats and rounding modes, including exception/errno expectations.

- **Observed record structure:**  
  `= casinh <rounding> <format> <real-in> <imag-in> : <real-out> <imag-out> : <flags>`  
  plus case headers like `casinh <real-in> <imag-in>`.

- **Important symbols/configuration seen in this chunk:**
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers: `inexact-ok`, `underflow`, `errno-erange-ok`.
  - Heavy signed-zero coverage: `0x0p+0` vs `-0x0p+0`.
  - Boundary-focused inputs near branch/conditioning points: around `±1`, tiny values like `0x1p-106`, `0x8p-152`, `0xf.8p-1028`, and extended-precision literals.

- **Numerical behavior emphasized by this chunk:**
  - Sensitivity to rounding direction at ULP level (last hex digit flips by mode).
  - Cross-format differences in expected last bits.
  - Sign/symmetry checks for positive/negative real and imaginary parts.
  - Near `imag ≈ ±1`, outputs commonly show imaginary parts near hex `0x1.921fb...` (π/2 neighborhood), with tiny real/imag companions depending on input quadrant and mode.
  - Underflow+errno expectations are explicitly encoded for very small imaginary components in some formats.

- **Dependencies/integration role:**
  - Serves as golden data consumed by glibc’s math test harness (auto-libm tests).
  - Implicitly depends on platform FP format support, rounding-mode control (`fenv` behavior), and libm/errno exception policy.
  - Used to validate `casinh` correctness and reproducibility across architectures/ABIs.

- **Risks / review hotspots:**
  - Extremely brittle to implementation or toolchain changes (tiny last-bit differences can cause large diffs).
  - Architecture-specific format expectations (`intel96`/`m68k96`/`ibm128`) can mask portability issues.
  - Underflow + `errno` behavior may vary with configuration/compiler/libc settings, causing false failures if policy changes.
  - This is a partial chunk; no global pass/fail summary or generation metadata is visible here.

- **Study notes:**
  - When auditing regressions, group diffs by `(format, rounding mode, flag set)` first.
  - Prioritize cases with `underflow`/`errno-erange-ok` and signed-zero transitions; these are most policy-sensitive.
  - Treat hex-float literals as exact expectations, not approximate decimal values.
