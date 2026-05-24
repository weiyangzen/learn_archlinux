## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-powr` (chunk `ec5a84f8240e-00002-of-00007`)

### Purpose
This chunk is generated test-oracle data for `powr` in glibc/libm, not implementation code.  
It records expected outcomes across floating-point formats, rounding modes, and exception/errno behavior for many edge/near-boundary inputs.

### Important symbols / configuration visible
- Function under test: `powr`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Result/status tags:
  - `inexact-ok`
  - `underflow`, `overflow`
  - `errno-erange` / `errno-erange-ok`
  - `plus_infty`
  - `xfail:ibm128-libgcc` (known expected failures on that platform/toolchain combo).

### Dependencies and assumptions
- Depends on libm test harness behavior for:
  - per-rounding-mode execution (`fenv` control),
  - exception flag checks,
  - errno checks.
- Depends on architecture-specific floating formats and long-double implementations (notably `intel96`, `m68k96`, `ibm128`).
- Depends on external toolchain/runtime details for some xfails (`ibm128-libgcc`).

### Integration role
- Acts as a golden-output baseline consumed by automated math tests.
- Validates cross-platform numerical consistency and standards-adjacent behavior (rounding direction, exceptional conditions), including tolerated known divergences (`xfail`).

### Risks / fragility
- High brittleness to tiny numeric drift: one-ULP differences can flip expected hex literals.
- Platform/toolchain variance is significant (already visible via `xfail` cases).
- Rounding/errno coupling is easy to regress if test environment mishandles `fenv` or errno state.
- Large generated artifacts are difficult to review manually and can hide meaningful regressions in noise.

### Study notes
- This chunk heavily stresses:
  - bases extremely close to `1` (`0x1p+0`, `0x1.000000...p+0`, just below 1),
  - large positive/negative exponents,
  - transitions among normal/subnormal/zero/infinity.
- Pattern to understand quickly:
  - base `<1` with large positive exponent -> underflow toward 0,
  - base `<1` with large negative exponent -> overflow,
  - base `==1` -> `1` with `inexact-ok` in many cases.
- `xfail:ibm128-libgcc` entries are intentional known deviations, not immediate failures.
