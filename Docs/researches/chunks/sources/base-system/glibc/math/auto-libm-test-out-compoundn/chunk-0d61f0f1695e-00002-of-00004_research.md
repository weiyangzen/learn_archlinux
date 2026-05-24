## `sources/base-system/glibc/math/auto-libm-test-out-compoundn` (chunk `00002/00004`)

### Purpose
This chunk is generated expected-output data for glibc `libm` tests of `compoundn(x, n)` (behavior matches `(1+x)^n`). It enumerates reference results across rounding modes, floating formats, and edge-case inputs.

### Important symbols / structure
- Case headers: `compoundn <x> <n>`
- Expected lines:  
  `= compoundn <rounding> <format> <x> <nLL> : <expected> : <status-flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status tags: `inexact-ok`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`, `xfail:ibm128-libgcc`

### Dependencies
- glibc math test harness/parser for auto-generated libm outputs
- IEEE-754 rounding/exception behavior and `errno`
- Target-specific floating ABI support (notably long double variants and `ibm128` behavior)

### Integration role
Acts as a golden oracle for regression testing `compoundn` across platforms and rounding modes. CI/test runs compare runtime results against this file to detect numerical/exception regressions.

### Risks observed in this chunk
- Strong platform sensitivity (different last bits by format/rounding are expected but easy to mis-handle in test logic).
- Known expected failures for `ibm128` (`xfail:ibm128-libgcc`) can mask real regressions if scope is not tightly maintained.
- Extreme exponents (`-2`, `-1`, `2`, and very large `LL` like `0x7fffffffffffffff`) drive many underflow/overflow boundaries; parser/normalization bugs are likely failure points.
- Chunk is partial (starts/ends mid-stream), so local interpretation must avoid assuming full-case completeness.

### Study notes
- Boundary behavior near `x ≈ -1` is heavily exercised, including tiny positive results and flush-to-zero/`min_subnorm` transitions by rounding mode.
- Positive huge-`x` with negative `n` verifies reciprocal-underflow behavior and `errno` expectations.
- Tiny `|x|` cases confirm near-1 behavior with directional rounding deltas (especially visible in `upward` results).
- `n = 2` and `n = -2` blocks are useful sanity anchors (`(1+x)^2` and reciprocal square) before reading extreme-value cases.
