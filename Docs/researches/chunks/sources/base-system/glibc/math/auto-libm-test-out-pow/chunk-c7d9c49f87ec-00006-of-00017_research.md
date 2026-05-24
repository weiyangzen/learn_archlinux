## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-pow` (chunk-c7d9c49f87ec-00006-of-00017)

### Purpose
This chunk is generated expected-output data for `pow` conformance testing in glibc `libm`, focused on extreme-magnitude cases (overflow/underflow boundaries, huge exponents, tiny/huge negative bases, and sign behavior).

### Important symbols / structure
- Case header form: `pow <base> <exp>`
- Result row form:  
  `= pow <rounding> <format> <base> <exp> : <result> : <status-flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Frequent status markers:
  - `inexact-ok`
  - `overflow` / `underflow`
  - `errno-erange` and `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failures)

### Dependencies
- Depends on platform FP format/ABI behavior (including extended formats).
- Depends on rounding-mode and exception semantics (`fenv`-visible behavior).
- Depends on `errno` behavior for range errors.
- IBM long-double path shows dependency/variance tied to `libgcc` (`xfail:ibm128-libgcc`).

### Integration role
- Acts as oracle data for automated math regression tests, not implementation code.
- Validates cross-format consistency and acceptable per-rounding deviations at representational limits.
- Encodes expected infinities, finite saturation, signed zero, and signed overflow outcomes.

### Risks / watchpoints
- High brittleness: tiny numeric/rounding changes can create large diffs.
- `xfail` blocks may mask real regressions if they expand without review.
- Easy to misread `errno-erange-ok` vs `errno-erange` as equivalent; they encode stricter vs tolerated outcomes.
- Repeated near-duplicate cases (different literal forms of same boundary) can hide meaningful outliers.

### Study notes
- Strong pattern: negative base with odd/even integer exponent preserves/flips sign as expected, including at overflow.
- Rounding-mode impact is most visible at overflow/underflow edges (finite max vs `plus_infty`/`minus_infty`).
- Underflow tests explicitly check signed zero directionality.
- Many cases target exponent-range cliff points (`~2^52`, `~2^64`, `~2^104`, `~2^112`, `max`) to verify boundary transitions.
