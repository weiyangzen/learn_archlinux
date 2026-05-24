## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (chunk-a1925ca5983d-00011-of-00020)

### Purpose
This chunk is machine-generated expected-output data for `casinh` (complex inverse hyperbolic sine) tests.  
It records per-input expected real/imag results across rounding modes, FP formats, and exception expectations.

### Important symbols / configuration seen
- Test case header form: `casinh <real> <imag>`
- Result line form:  
  `= casinh <rounding> <format> <in_re> <in_im> : <out_re> <out_im> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status flags include: `inexact-ok`, `underflow`, `errno-erange-ok`

### Dependencies
- Depends on glibc/libm test harness consuming this text format as an oracle.
- Depends on IEEE-754 behavior (rounding modes, signed zero, subnormals, underflow signaling).
- Depends on platform-specific long-double encodings (`intel96`, `m68k96`, `ibm128`).

### Integration role
Acts as golden reference output for regression tests of `casinh` implementations across architectures and floating-point ABIs.

### Notable coverage in this chunk
- Symmetry-heavy cases: ±0.5 with tiny imaginary parts, ±tiny real with ±0.5, ±0 with tiny imaginary parts.
- Signed-zero behavior is explicitly exercised (`0.0` vs `-0.0` in inputs/outputs).
- Extreme tiny magnitudes/subnormals (`0x1.fp-129`, `0x1.fp-1025`, `0xf.8p-1028`) with expected underflow/errno behavior.
- Near branch-sensitive imaginary values around `±1` and `±0x0.fffffffffffff8p0`.
- Consistent mode-dependent last-bit differences showing rounding sensitivity.

### Risks
- Highly brittle by design: any tiny numerical algorithm, rounding, or errno/exception policy change can break expected lines.
- Cross-format differences (especially `ibm128` and 96-bit formats) are easy sources of false regressions if environment/config differs.
- Large generated file size makes manual review difficult; tooling/parsing correctness is critical.

### Study notes
- For future analysis, focus on invariants:
  - Conjugation and odd-symmetry patterns across sign-flipped inputs.
  - Correct signed-zero propagation.
  - Correct per-rounding last-bit movement.
  - Underflow + `errno-erange-ok` expectations only where specified (not uniform across all formats).
