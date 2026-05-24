## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk-22930a98ad9b-00011-of-00020)

### Purpose
This chunk is generated expected-output data for `cacos` (complex arc-cosine) tests in glibc/libm. It records per-case reference results and expected floating-point exception behavior across formats and rounding modes.

### Important symbols / format
- `cacos <real> <imag>`: starts a test input case (complex input components in hex-float).
- `= cacos <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`: expected result line.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status flags seen: `inexact-ok`, `underflow`, `errno-erange-ok`.

### Dependencies
- Depends on glibc libm test-generation pipeline (auto-generated file, not hand-authored).
- Consumed by libm test harness that validates numeric outputs plus FP/errno behavior.
- Implies architecture-specific long-double backends are in scope (`intel96`, `m68k96`, `ibm128`, `binary128`).

### Integration role
This file is a golden-reference artifact used during regression testing of `cacos`. It ensures implementation changes do not alter:
- correctly rounded outputs per rounding mode,
- signed-zero behavior,
- exception/errno behavior for tiny/subnormal and near-branch inputs,
- cross-format consistency.

### Risks / gotchas
- Very sensitive to platform FP environment and long-double ABI; mismatches can look like regressions.
- `errno-erange-ok` and underflow expectations can differ by backend behavior if test environment is not aligned.
- Huge generated output is hard to review manually; accidental regeneration with different toolchain/options can create noisy diffs.

### Study notes
- This chunk heavily stresses edge regions: near zero, signed zero, tiny/subnormal imaginary parts, and near `±1` on the real axis.
- Clear conjugate/sign symmetry patterns appear (imaginary output sign flips with input imaginary sign).
- Near-branch behavior is explicit: tiny imaginary perturbations produce tiny signed imaginary outputs while real parts sit near expected constants (e.g., around `pi/2`, `0`, or `pi` depending on input region).

