## `sources/base-system/glibc/math/libm-test-compat_fromfp.inc` (chunk `00006/00006`)

- **Purpose**
  - This tail chunk is the compatibility test matrix for `fromfp` in libm, focused on boundary/overflow behavior across rounding modes and integer-width limits.
  - It validates both numeric result selection and side effects (`errno`, exception flags) for legacy-compat behavior (gated to `GLIBC_2_43`).

- **Important symbols / configuration**
  - `TEST_fiu_M(...)`: core test-case macro used repeatedly with inputs like `fromfp, <value>, <FP_INT_* mode>, <width>, <expected>, <flags>`.
  - Rounding-mode enums under test: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
  - Expected status flags include combinations such as `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`, `NO_INEXACT_EXCEPTION`.
  - Precision-conditional blocks: `#if MANT_DIG >= 64` and `#if MANT_DIG >= 72` expand cases for higher-precision floating formats.
  - Harness entrypoints:
    - `compat_fromfp_test()` uses `ALL_RM_TEST(... RUN_TEST_LOOP_fiu_M ...)`.
    - `do_test()` runs it only if `TEST_COMPAT(libm, COMPAT_VER, GLIBC_2_43)`.

- **Dependencies**
  - Heavy reliance on surrounding libm test framework macros/types (`ALL_RM_TEST`, `RUN_TEST_LOOP_fiu_M`, `TEST_COMPAT`, flag constants, `MANT_DIG`).
  - Depends on libc/libm compatibility-version machinery and per-target floating-format configuration.

- **Integration role**
  - This chunk is effectively the final execution glue for the file: it finishes the giant static test table, defines the per-feature test runner, and hooks into the generic `do_test()` entrypoint for compat test suites.

- **Risks / fragility points**
  - Architecture sensitivity: expected pass/fail boundaries depend on `MANT_DIG` and exact floating representation.
  - Rounding-edge brittleness: values around `.7f/.8/.81` and signed limits (`INT64_MAX`, `-INT64_MAX-1`) are easy places for regressions.
  - Exception/`errno` contract strictness: tests assert exact side-effect behavior, so implementation changes can break compat even when numeric outputs look reasonable.

- **Study notes**
  - Read this as a pattern grid: for each probe value, compare behavior across all rounding modes and bit-width constraints (`0`, `1`, `31/32/33`, `63/64`, `UINT_MAX`).
  - The main intent is not just rounding correctness; it is overflow classification and legacy ABI-visible error signaling.
