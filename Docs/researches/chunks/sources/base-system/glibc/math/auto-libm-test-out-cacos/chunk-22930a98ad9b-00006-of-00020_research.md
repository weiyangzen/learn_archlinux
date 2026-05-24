### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cacos` (bytes `1310720-1572864`)

**Purpose**
- This chunk is generated expected-output data for glibc `libm` tests of `cacos` (complex arc-cosine), not implementation code.
- It records reference results for many input edge cases across floating formats and rounding modes.

**Important symbols / configuration observed**
- Function label: `cacos`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations: `inexact-ok`, `underflow`, `errno-erange-ok`.
- Input/output are hex-float pairs (complex real/imag components), e.g. `cacos <re> <im>` and expected `<out_re> <out_im>`.

**Dependencies**
- Depends on glibc libm test harness/parser for this auto-generated format.
- Depends on architecture-specific long-double formats and FP environment behavior (`fenv` rounding, exception/errno behavior).

**Integration role**
- Acts as a cross-platform oracle used by automated math regression tests.
- Encodes tolerated/expected rounding differences per mode and per FP format, especially near branch points and tiny magnitudes.

**Risks**
- Very brittle to algorithm or constant changes: tiny ULP shifts can cause wide diff/failures.
- High maintenance cost if regenerated without strict reproducibility.
- Easy to misread manually due to dense repeated lines and per-ABI variation.
- This is a partial chunk: starts/ends mid-stream, so full case grouping context is incomplete here.

**Study notes**
- Strong focus on boundary cases around `±1`, signed zero (`0.0` vs `-0.0`), and subnormals (`0x4p-1076`, `0xf.8p-16388`, etc.).
- Sign of imaginary output tracks branch-cut behavior and signed-zero inputs.
- Some cases explicitly expect underflow + `ERANGE`, notably for extremely small imaginary outputs near `|x|>1`.

