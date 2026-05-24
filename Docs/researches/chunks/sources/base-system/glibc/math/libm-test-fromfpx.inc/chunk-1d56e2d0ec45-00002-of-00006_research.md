## CHUNK Notes: `sources/base-system/glibc/math/libm-test-fromfpx.inc` (bytes 262144–524288)

### Purpose
This chunk is a large **test-vector matrix** for `fromfpx` in glibc’s `libm` test suite.  
It validates conversion behavior across:
- rounding modes (`FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`)
- many magnitude/sign classes (large integers, boundary values, subnormals, fractions around 0.5, and non-integers > 1)
- expected FP exceptions + errno side effects.

### Important symbols / configuration seen
- `TEST_fiu_f(fromfpx, input, mode, <int-param>, expected, flags)`
- Expected-result sentinels: `qnan_value`, `minus_zero`, literal integers.
- Status flags: `INVALID_EXCEPTION`, `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Precision gating:
  - `#if MANT_DIG >= 53`
  - `#if MANT_DIG >= 64`
  - `#if MANT_DIG >= 106`
  - `#if MANT_DIG >= 113`
  These gates enable extra edge cases only for wider floating formats.

### Dependencies and harness coupling
- Depends on libm-test macro infrastructure (`TEST_fiu_f`, flag constants, canonical values like `qnan_value`/`minus_zero`).
- Depends on floating environment + errno checking in the test runner.
- Uses constants such as `min_subnorm_value`, `min_value`, `INT64_MAX`, `UINT_MAX` from surrounding test context/headers.

### Integration role
This is a **conformance/regression oracle** for `fromfpx` behavior.  
It encodes expected outcomes for both normal conversion and error/exception signaling, including architecture/type-specific cases via `MANT_DIG` guards.

### Key behavioral patterns visible in this chunk
- **Range/parameter invalidity** is expected to yield `qnan_value` + `INVALID_EXCEPTION|ERRNO_EDOM`.
- Exact representable integer cases expect no inexact + unchanged errno.
- For `|x| < 1`, outputs vary by rounding mode and sign, including explicit `minus_zero` checks.
- Tie-sensitive region around `±0.5` distinguishes `FP_INT_TONEAREST` vs `FP_INT_TONEARESTFROMZERO`.
- Large boundary constants around 64-bit limits and near power-of-two transitions are heavily covered.

### Risks / maintenance concerns
- Very high duplication and combinatorial density; easy to introduce copy/paste mistakes.
- Semantics of the 4th argument in `TEST_fiu_f` are critical but not self-explanatory in this chunk alone.
- Behavior depends on fenv/errno implementation details; platform differences can cause fragile failures.
- `MANT_DIG`-gated coverage means some bugs only appear on specific float formats.

### Study notes
- Next step: read macro definitions/usages of `TEST_fiu_f` and `fromfpx` wrapper setup to pin exact meaning of the 4th parameter.
- Cross-check with C23 `fromfpx` spec language for tie-handling and domain error rules.
- If modifying tests, prefer generator-style approach or grouped helper macros to reduce manual matrix risk.
