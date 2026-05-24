## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk-c7d9c49f87ec-00012-of-00017)

### Purpose
This chunk is auto-generated `pow` conformance output from glibc’s libm test pipeline. It records expected/observed results across floating-point formats, rounding modes, and exceptional conditions for extreme inputs (especially values near `-1`, `1`, and very large-magnitude exponents).

### Important symbols / configuration in this chunk
- Per-case header form: `pow <x> <y>`
- Per-result form:  
  `= pow <roundmode> <format> <x> <y> : <result> : <status-tags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- Formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status tags seen heavily:
  - `inexact-ok`
  - `underflow`, `overflow`
  - `errno-erange`, `errno-erange-ok`
  - `plus_infty`
  - `xfail:ibm128-libgcc` (known expected failures on that toolchain path)

### Dependencies and environment assumptions
- Depends on IEEE-754 behavior plus active rounding-mode control.
- Depends on arch-specific long double formats (`intel96`, `m68k96`, `ibm128`, `binary128`).
- Depends on libm + libgcc interactions (explicitly visible via `xfail:ibm128-libgcc`).
- Depends on errno/exception policy used by glibc test harness for range errors.

### Integration role
- Serves as a golden-output artifact for regression testing of `pow`.
- Encodes expected cross-platform differences rather than enforcing one uniform value.
- Used by test comparison tooling to detect behavioral drift while allowing tagged expected failures.

### Risks / fragility areas
- `xfail` entries can hide real regressions if not periodically revalidated.
- Boundary behavior (subnormal minima, overflow edge, sign/rounding transitions) is highly sensitive to tiny algorithm or toolchain changes.
- Cross-format discrepancies (especially `ibm128` vs `binary128`) increase maintenance complexity.
- Heavy reliance on `errno-erange` expectations may break under different math-error handling modes.

### Study notes
- Strong recurring pattern: underflow cases return `0` for most rounding modes but smallest subnormal for `upward`.
- Overflow pattern: `downward`/`towardzero` often clamp to max finite while `tonearest`/`upward` produce `plus_infty`.
- Cases around `-1` with huge exponents are used to stress integer-exponent detection and sign/parity logic.
- This chunk is data-only (no implementation), so algorithm intent must be inferred from repeated behavioral signatures.
