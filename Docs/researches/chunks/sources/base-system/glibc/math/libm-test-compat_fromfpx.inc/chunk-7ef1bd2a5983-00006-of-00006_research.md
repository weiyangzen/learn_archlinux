### `sources/base-system/glibc/math/libm-test-compat_fromfpx.inc` (chunk `...00006-of-00006`)

- **Purpose**
  - This chunk is the tail of compatibility test vectors for `fromfpx` in libm, focused on boundary/overflow behavior under different integer-rounding modes.
  - It validates old-ABI behavior (`compat`) rather than implementation code.

- **Important symbols / configuration**
  - `TEST_fiu_M(...)`: table entries with `(func, input, fp_int_round_mode, width/precision arg, expected_result, expected_flags)`.
  - Rounding mode args: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
  - Expected status flags: combinations of `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
  - Compile-time gating:
    - `#if MANT_DIG >= 64` and `#if MANT_DIG >= 72` enable precision-specific long-double edge cases.
    - `#if TEST_COMPAT (libm, COMPAT_VER, GLIBC_2_43)` controls whether this compat suite runs.
  - Runner glue:
    - `compat_fromfpx_test()` -> `ALL_RM_TEST(... RUN_TEST_LOOP_fiu_M ...)`
    - `do_test()` conditionally invokes `compat_fromfpx_test()`.

- **Dependencies**
  - Depends on glibc libm test harness macros (`ALL_RM_TEST`, `RUN_TEST_LOOP_fiu_M`, `TEST_fiu_M`).
  - Depends on floating-point exception/errno machinery and integer-limit constants (`INT64_MAX`, `UINT_MAX`).
  - Implicitly tied to platform FP format via `MANT_DIG`.

- **Integration role**
  - Acts as regression/spec lock for `fromfpx` conversion semantics at compatibility boundaries (notably near `0x7fffffff...`, `0x7fffffffffffffff...`, `0xffffffffffffffff...`, and negative extremes).
  - Ensures rounding-mode-sensitive overflow decisions remain stable across ABI compatibility version checks.

- **Risks / maintenance concerns**
  - Very large manually enumerated matrix: high risk of copy/paste or expectation drift.
  - Precision guards (`MANT_DIG`) can hide test coverage differences across targets.
  - Semantics are subtle: `IGNORE + INVALID_EXCEPTION + ERRNO_EDOM` vs numeric result + `INEXACT_EXCEPTION + ERRNO_UNCHANGED`; easy to misinterpret in future edits.

- **Study notes**
  - Pattern: if rounded result would exceed representable range for given width argument, tests expect invalid/`EDOM`; otherwise expect rounded integer with inexact.
  - Positive/negative cases are mirrored to validate sign-sensitive differences between upward/downward and nearest modes.
  - This final chunk also contains test entry points (`compat_fromfpx_test`, `do_test`), confirming this file is data-driven and harness-invoked.
