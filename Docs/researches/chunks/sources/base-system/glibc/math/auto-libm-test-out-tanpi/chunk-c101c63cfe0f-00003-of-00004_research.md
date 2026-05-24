## Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-tanpi` (bytes 524288–786432)

### Purpose
This chunk is generated **expected-output data** for `tanpi` (`tan(pi*x)`) in glibc libm tests. It records per-input expected results across floating formats and rounding modes, including known expected failures.

### Important Symbols / Configuration Seen
- Function under test: `tanpi`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Result/status tags:
  - `inexact-ok` (inexact exception acceptable/expected)
  - `xfail-rounding:ibm128-libgcc`
  - `xfail:ibm128-libgcc`
- Test vector style: decimal and hex literals, including huge magnitudes (e.g. around `2^48`, `2^60`, `2^108`) and near-boundary neighbors.

### Dependencies (Visible/Implied by Format)
- Depends on a surrounding libm test runner/parser that understands this line grammar.
- Depends on architecture-specific floating ABI coverage (notably extended precision and IBM long double variants).
- Depends on xfail configuration keyed to `ibm128-libgcc` behavior.

### Integration Role
- Acts as a cross-platform oracle for `tanpi` correctness and rounding behavior.
- Captures tricky argument-reduction regions:
  - moderate values (`1.51`, `1.76`, `100.x`, `1234.56`)
  - very large values near exact integers where `tanpi` should be `±0` or tiny signed zero
  - near-neighbor inputs showing 1-ULP direction differences by rounding mode.
- Positive/negative paired cases validate sign symmetry and signed-zero handling.

### Risks / Fragility
- Extremely brittle to formatting changes; parsers likely require exact token layout.
- Large-input cases are sensitive to argument reduction; small implementation/toolchain differences can flip expected last bits.
- `ibm128-libgcc` xfails indicate known non-portable rounding behavior; can mask real regressions if over-broad.
- Heavy presence of `inexact-ok` means pass/fail may rely on precise exception expectations.

### Study Notes
- Verify in adjacent chunks where these expectations are generated/consumed (to confirm parser semantics and xfail matching rules).
- Pay special attention to:
  - signed zero expectations at huge integer-like inputs
  - xfail scope (`rounding` vs general) for `ibm128-libgcc`
  - consistency of tonearest vs directed rounding in boundary cases.
