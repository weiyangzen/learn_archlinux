## `sources/base-system/glibc/math/auto-libm-test-out-compoundn` (chunk `00003/00004`)

### Purpose
This chunk is generated **libm conformance output** for `compoundn`, capturing expected results across floating-point formats, rounding modes, and extreme `long long` exponents. It acts as a golden oracle for regression testing, not executable logic.

### Important symbols / configuration observed
- Function under test: `compoundn`.
- Rounding modes encoded per case: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Sentinel integer exponents:
  - `9223372036854775807LL` (`LLONG_MAX`)
  - `(-9223372036854775807LL-1)` (`LLONG_MIN`)
- Expected-result/status tags:
  - `plus_infty`
  - `inexact-ok`
  - `overflow` / `underflow`
  - `errno-erange` / `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure cases)

### Dependencies
- glibc/libm math test harness that parses this output format.
- Runtime floating-point environment (rounding-mode control).
- `errno` behavior checks for range errors.
- Architecture/libgcc-specific long-double/IBM128 handling (explicitly seen in `xfail:ibm128-libgcc` cases).

### Integration role
- Provides cross-architecture expected behavior for `compoundn` edge semantics:
  - huge positive exponents -> overflow paths,
  - huge negative exponents -> underflow paths,
  - tiny-magnitude inputs near min/subnormal boundaries,
  - rounding-direction sensitivity at ULP boundaries.
- Used to catch numerical/regression drift in libm implementations and backend variants.

### Risks / hotspots
- **Platform fragility:** results differ by FP format/ABI; easy to misread as regressions if test environment rounding/format differs.
- **Known-failure debt:** recurring `xfail:ibm128-libgcc` may mask new regressions on IBM128 paths.
- **Boundary density:** many near-neighbor literals (hex tweaks) mean high sensitivity to parser/rounding bugs.
- **`errno` policy variance:** `errno-erange` vs `errno-erange-ok` distinctions are subtle and easy to break in refactors.

### Study notes
- Record schema is consistent:  
  `= compoundn <rounding> <type> <x> <n> : <expected> : <flags...>`
- This chunk heavily stresses:
  - `n = LLONG_MAX/LLONG_MIN`,
  - `x` around `0`, `±min`, `±min_subnorm`, tiny powers of two (`2^-64`, `2^-58`, `2^-57`), and representative finite values (`0.001`, `0.123456`, `12.3456`).
- Pattern highlights:
  - For large positive `n`, many cases overflow to max finite or `plus_infty` depending on rounding.
  - For large negative `n`, many cases underflow to `0` or minimal subnormal depending on rounding.
  - `upward` often differs by 1 ULP from other modes, as expected in correctly-rounded edge tests.
