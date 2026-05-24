# Research: sources/multimedia/sof/test/cmocka/src/audio/drc/drc_math_test.c

Source group: `group-026101-85e0af3cd422`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/test/cmocka/src/audio/drc/CMakeLists.txt`

**Purpose**
- Defines a `cmocka` unit test target `drc_math_test` for DRC fixed-point math validation.

**Important symbols / configuration**
- `cmocka_test(drc_math_test ...)` compiles test plus production sources directly into the test binary.
- Includes both generic and HiFi3 implementations:
  - `src/audio/drc/drc_math_generic.c`
  - `src/audio/drc/drc_math_hifi3.c`
- Adds math support sources:
  - `src/math/numbers.c`
  - `src/math/exp_fcn.c`
  - `src/math/exp_fcn_hifi.c`
- `target_include_directories(... ${PROJECT_SOURCE_DIR}/src/audio)` enables `<drc/drc_math.h>` include path.

**Dependencies**
- Build-time dependency on `cmocka` CMake helper/macro (`cmocka_test`).
- Source-level dependency on SOF DRC and math implementation files.

**Integration role**
- Bridges unit test code with real DSP math code paths, likely validating algorithm behavior across architecture-specific variants in a single test binary.

**Risks**
- Compiling multiple backend variants together can hide symbol-selection assumptions (e.g., weak/alias or compile-time dispatch behavior).
- Test reliability depends on the exact implementation linked; CMake order and build flags may influence which path is exercised.

**Study notes**
- Check `drc_math.h` and linked `.c` files for dispatch mechanism (compile-time macro vs runtime selection) to confirm what this test actually covers.


### FILE: `sources/multimedia/sof/test/cmocka/src/audio/drc/drc_math_test.c`

**Purpose**
- Validates `drc_inv_fixed()` numeric accuracy against a floating-point reference across wide input ranges and multiple Q-format conversions.

**Important symbols / configuration**
- `TEST_POINTS 500`: sample count across `[1, INT32_MAX]`.
- Tolerance profiles:
  - `T1` (`q_in=12`, `q_out=30`): very strict absolute/relative tolerances.
  - `T2` (`q_in=22`, `q_out=26`)
  - `T3` (`q_in=31`, `q_out=20`)
- `drc_inv_ref(...)`: reference reciprocal using `double`, `round`, and int32 saturation.
- `drc_math_inv_fixed_test_helper(...)`:
  - Computes bit-exact difference count and max absolute/relative error.
  - Fails immediately if tolerance exceeded (`assert_true(false)`).
- Test entry points:
  - `test_function_drc_inv_fixed_q12_q30`
  - `test_function_drc_inv_fixed_q22_q26`
  - `test_function_drc_inv_fixed_q31_q20`
- `cmocka_set_message_output(CM_OUTPUT_TAP)` configures TAP output for CI parsing.

**Dependencies**
- External: `cmocka`, libc math (`fabs`, `round`), stdint/types.
- Internal: `<drc/drc_math.h>` for `drc_inv_fixed`.

**Integration role**
- Regression guard for DRC reciprocal fixed-point core math, which is typically used in compressor/limiter parameter normalization and gain computations.
- Ensures implementation remains numerically bounded across extreme int32-domain inputs and varied precision mappings.

**Risks**
- Relative error computed as `abs_delta / fy1`; if `fy1` were zero it would be unsafe, though with `x>=1` and reciprocal this should stay nonzero in tested domains.
- Uses sparse uniform stepping over huge domain; may miss localized worst cases near quantization or approximation boundaries.
- Reference uses `double`; if target implementation intentionally differs in rounding mode/tie behavior, strict bit-exact counts may vary while tolerance still passes.
- `1 << q_in`/`1 << q_out` uses signed int shifts; current tested values (<=31) are practical but worth watching for undefined behavior concerns at boundaries on some compilers/settings.

**Study notes**
- Inspect `drc_inv_fixed` implementation details (lookup/polynomial/normalization) to map why tolerance tiers differ by Q-format pair.
- Add focused edge-case vectors (powers of two, transition points, near saturation, small-x region) if deeper confidence is needed beyond 500-point sweep.

