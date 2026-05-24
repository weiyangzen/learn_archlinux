## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-casin` (bytes 2883584–3145728)

### Purpose
This chunk is an auto-generated **oracle/output dataset** for `casin` (complex arc-sine) conformance tests in glibc `libm`, not implementation code. It records expected results across floating-point formats and rounding modes.

### Important symbols / configuration seen
- Function under test: `casin`.
- Per-case format appears as:
  - input header line (e.g., `casin 0x... 0x...`)
  - many expected lines like `= casin <rounding> <format> <real_in> <imag_in> : <real_out> <imag_out> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Result-status markers: `inexact-ok`, plus frequent `underflow errno-erange-ok` for tiny/subnormal regimes.
- Stress points heavily represented:
  - branch/endpoint neighborhoods near `±1` and values just below (`0xf.ffff...p-4`, `0xf.ffff...p0`-style encodings),
  - signed zeros (`0.0`, `-0.0`),
  - subnormals/tiny magnitudes (`0x1.fp-1025`, `0xf.8p-1028`, `0x8p-152`),
  - sign-symmetry pairs and conjugate-like variants (`x±iy`, `-x±iy`).

### Dependencies (inferred from file role/name and content)
- Consumed by glibc/libm test harness as expected-output reference.
- Coupled to platform FP semantics (rounding mode control, type width/encoding).
- Likely generated from higher-precision reference machinery during glibc test generation.

### Integration role
- Acts as a regression baseline for `casin` correctness across architectures/ABIs.
- Validates not only numerical outputs but also FP exception/errno behavior in edge zones (notably underflow paths).

### Risks / review attention
- High brittleness: tiny ULP changes can flip expected hex literals and fail tests.
- Architecture sensitivity: `ibm128` often diverges in low bits/underflow behavior; easy source of cross-target failures.
- Signed-zero handling is explicitly tested; implementations that normalize `-0` to `+0` can regress.
- Chunk is partial and ends mid-record (`... inexact-o`), so conclusions must be limited to observed slice.

### Study notes
- Use this chunk to map **where** `casin` is most fragile: near branch boundaries and in subnormal imaginary/real components.
- If investigating failures, first classify by:
  1. rounding mode,
  2. FP format family,
  3. exception/errno expectation (`underflow errno-erange-ok` vs plain `inexact-ok`).
- Symmetric case blocks suggest quick consistency checks for odd/even/sign properties before deep numeric debugging.
