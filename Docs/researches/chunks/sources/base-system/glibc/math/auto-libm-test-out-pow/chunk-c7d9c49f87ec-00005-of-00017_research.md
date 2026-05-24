## `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk `00005/00017`)

### Purpose
This chunk is generated **expected-output data** for glibc `pow` tests, focused on extreme-magnitude cases and overflow behavior across rounding modes and floating formats.

### Important symbols / configuration seen
- Record shape is consistent:
  - `= pow <rounding> <format> <base> <exp> : <expected> : <status flags>`
- Rounding modes exercised: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats exercised: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/exception expectations:
  - `inexact-ok`
  - `overflow`
  - `errno-erange` / `errno-erange-ok`
- Platform expectation overrides:
  - `xfail:ibm128-libgcc` appears repeatedly for IBM long-double/libgcc combinations.
- Scenario separators include lines like:
  - `pow -max ...`
  - concrete stress inputs such as `pow -0x1p65 2`, `pow -0x1p513 5`, `pow -0x1p-65 -3`.

### Dependencies and assumptions
- Depends on glibc/libm test harness parsing this exact textual format.
- Depends on IEEE-754 rounding-mode control (`fenv`) and errno/exception handling behavior.
- Depends on per-format max finite values and infinities being represented exactly in hex-float literals.

### Integration role
- Acts as an oracle/baseline for automated math regression tests.
- Encodes cross-ABI consistency expectations for `pow` edge cases (overflow saturation vs infinity, sign on odd exponents, rounding-direction effects).
- Captures known toolchain-specific deviations (`xfail`) to keep CI signal usable.

### Risks / fragility
- Very high-volume generated data is hard to review manually; small semantic regressions can hide in noise.
- `xfail:ibm128-libgcc` can mask new regressions if not periodically revalidated.
- Rounding-sensitive expected values (especially near overflow boundaries) are brittle to backend/compiler/libgcc changes.
- Mixed use of `overflow errno-erange` vs `overflow errno-erange-ok` suggests nuanced expectations that are easy to misinterpret when updating tests.

### Study notes
- This chunk is dominated by:
  - negative bases with large positive integer exponents (parity-driven sign),
  - very small negative bases with negative exponents (reciprocal blow-up),
  - threshold sweeps around exponent families (`...+104`, `...+112`, etc.).
- Pattern to remember:
  - `tonearest/upward` often expects `±infty` on overflow,
  - `downward/towardzero` often expect largest finite magnitude with `overflow` flagged.
- Useful follow-up for understanding generation logic: compare against the corresponding `auto-libm-test-in`/generator files and pow-specific template inputs in glibc math tests.
