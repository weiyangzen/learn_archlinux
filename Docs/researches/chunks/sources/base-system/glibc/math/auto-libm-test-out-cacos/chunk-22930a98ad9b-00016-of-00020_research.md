## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk-22930a98ad9b-00016-of-00020)

### Purpose
This chunk is an **auto-generated expected-output corpus** for glibc `libm` tests of `cacos` (complex arc-cosine), not implementation code.  
It records reference results and expected FP exceptions for many edge-case inputs.

### Important symbols / configuration seen
- Test record shape:
  - `= cacos <rounding> <fp-format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Rounding modes:
  - `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs:
  - `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status expectations:
  - `inexact-ok`, `underflow`, `errno-erange-ok`
  - Known expected failure tags like `xfail:ibm128-libgcc`
- Numeric patterns:
  - Frequent `0x1.921fb...p+0` (≈ π/2 real part)
  - Many subnormal/tiny inputs (`0x4p-1076`, `0xf.8p-16388`, `0x8p-152`)
  - Near-branch values around ±1 (`0x1p+0`, `0xf.fffffp-4`, `0xf.ffffffffffff8p-4`)

### Dependencies and integration role
- Depends on glibc’s libm test generator and target-format metadata.
- Consumed by the libm test harness as an oracle for correctness across:
  - architecture-dependent long-double formats
  - rounding-mode behavior
  - exception/errno semantics

### Risks / fragility points
- High susceptibility to platform/toolchain drift (especially `ibm128` + `libgcc`).
- Sign-of-zero and tiny imaginary parts are heavily validated; minor backend changes can fail many cases.
- Underflow/errno behavior differs by format, so false regressions are possible if environment expectations are misconfigured.

### Study notes
- This chunk focuses on **boundary/near-boundary complex inputs** and validates exact rounding-direction deltas in outputs.
- It is useful for understanding required numerical contracts (rounding + exception behavior), but not for understanding `cacos` algorithm internals directly.
