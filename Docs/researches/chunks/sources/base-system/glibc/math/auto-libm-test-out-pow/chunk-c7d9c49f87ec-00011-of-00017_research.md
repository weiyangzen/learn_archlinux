## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk-c7d9c49f87ec-00011-of-00017)

### Purpose
This chunk is generated test-output data for `pow`, capturing expected results across floating-point formats, rounding modes, and edge-case operands (near 1, huge positive/negative exponents).

### Important symbols/configuration seen
- Record pattern:  
  `= pow <rounding> <format> <base> <exp> : <expected> : <flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/exception tags:
  - `inexact-ok`
  - `underflow errno-erange` / `errno-erange-ok`
  - `overflow errno-erange` / `errno-erange-ok`
  - `plus_infty`
  - `xfail:ibm128-libgcc` (expected failures on IBM128/libgcc path)

### Dependencies and integration role
- Depends on libm `pow` behavior, IEEE-754 rounding/exception semantics, and architecture-specific long-double formats.
- Acts as an oracle/baseline for glibc math test harness comparisons; failures indicate behavioral drift in `pow`, exception signaling, or platform ABI/toolchain differences.

### Risks in this area
- High sensitivity to platform/toolchain differences (`ibm128` xfails are frequent here).
- `errno`/underflow/overflow expectations are subtle and rounding-mode dependent; easy source of regressions.
- Very dense generated output can hide meaningful deltas in review unless diff tooling is precise.

### Study notes
- This chunk heavily stresses:
  - `x` very close to `1` and `1±ulp`,
  - very large-magnitude exponents,
  - sign-flipped exponents (overflow vs underflow symmetry).
- Useful invariant checks:
  - `pow(1, y) -> 1` across all modes/formats.
  - For `x<1`: large positive `y` tends to underflow; large negative `y` tends to overflow.
  - Upward rounding often yields smallest subnormal (`0x4p-...`/`0x8p-...`) where other modes produce `0`.
