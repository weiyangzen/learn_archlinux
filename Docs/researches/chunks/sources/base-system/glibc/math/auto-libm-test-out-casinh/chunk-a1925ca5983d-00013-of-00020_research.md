## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-casinh` (bytes 3145728–3407872)

### Purpose
This chunk is generated **expected-output data** for `casinh` complex math tests in glibc’s auto-libm test corpus.  
It records reference results plus accepted FP exception behavior across rounding modes and FP formats.

### Important symbols / configuration visible in this chunk
- Record prefix: `= casinh ...`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status tags:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`
- Data shape:
  - Inputs are complex pairs `(real imag)` in hex-float form.
  - Outputs are expected `(real imag)` in hex-float form.
- Strong focus areas in this chunk:
  - tiny/subnormal magnitudes (`0x8p-152`, `0xf.8p-1028`, `0x4p-1076`, `0x1.fp-16385`)
  - signed-zero combinations (`±0`, `-0x0p+0`)
  - values near branch-sensitive points (`imag ~ ±1`, e.g. `0x0.ffffffffffffffffp0`, `±0x1p+0`)

### Dependencies
- Depends on glibc’s libm test-generation pipeline (this file is data, not implementation code).
- Depends on platform FP semantics:
  - rounding mode handling
  - underflow/errno behavior
  - long-double format differences (notably `ibm128` vs IEEE-like formats).

### Integration role
- Feeds the libm regression/validation harness as oracle data for `casinh`.
- Ensures behavior is checked across architectures and rounding modes, not just default nearest rounding.
- Captures acceptable exception behavior (`inexact`, underflow + errno expectations) alongside numeric outputs.

### Risks / review concerns
- **Parser fragility risk:** line format is dense; any tooling that parses this must handle per-format/per-rounding variants.
- **Architecture divergence risk:** `ibm128` frequently includes `underflow errno-erange-ok` where others may not; tests must not over-generalize.
- **Signed-zero correctness risk:** many cases distinguish `+0` vs `-0` in outputs.
- **Partial-chunk caveat:** this chunk ends mid-line, so local reasoning here is incomplete by itself.

### Study notes
- Treat this as a conformance matrix: same input swept over all rounding modes and FP formats.
- Repeated constants (e.g. `0x1.921fb5...`) indicate stable analytic targets (branch-related imaginary parts).
- For debugging failures, compare in order:
  1. rounding mode mismatch,
  2. FP format/ABI mismatch,
  3. exception-tag mismatch (`underflow` / `errno-erange-ok`),
  4. sign-of-zero mismatch.
