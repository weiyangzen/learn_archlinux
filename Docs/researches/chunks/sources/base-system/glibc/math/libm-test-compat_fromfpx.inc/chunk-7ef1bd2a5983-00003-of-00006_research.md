## CHUNK Notes: `sources/base-system/glibc/math/libm-test-compat_fromfpx.inc` (chunk-7ef1bd2a5983-00003-of-00006)

### Purpose
This chunk is a dense test vector table for `fromfpx` behavior in glibc libm compatibility tests. It validates rounding outcomes plus floating-point exception / `errno` side effects across many input values and mode combinations.

### Important symbols and configuration
- `TEST_fiu_M(...)`: primary test macro used repeatedly in this chunk.
- `fromfpx`: function under test.
- Rounding-mode-like selectors:
  - `FP_INT_UPWARD`
  - `FP_INT_DOWNWARD`
  - `FP_INT_TOWARDZERO`
  - `FP_INT_TONEARESTFROMZERO`
  - `FP_INT_TONEAREST`
- Expected status flags:
  - `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`
  - `INVALID_EXCEPTION`
  - `ERRNO_EDOM`, `ERRNO_UNCHANGED`
- Sentinel/parameters:
  - `IGNORE` used where result is not expected/invalid-domain path.
  - `UINT_MAX` used as an extreme value for one integer argument (likely a width/precision control input to `fromfpx`).
- Precision guards:
  - `#if MANT_DIG >= 53` and `#if MANT_DIG >= 64` enable extra edge tests for higher-precision FP formats.

### What this chunk specifically covers
- Extensive decimal half/quarter cases (`±3.5`, `±3.75`, `±4.25`, `±4.5`, …).
- Large sets of hexadecimal FP literals around boundaries (e.g., `0x1.000002p0`, `0x2.fffffcp-1`, etc.).
- Explicit “`±1ulp` around key values” testing (comment in chunk confirms this intent).
- Symmetry checks for positive and negative inputs under each mode.
- Repeated checks that invalid parameter combos map to `INVALID_EXCEPTION|ERRNO_EDOM`, while valid conversions typically keep `ERRNO_UNCHANGED` and may set `INEXACT_EXCEPTION`.

### Dependencies and integration role
- Depends on glibc math test harness macro layer (definitions for `TEST_fiu_M`, flag constants, and assertion machinery are outside this chunk).
- Depends on FP environment/errno semantics from libc + fenv behavior.
- Acts as data-driven input for repository-wide libm conformance/compat regression runs.

### Risks and maintenance concerns
- Highly repetitive manual vectors: easy to introduce copy/paste inconsistency.
- Behavior is tightly tied to standards interpretation for exceptions/errno; implementation or standard updates may require bulk expectation updates.
- Only a partial chunk is visible (starts/ends mid-sequence), so local completeness cannot be assumed from this excerpt alone.

### Study notes
- Next useful step is to inspect `TEST_fiu_M` definition to decode argument positions exactly (especially the integer parameter before expected value).
- Cross-check how `fromfpx` defines domain-invalid conditions versus rounding-width constraints, since many cases intentionally expect `EDOM+INVALID`.
- Consider script-based generation/verification of these tables to reduce human error for future edits.
