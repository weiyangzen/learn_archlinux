## Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-div` (chunk-3df906acbc47-00010-of-00013)

### Purpose
This chunk is generated conformance data for `div` in glibc/libm “narrow” tests. It records expected results and FP side effects across formats, rounding modes, and edge-value combinations (especially underflow/subnormal boundaries).

### Important Symbols / Configuration Seen
- Operation under test: `div`.
- Per-case schema (observed):  
  `= div <rounding> <format>:arg_fmt(...) <lhs> <rhs> : <expected> : <flags/annotations>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered repeatedly: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Common flags/annotations:
  - FP/errno behavior: `inexact`, `underflow`, `errno-erange`, `errno-erange-ok`.
  - Expected failures: `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc`.
- Scenario headers include stress cases like `div -min_subnorm -max`, plus many sign/precision cases (`div 1 2`, `div 100.5 0.75`, near-1 quotients).

### Dependencies / Coupling
- Depends on glibc math test harness parsing this text format.
- Coupled to platform FP formats and rounding semantics (`fenv` behavior).
- Explicit dependency/variance marker for `ibm128` via `libgcc` (`xfail:ibm128-libgcc`).

### Integration Role
Acts as a golden-output oracle for regression checks in glibc math CI/build tests. It encodes exact expected outputs plus exception/errno expectations per target format and rounding mode.

### Risks / Caveats
- Large generated matrix is easy to misread manually; parser correctness is critical.
- Heavy `xfail` usage (especially `ibm128-libgcc`) can hide real regressions if expectations are stale.
- `errno-erange` expectations are highly environment/toolchain sensitive.
- This chunk ends mid-record (truncated tail), so it is not a complete logical section by itself.

### Study Notes
- Most of this chunk is boundary testing: tiny numerator ÷ huge denominator, and near-equal operands to probe rounding ties/ULP behavior.
- For review efficiency, sample by category:
  - underflow-to-zero vs minimal subnormal,
  - sign propagation,
  - rounding-mode deltas,
  - `ibm128` divergence vs other formats.
- Treat repeated blocks as generated cross-product expansion from a smaller case set.
