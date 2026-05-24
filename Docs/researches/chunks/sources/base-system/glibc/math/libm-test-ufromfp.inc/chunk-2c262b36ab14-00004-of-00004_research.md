### `sources/base-system/glibc/math/libm-test-ufromfp.inc` (CHUNK `chunk-2c262b36ab14-00004-of-00004`)

**Purpose**
- This tail chunk is the end of the `ufromfp` conformance test table plus the test entrypoints.
- It stress-tests `ufromfp` around integer-width boundaries, rounding-mode-dependent overflow, and very large exponent ranges.

**Important symbols / configuration**
- `TEST_fiu_f(...)`: primary test-case macro used throughout this chunk.
  - Pattern in this chunk: `ufromfp, <fp literal>, <FP_INT_* rounding mode>, <width>, <expected result>, <expected flags>`.
- Rounding modes exercised: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Error/exception expectations: combinations of `INVALID_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Sentinel-like expected value on invalid cases: `qnan_value` (used where conversion is expected to fail).
- Compile-time gates for type/platform coverage:
  - `#if MANT_DIG >= 64`, `>= 72`, `>= 80`
  - `#if MAX_EXP >= 1024`, `>= 16384`
- Final harness hooks:
  - `ufromfp_test()` calls `ALL_RM_TEST(...)` with `RUN_TEST_LOOP_fiu_f`.
  - `do_test()` invokes `ufromfp_test()`.

**Dependencies**
- Depends on libm test framework macros and loop runners defined elsewhere (`TEST_fiu_f`, `ALL_RM_TEST`, `RUN_TEST_LOOP_fiu_f`, `END`).
- Depends on floating-point/environment constants and exception/errno machinery from surrounding glibc math test infrastructure.
- Uses feature/config macros (`MANT_DIG`, `MAX_EXP`) to include only representable-relevant test sets.

**Integration role**
- Acts as data-driven validation content consumed by the shared libm test harness.
- This chunk appears to finalize the file: after large tables, it defines the concrete test function and `do_test` entrypoint used by the test runner.

**Risks / fragility**
- Highly sensitive to rounding semantics at exact half-ULP boundaries (`...7f`, `...8`, `...81` forms).
- Cross-architecture variability risk if FP environment, errno, or exception behavior differs from expected IEEE/C23 behavior.
- Large repetitive matrix increases maintenance risk (easy to introduce inconsistent expectation rows).
- Compat vs C23 boundary behavior is explicitly tested; regressions can occur when toggling standards/ABI modes.

**Study notes**
- Core pattern: for small `width` values, out-of-range conversions expect `INVALID_EXCEPTION|ERRNO_EDOM`; once `width` crosses threshold, same input becomes valid.
- Many cases are crafted so overflow validity depends on rounding mode (e.g., values just below/above powers of two).
- Includes explicit “out of range for compat functions, OK for C23” coverage, indicating standard-version behavioral differences are intentional and tested.
- Ends with extreme exponent-scale cases (`0x1p1023`, `0x1p16383`, fractional variants) gated by `MAX_EXP`, confirming broad-format portability goals.
