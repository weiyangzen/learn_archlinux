### `sources/base-system/glibc/math/libm-test-compat_ufromfp.inc` (chunk 1/4)

- **Purpose**
  - Defines compatibility test vectors for pre-C23 `ufromfp` in glibc `libm`, focusing on conversion-to-`uintmax_t` behavior across rounding modes, width constraints, exceptions, and `errno`.

- **Important symbols/configuration**
  - `COMPAT_VER` is built from `FIRST_VERSION_libm_` + `FUNC_TEST(ufromfp)` using token-concat macros.
  - Test block is gated by `#if TEST_COMPAT(libm, COMPAT_VER, GLIBC_2_43)`, so it only runs when that compatibility symbol path is relevant.
  - Declares and binds compat entrypoint:
    - `uintmax_t FUNC_TEST(compat_ufromfp)(FLOAT, int, unsigned int);`
    - `compat_symbol_reference(... FUNC_TEST(ufromfp), COMPAT_VER);`
  - Main dataset: `static const struct test_fiu_U_data compat_ufromfp_test_data[]`.
  - Uses all integer-rounding modes: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
  - Width stress values repeatedly include `0`, small widths, `64`, and `UINT_MAX`.
  - Precision-dependent cases are gated by `#if MANT_DIG >= 53`, `>= 64`, `>= 106`.

- **Dependencies**
  - `<shlib-compat.h>` and `<first-versions.h>` for symbol-version compatibility plumbing.
  - `"libm-test-driver.c"` for test infrastructure (`TEST_fiu_U`, expectation flags, data structs, `FUNC_TEST`/`FLOAT` test parametrization).

- **Integration role**
  - Acts as a large conformance matrix feeding the libm test harness for legacy symbol behavior, ensuring old symbol versions still match documented error/rounding semantics.
  - Mixes hand-written corner cases and generated coverage (`gen-fromfp-tests.py` marker appears in this chunk).

- **Behavior covered in this chunk**
  - Invalid-domain coverage: infinities, NaNs (qNaN/sNaN and signed variants), large out-of-range magnitudes, negative values for unsigned conversion, and width `0` (expected `INVALID_EXCEPTION|ERRNO_EDOM`).
  - Valid zero behavior: `±0` accepted for nonzero widths with unchanged `errno`.
  - Extensive boundary checks around bit-width thresholds and exact integers (`0x3fffff`, `0x400000`, `...`, up through 64-bit boundaries).
  - Fractional inputs near 0 and 1 (including subnormals and precision-specific edge literals) to validate rounding-mode-dependent outcomes.

- **Risks / review hotspots**
  - Very large generated table is brittle and hard to manually audit; accidental drift between generator logic and expected flags is easy.
  - Behavior depends on target floating precision (`MANT_DIG`); some architectures may miss important edge coverage if guards exclude blocks.
  - Heavy dependence on harness macros means subtle macro changes can silently alter many expectations.
  - This chunk ends mid-entry (`0x0.fffffffff...`), so registration/execution glue and later-case balance are not visible yet.

- **Study notes**
  - Use this file to infer glibc’s compatibility contract for `ufromfp`: domain errors, width semantics, and rounding guarantees are encoded directly in expected flags/results.
  - Next chunk(s) should be checked for:
    - how `compat_ufromfp_test_data` is consumed/registered,
    - closing coverage for remaining fractional/tie cases,
    - any per-type overrides or harness hooks not visible here.
