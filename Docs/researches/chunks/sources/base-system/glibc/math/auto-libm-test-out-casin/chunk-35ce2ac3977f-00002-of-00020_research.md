## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-casin` (chunk-35ce2ac3977f-00002-of-00020)

### Purpose
This chunk is machine-generated expected-output data for glibc `libm` tests of complex arc-sine (`casin`). It records per-case expected results plus FP exception/errno expectations under multiple rounding modes and floating-point ABIs.

### Important symbols / configuration seen
- Test target: `casin`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure on that config).
- Input patterns stress:
  - near-zero/subnormal magnitudes (e.g., `0x4p-1076`, `0xf.8p-16388`)
  - sign variants including `+0`/`-0`
  - branch-boundary-adjacent values around `±1`, and out-of-unit values like `±1.5`.

### Dependencies
- glibc libm auto-test harness that emits this oracle file.
- Platform FP environment behavior (rounding mode control, exceptions, errno semantics).
- Toolchain/runtime support for extended formats, especially `ibm128`/`libgcc`.

### Integration role
Acts as regression oracle data for libc math CI: computed runtime `casin` outputs are compared against these expected values per mode/type, including exception/errno behavior. This is cross-architecture conformance data, not implementation code.

### Risks / caveats
- Architecture/toolchain specificity is high; tiny last-bit differences are expected and encoded.
- `xfail:ibm128-libgcc` can hide real regressions if not periodically revalidated.
- Heavy reliance on decimal/hex literal exactness makes diffs noisy and hard to review manually.
- Chunk ends mid-record, so full case group/context is incomplete here.

### Study notes
- Strong symmetry patterns are visible across sign-flipped inputs (real/imag sign relationships).
- Rounding mode mostly changes ulp-level tail digits; behavior is consistent across formats.
- Underflow + `ERANGE` expectations are concentrated in very small-magnitude inputs and vary by format (`binary32`/`binary64` vs wider types).
- Results near `x=±1` show expected branch-sensitive behavior (real part near `π/2` with small imaginary perturbations).
