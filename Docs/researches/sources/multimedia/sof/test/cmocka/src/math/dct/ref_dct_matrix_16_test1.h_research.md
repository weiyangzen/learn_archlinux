# Research: sources/multimedia/sof/test/cmocka/src/math/dct/ref_dct_matrix_16_test1.h

Source group: `group-026117-e49f951fe39f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/sof/test/cmocka/src/math/dct/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/test/cmocka/src/math/dct/CMakeLists.txt)
- **Purpose:** Declares one cmocka unit test target `dct` and composes it from the test file plus math implementation sources.
- **Important symbols/config:** `cmocka_test(dct ...)` includes `dct.c`, `src/math/dct.c`, `trig.c`, `sqrt_int16.c`, and `common_mocks.c`.
- **Dependencies:** Project cmake macro `cmocka_test`, cmocka framework, SOF math sources.
- **Integration role:** Ensures DCT matrix tests are built against real DCT/trig/sqrt code while still linking common test mocks.
- **Risks:** Pulling implementation `.c` files directly into test target can hide link/interface issues that would appear with library-based linkage.
- **Study notes:** Good entry point for understanding exact unit-under-test boundary.

### [sources/multimedia/sof/test/cmocka/src/math/dct/dct.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/test/cmocka/src/math/dct/dct.c)
- **Purpose:** Validates generated 16-bit DCT matrices against fixed reference matrices for two parameter sets.
- **Important symbols/config:**
  - `dct_matrix_16_test(...)`: common checker.
  - Thresholds: `MATRIX_MULT_16_MAX_ERROR_ABS` = 2.5, `..._RMS` = 1.1.
  - Uses `struct dct_plan_16`, `mod_dct_initialize_16`, `mod_dct_free_16`, `mat_get_scalar_16b`.
  - Two test cases: `test_dct_matrix_16_test1`, `test_dct_matrix_16_test2`.
- **Dependencies:** cmocka, `<sof/math/dct.h>`, `<sof/math/matrix.h>`, `sqrt()` from libc math, reference headers.
- **Integration role:** Regression guard for quantized DCT matrix generation behavior in SOF math path.
- **Risks:**
  - `delta_max` is absolute, but tolerance values are floating-point while matrix entries are int16; tuning errors may mask small regressions.
  - On init failure, test calls `exit(EXIT_FAILURE)` instead of cmocka assert path.
- **Study notes:** The checker evaluates full matrix element-by-element and computes RMS/peak error, so it verifies both global and worst-case drift.

### [sources/multimedia/sof/test/cmocka/src/math/dct/mfcc_get_dct_matrix.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/test/cmocka/src/math/dct/mfcc_get_dct_matrix.m)
- **Purpose:** Matlab/Octave helper to generate DCT matrices (used for MFCC-style transforms), currently focused on DCT-II with orthonormal scaling.
- **Important symbols/config:**
  - Public function: `mfcc_get_dct_matrix(num_ceps, num_mels, type)`.
  - Internal generator: `create_dct(n_mfcc, n_mels, type, norm)`.
  - Supports `type==2` only; `type==3` marked not implemented.
  - `norm` options: `'ortho'` and `'none'`.
- **Dependencies:** Built-in Matlab/Octave math (`cos`, `sqrt`, `pi`), no SOF runtime dependency.
- **Integration role:** Produces floating-point baseline matrices for later quantization/export into C test vectors.
- **Risks:** Commented TODO about first cepstral weighting indicates potential convention mismatch vs some MFCC definitions.
- **Study notes:** `arg = pi / n_mels * (n + 0.5) * k` matches standard DCT-II basis construction.

### [sources/multimedia/sof/test/cmocka/src/math/dct/ref_dct.m](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/test/cmocka/src/math/dct/ref_dct.m)
- **Purpose:** Generates C header reference vectors/macros for DCT unit tests.
- **Important symbols/config:**
  - Main driver: `ref_dct()` defines two test scenarios (`23x13`, `42x42`, DCT_II, ortho, 16-bit).
  - `get_ref_dct_matrix(opt)` handles generation and export.
  - Quantization via `export_quant_qxy(..., 16, 15, false)` => Q1.15.
  - Flatten helper `mat_to_vec` uses `reshape(transpose(m), ...)`.
- **Dependencies:** External export utility functions (`export_*`) and `mfcc_get_dct_matrix`.
- **Integration role:** Source of truth for `ref_dct_matrix_16_test{1,2}.h` used by cmocka tests.
- **Risks:**
  - Script notes type/ortho params are “not supported” in generator path, so metadata macros may imply flexibility not actually exercised.
  - Reproducibility depends on external tooling versions (`export_get_git_describe` recorded in header comment).
- **Study notes:** Regenerating references should be done whenever DCT formulation or quantization policy changes.

### [sources/multimedia/sof/test/cmocka/src/math/dct/ref_dct_matrix_16_test1.h](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/test/cmocka/src/math/dct/ref_dct_matrix_16_test1.h)
- **Purpose:** Auto-generated reference data for DCT test case 1.
- **Important symbols/config:**
  - `DCT_MATRIX_16_TEST1_NUM_IN 23`
  - `DCT_MATRIX_16_TEST1_NUM_OUT 13`
  - `DCT_MATRIX_16_TEST1_TYPE DCT_II`
  - `DCT_MATRIX_16_TEST1_ORTHO true`
  - `dct_matrix_16_test1_matrix[299]` (23×13 flattened).
- **Dependencies:** Consumed by `dct.c` test; format determined by `ref_dct.m`.
- **Integration role:** Golden quantized matrix for regression comparison.
- **Risks:** Large static literal is hard to review manually; accidental regeneration with different numeric pipeline can create noisy diffs.
- **Study notes:** Size `299` confirms complete matrix payload (`num_in * num_out`).

### [sources/multimedia/sof/test/cmocka/src/math/dct/ref_dct_matrix_16_test2.h](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/test/cmocka/src/math/dct/ref_dct_matrix_16_test2.h)
- **Purpose:** Auto-generated reference data for DCT test case 2.
- **Important symbols/config:**
  - `DCT_MATRIX_16_TEST2_NUM_IN 42`
  - `DCT_MATRIX_16_TEST2_NUM_OUT 42`
  - `DCT_MATRIX_16_TEST2_TYPE DCT_II`
  - `DCT_MATRIX_16_TEST2_ORTHO true`
  - `dct_matrix_16_test2_matrix[1764]` (42×42 flattened).
- **Dependencies:** Included by `dct.c`; generated by Matlab export flow.
- **Integration role:** Larger-square-case golden matrix stresses symmetry/periodicity and broader coefficient coverage.
- **Risks:** Very large constant array increases maintenance cost and can obscure meaningful change during review.
- **Study notes:** Together with test1, this gives both non-square and square DCT validation coverage in the unit tests.

