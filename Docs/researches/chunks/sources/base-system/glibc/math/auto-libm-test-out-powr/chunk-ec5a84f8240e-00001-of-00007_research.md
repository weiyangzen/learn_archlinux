## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-powr` (bytes 0-262144)

### Purpose
This chunk is generated test-oracle data for `powr` in glibc math tests, not implementation code.  
It enumerates expected outputs across rounding modes and floating-point formats for many `powr(base, exponent)` inputs, including edge/extreme values.

### Important symbols/configuration in the data
- Test case headers: lines like `powr 10 0`, `powr 0.0 max`.
- Result records: `= powr <rounding> <format> <x> <y> : <expected> : <flags>`.
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/exception annotations:
  - `inexact-ok`
  - `overflow`, `underflow`
  - `errno-erange`, `errno-erange-ok`
  - expected failures such as `xfail:ibm128-libgcc` and `xfail-rounding:ibm128-libgcc`.

### Dependencies and integration role
- Depends on glibc’s libm test harness/parser understanding this exact textual schema.
- Integrates as a golden reference for cross-architecture and cross-rounding conformance checks.
- `xfail` tags encode platform/toolchain-specific known deviations (notably `ibm128-libgcc`), so CI/test logic can distinguish regressions from known issues.

### Key behaviors visible in this partial view
- Strong coverage of:
  - exponent `±0`, large magnitudes, `min_subnorm`, `max`
  - `±0` bases with many exponent representations
  - overflow/underflow boundaries and rounding-direction-dependent finite-vs-infinity outcomes
  - high-precision decimal/hex literal variants to stress parser/rounding edges.
- Shows architecture-dependent expected differences and tolerated errno behavior.

### Risks
- Very brittle golden file: tiny formatting/value drift can cause widespread failures.
- Extensive `xfail` usage can mask new regressions if not periodically audited.
- Cross-format explosion makes manual review difficult; high chance of unnoticed stale expectations.
- This is a partial chunk ending mid-record, so full-case grouping/completeness cannot be validated from this slice alone.

### Study notes
- Read per test case: header first, then compare all rounding/format rows for that input pair.
- Treat `xfail*` rows as technical debt markers; track trend by count/category.
- When investigating failures, classify first by `(format, rounding, exception flags)` before numeric delta.
