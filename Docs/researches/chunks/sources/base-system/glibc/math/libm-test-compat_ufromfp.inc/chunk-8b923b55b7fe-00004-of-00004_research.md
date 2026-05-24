## `sources/base-system/glibc/math/libm-test-compat_ufromfp.inc` (CHUNK `...00004-of-00004`)

### Purpose (observed in this chunk)
- Final tail of a compatibility test table for `ufromfp`, focused on boundary/overflow behavior for large floating inputs near `2^63` and `2^64-1`.
- Verifies rounding-mode-sensitive integer conversion semantics, including when conversion should succeed vs raise domain errors.

### Important symbols and configuration
- `TEST_fiu_U(...)`: per-case test entries (function, input value, rounding mode, width, expected output, expected exception/errno flags).
- Rounding selectors used heavily:
  - `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Width parameter coverage includes `0`, `1`, `62`, `63`, `64`, `UINT_MAX` (stress for small/edge/max widths).
- Expected behavior flags:
  - success path: `NO_INEXACT_EXCEPTION | ERRNO_UNCHANGED`
  - failure path: `NO_INEXACT_EXCEPTION | INVALID_EXCEPTION | ERRNO_EDOM`
- Conditional precision gate: `#if MANT_DIG >= 72` adds extra near-boundary fractional cases (`...7fp0`, `...81p0`) for higher-precision formats.
- Execution plumbing:
  - `compat_ufromfp_test()` invokes `ALL_RM_TEST(... RUN_TEST_LOOP_fiu_U ...)`.
  - `do_test()` runs this only under `TEST_COMPAT(libm, COMPAT_VER, GLIBC_2_43)`.

### Dependencies and integration role
- Depends on surrounding test harness macros/types (`ALL_RM_TEST`, `RUN_TEST_LOOP_fiu_U`, `TEST_COMPAT`, exception/errno flag macros) defined elsewhere in libm test infra.
- Integrates as a version-gated compatibility regression suite entry for `GLIBC_2_43`, not unconditional core behavior testing.

### Risks / edge considerations
- Very macro-dense; correctness depends on shared macro semantics, so misdefined flags/macros could silently skew expectations.
- Architecture/format sensitivity: `MANT_DIG` branches mean behavior coverage differs by floating type precision.
- Boundary literals are extremely close to representational cliffs; accidental literal formatting changes can invalidate intent.

### Study notes
- This chunk is primarily “boundary matrix expansion”: same inputs across many rounding modes/bit widths to lock ABI-compatible outcomes.
- Key behavioral pattern:
  - Narrow widths often force `INVALID_EXCEPTION + EDOM`.
  - Width `64`/`UINT_MAX` permit specific saturated-looking results for in-range rounded values, but reject true overflow cases.
- Since this is chunk `4/4`, full interpretation of data structure setup/macros requires earlier file chunks.
