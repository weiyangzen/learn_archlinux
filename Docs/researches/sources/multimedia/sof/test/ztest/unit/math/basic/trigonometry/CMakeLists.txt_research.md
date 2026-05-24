# Research: sources/multimedia/sof/test/ztest/unit/math/basic/trigonometry/CMakeLists.txt

Source group: `group-026130-49aeb8e56c4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/test/ztest/unit/math/basic/trigonometry/CMakeLists.txt`
- **Purpose:** Builds the Zephyr Ztest unit target for SOF trigonometry math code on host.
- **Important symbols/config:** `SOF_ROOT` path backtracks to repo root; compile defs force host/unit-test context: `CONFIG_ZEPHYR_POSIX=1`, `CONFIG_LIBRARY=1`, `UNIT_TEST=1`.
- **Dependencies:** Zephyr build system (`find_package(Zephyr)`), SOF headers (`zephyr/include`, `src/include`), math sources (`trig.c`, `lut_trig.c`, `atan2.c`), libc math (`-lm`).
- **Integration role:** Pulls production math implementation directly into the test app (not mocks), so ztest validates real fixed-point trig paths.
- **Risks:** Relative `SOF_ROOT` is brittle to directory moves; host compile flags may diverge from firmware build-time behavior.
- **Study notes:** If trig sources split/rename, this file must be kept in sync or tests silently stop covering intended code.

## FILE: `sources/multimedia/sof/test/ztest/unit/math/basic/trigonometry/atan2_tables.h`
- **Purpose:** Static test vectors for `sofm_atan2_32b`.
- **Important symbols/config:** `ATAN2_TEST_TABLE_SIZE=256`; arrays `atan2_test_y`, `atan2_test_x` (Q1.31-like integer domain), `atan2_test_ref` (Q29 radians).
- **Dependencies:** `<stdint.h>` only; consumed by `trig_test.c`.
- **Integration role:** Provides deterministic coverage including edge cases (`x==0`, `y==0`, min/max int values).
- **Risks:** Hand-edited drift risk vs generator script; fixed vectors may miss algorithm regressions outside sampled space.
- **Study notes:** Treat as generated artifact; regenerate via `atan2_tables.m` when algorithm scale/format expectations change.

## FILE: `sources/multimedia/sof/test/ztest/unit/math/basic/trigonometry/atan2_tables.m`
- **Purpose:** Generates `atan2_tables.h` vectors and references from MATLAB/Octave `atan2`.
- **Important symbols/config:** `num_points=256`, `rand('seed',42)` for determinism, forced edge-case slots, quantization using `q31_scale=2^31`, output angle in Q29 (`q29_scale=2^29`).
- **Dependencies:** MATLAB/Octave math + local helper functions (`export_*`) in same file.
- **Integration role:** Source of truth for atan2 test dataset quality and reproducibility.
- **Risks:** Uses legacy RNG seeding API (`rand('seed',...)`), which can differ across environments; script writes year dynamically, causing header churn.
- **Study notes:** First 21 samples are intentionally structured edge cases before random corpus; keep that intent if changing sample count.

## FILE: `sources/multimedia/sof/test/ztest/unit/math/basic/trigonometry/prj.conf`
- **Purpose:** Minimal Zephyr test config.
- **Important symbols/config:** `CONFIG_ZTEST=y`; `CONFIG_SOF_FULL_ZEPHYR_APPLICATION=n`.
- **Dependencies:** Zephyr Kconfig.
- **Integration role:** Ensures this target is a unit-test app, not full SOF application bring-up.
- **Risks:** Very lean config means hidden dependency additions in source may fail unless explicitly enabled.
- **Study notes:** Good baseline for host-only math tests; keep small to reduce unrelated subsystem noise.

## FILE: `sources/multimedia/sof/test/ztest/unit/math/basic/trigonometry/testcase.yaml`
- **Purpose:** Twister metadata for selecting/running this test suite.
- **Important symbols/config:** Tags (`SOF`, `unit_test`, `math`, `trigonometry`), `integration_platforms: native_sim`, `arch_exclude: xtensa`, test id `sof.unit.math.basic.trigonometry`.
- **Dependencies:** Zephyr Twister test runner.
- **Integration role:** Restricts execution to host simulation and excludes DSP architecture targets.
- **Risks:** Host-only execution can hide target-architecture numeric/ABI differences.
- **Study notes:** `platform_allow: native_sim` duplicates intent of `integration_platforms`, reinforcing host-only gating.

## FILE: `sources/multimedia/sof/test/ztest/unit/math/basic/trigonometry/trig_tables.h`
- **Purpose:** Reference lookup tables for sin/cos/asin/acos validation (plus degree mapping table).
- **Important symbols/config:** `sin_ref_table`, `cos_ref_table`, `asin_ref_table`, `acos_ref_table`, `degree_table`; comments indicate generation from libc functions.
- **Dependencies:** Included directly by `trig_test.c`; no compile-time logic.
- **Integration role:** Defines expected floating-point outputs against which fixed-point implementations are tolerance-checked.
- **Risks:** Large embedded constants increase maintenance cost; reference provenance (older toolchain note) may introduce tiny cross-toolchain expectation mismatches.
- **Study notes:** Table lengths are implicitly coupled to test loops via `ARRAY_SIZE`; changing one table shape impacts multiple tests.

## FILE: `sources/multimedia/sof/test/ztest/unit/math/basic/trigonometry/trig_test.c`
- **Purpose:** Ztest suite validating SOF fixed-point trigonometric APIs and LUT/atan2 behavior.
- **Important symbols/config:** Tolerances (`CMP_TOLERANCE_*`), conversion constant `DEGREES_TO_RADIANS`, helper `round_to_nearest_int`, test cases:
  - `test_sin_32b_fixed`, `test_sin_16b_fixed`
  - `test_cos_32b_fixed`, `test_cos_16b_fixed`
  - `test_asin_32b_fixed`, `test_asin_16b_fixed`
  - `test_acos_32b_fixed`, `test_acos_16b_fixed`
  - `test_sin_lut_16b_fixed`
  - `test_atan2`
- **Dependencies:** Zephyr Ztest; SOF math headers (`trig.h`, `cordic.h`, `lut_trig.h`); fixed-point macros from `format.h`/`format_generic.h`; generated/static tables headers.
- **Integration role:** Regression harness migrated from legacy CMocka to Zephyr-native tests, exercising real math source files linked by CMake.
- **Risks:** Tolerances are tight and implementation-specific; helper rounding behavior is custom and can subtly bias boundary inputs; tests rely on static tables rather than property/fuzz checks.
- **Study notes:** `test_atan2` tracks max observed delta and prints it, useful for tuning tolerance when changing atan2 internals.

