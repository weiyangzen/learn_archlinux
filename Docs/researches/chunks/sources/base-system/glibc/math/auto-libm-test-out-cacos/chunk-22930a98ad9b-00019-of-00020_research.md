### CHUNK Notes — `auto-libm-test-out-cacos` (chunk-22930a98ad9b-00019-of-00020)

File: [sources/base-system/glibc/math/auto-libm-test-out-cacos](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/math/auto-libm-test-out-cacos)

- **Purpose**
  - This chunk is generated expected-output data for `cacos` (complex arc-cosine) tests in glibc/libm.
  - It enumerates expected results for many boundary-value inputs, not implementation logic.

- **Important symbols/configuration in this chunk**
  - Test record shape: `= cacos <rounding> <format> <real-in> <imag-in> : <real-out> <imag-out> : <flags>`.
  - Rounding modes exercised: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats exercised: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations repeatedly used: `inexact-ok`, plus frequent `underflow errno-erange-ok` near tiny imaginary components.
  - Input sweeps heavily target branch/boundary zones: values at/near `±1`, `±0`, tiny/subnormal magnitudes (`0x8p-152`, `0x4p-1076`, `0xf.8p-16388`), and sign-of-zero variants.

- **Dependencies / external coupling**
  - Coupled to glibc math test harness/parser that consumes this text format.
  - Coupled to target floating-point model/ABI per format (`intel96`, `ibm128`, etc.), including rounding-mode behavior and exception/errno conventions.

- **Integration role**
  - Acts as oracle data for regression/conformance testing of `cacos` across architectures and FP modes.
  - Verifies correct branch handling, signed-zero behavior, tiny-imaginary underflow paths, and 1-ulp-level rounding differences.

- **Risks / fragility**
  - Highly platform-sensitive: extended-precision formats and rounding semantics differ by target, so expected lines are architecture-dependent.
  - Easy false failures if runtime rounding mode, exception handling, or errno policy is misconfigured.
  - Large generated corpus is hard to review manually; accidental regeneration drift can hide real behavior changes.
  - Signed-zero and near-branch-cut cases are especially brittle and easy to regress.

- **Study notes from this chunk**
  - Clear pattern near `Re(z)=±1`: real output tends toward `0` or `π`, while tiny imaginary outputs carry branch/sign information.
  - Conjugate/sign symmetry is visible via paired `±imag-in` cases and corresponding `±imag-out`.
  - `upward`/`downward` often differ by last-bit hex increments, confirming strict rounding-mode sensitivity checks.
  - Underflow+`errno-erange-ok` appears for very small imaginary parts, especially in `binary32/64` and `ibm128` rows.
