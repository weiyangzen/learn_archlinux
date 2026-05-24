## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-fma` (chunk `d036e778f0d5-00002-of-00008`)

### Purpose
This chunk is generated expected-output data for glibc `fma` conformance tests, not implementation code. It enumerates `fma` results across rounding modes, FP formats, and edge-value combinations, plus expected exception/`errno` behavior.

### Important symbols / configuration encoded
- Record shape:  
  `= fma <rounding> <format> <a> <b> <c> : <expected-result> : <status-flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats/ABIs covered here: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags seen:
  - Exception expectations: `inexact`, `underflow`, `overflow`.
  - `errno` expectations: `errno-erange`, `errno-erange-ok`.
  - Known failures: `xfail:ibm128-libgcc`.
  - Special diagnostics: `missing-errno` case headers (e.g., `fma -min -min 0 missing-errno`, `fma max max min missing-errno`).

### What this chunk mainly covers
- Large underflow matrix for tiny operands, showing sign-of-zero/subnormal sensitivity by rounding mode.
- Overflow boundary matrix for near-max operands, including finite-max vs `plus_infty` outcomes by rounding mode.
- Cross-format divergence is explicit:
  - `binary64` often overflows where `intel96`/`binary128` remain finite.
  - `ibm128` frequently marked `xfail:ibm128-libgcc` around exception/overflow behavior.

### Dependencies and integration role
- Depends on glibc libm test harness parsing this exact textual schema.
- Depends on target floating-point format implementation and runtime/compiler behavior (notably libgcc paths for `ibm128`).
- Acts as baseline oracle for regression testing in glibc math CI and arch-specific test runs.

### Risks
- High brittleness: tiny FP/rounding changes can produce massive diffs.
- Platform/compiler drift risk, especially around `errno` and exception flags.
- `xfail` entries can hide real regressions if not periodically revalidated.
- Chunk ends mid-record (`= fma upward binary128 0xf.ffff...`), so this is a partial view and should not be treated as complete scenario coverage.

### Study notes
- For underflow cases, compare `upward` vs `downward` to see directed-rounding impact on zero/subnormal sign/magnitude.
- For overflow cases, track when expected result switches between max finite and `plus_infty`; this encodes the rounding-policy contract.
- Use `missing-errno` headers as targeted probes for libc `errno` edge semantics, not numeric-result correctness alone.
