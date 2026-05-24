## Chunk Notes: `sources/base-system/glibc/math/libm-test-compat_fromfpx.inc` (partial view)

### Purpose
This chunk defines compatibility tests for `fromfpx` (pre-C23 behavior) in glibc `libm`, focused on validating legacy symbol behavior and edge-case conversion semantics.

### Important symbols and configuration
- `COMPAT_VER` is derived from `FIRST_VERSION_libm_` + `FUNC_TEST(fromfpx)`.
- `#if TEST_COMPAT (libm, COMPAT_VER, GLIBC_2_43)` gates the whole block to compat-enabled builds.
- `compat_symbol_reference(...)` binds `FUNC_TEST(fromfpx)` calls to the compat symbol `FUNC_TEST(compat_fromfpx)`.
- Core dataset: `static const struct test_fiu_M_data compat_fromfpx_test_data[]`.
- Main test macro: `TEST_fiu_M(fromfpx, input, rounding_mode, width, expected, flags)`.
- Feature gating by precision:
  - `#if MANT_DIG >= 53`
  - `#if MANT_DIG >= 64`

### Dependencies
- `<shlib-compat.h>` and `<first-versions.h>` for symbol-version compatibility machinery.
- `"libm-test-driver.c"` for the test harness/macros.
- Generated content note in file: tests below a point come from `gen-fromfp-tests.py`.

### Integration role
This file acts as a compat-specific test vector source feeding the libm test driver. It ensures older-version `fromfpx` ABI/behavior remains stable, including errno and FP exception signaling.

### Behavioral coverage visible in this chunk
- Very broad table-driven matrix over:
  - Inputs: infinities, qNaN/sNaN, signed zeros, large magnitudes, many exact integer literals and boundary hex constants.
  - Rounding modes: `FP_INT_UPWARD`, `DOWNWARD`, `TOWARDZERO`, `TONEARESTFROMZERO`, `TONEAREST`.
  - Widths: `0`, small widths, `64`, `UINT_MAX`.
- Frequent expected flag patterns:
  - Invalid-domain cases: `INVALID_EXCEPTION | ERRNO_EDOM` (often with `NO_INEXACT_EXCEPTION`).
  - Successful exact conversions: `NO_INEXACT_EXCEPTION | ERRNO_UNCHANGED`.
- Observed policy pattern: many inputs are rejected when width is too small (or zero), accepted once width reaches threshold.

### Risks / review concerns
- Extremely large static table is hard to audit manually; correctness depends heavily on generator consistency.
- Compat guard can hide test coverage if symbol/version conditions do not match build config.
- This chunk is partial; execution wiring (how this array is consumed/asserted) is not visible here.

### Study notes
- Start by understanding `TEST_fiu_M` parameter semantics in `libm-test-driver.c`.
- Verify compat mapping path (`compat_symbol_reference`) before inspecting value-level cases.
- For maintenance, treat generated region as source-of-truth from `gen-fromfp-tests.py`; prefer regenerating over hand-editing.
