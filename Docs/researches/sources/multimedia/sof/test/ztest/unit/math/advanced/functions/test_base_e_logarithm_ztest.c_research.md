# Research: sources/multimedia/sof/test/ztest/unit/math/advanced/functions/test_base_e_logarithm_ztest.c

Source group: `group-026127-72fc6acbcab3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/test/ztest/unit/math/advanced/functions/CMakeLists.txt`
- **Purpose**: Defines a Zephyr Ztest app that builds SOF advanced math unit tests plus SOF math source files directly into the test binary.
- **Important symbols/config**:
  - `SOF_ROOT` and `sof_top_dir` for locating SOF tree and UUID registry generation.
  - `target_compile_definitions`: `CONFIG_ZEPHYR_POSIX=1`, `CONFIG_LIBRARY=1`, `UNIT_TEST=1`.
  - `target_sources`: test files + implementation files (`power.c`, `base2log.c`, `log_10.c`, `log_e.c`, `exp_fcn.c`, `sqrt_int16.c`, `exp_fcn_hifi.c`).
  - `sof_append_relative_path_definitions(app)` for SOF path macros.
- **Dependencies**: Zephyr build system, SOF CMake helpers (`misc.cmake`, `uuid-registry.cmake`), SOF headers, generated UUID header.
- **Integration role**: Bridge layer between Zephyr test harness and SOF math code under test.
- **Risks**:
  - `exp_fcn_hifi.c` is listed but comment says conditional/xtensa-specific behavior; host/native build coverage may not match DSP-optimized paths.
  - Tight coupling to SOF tree layout via deep relative paths.
- **Study notes**: This file is the authoritative map of exactly which implementations are exercised.

### `sources/multimedia/sof/test/ztest/unit/math/advanced/functions/prj.conf`
- **Purpose**: Minimal Zephyr test config.
- **Important symbols/config**:
  - `CONFIG_ZTEST=y` enables Ztest framework.
  - `CONFIG_SOF_FULL_ZEPHYR_APPLICATION=n` keeps build as unit-test style, not full SOF app.
- **Dependencies**: Zephyr Kconfig resolution.
- **Integration role**: Ensures fast, focused unit test configuration.
- **Risks**: Minimal config may omit behaviors that only appear in full-application builds.
- **Study notes**: Useful baseline for adding test-only Kconfig flags without runtime app overhead.

### `sources/multimedia/sof/test/ztest/unit/math/advanced/functions/test_base10_logarithm_ztest.c`
- **Purpose**: Verifies `log10_int32()` fixed-point base-10 log accuracy against MATLAB/Octave references.
- **Important symbols/config**:
  - `CMP_TOLERANCE = 0.0000071279028671`.
  - `common_log10_ref_table[]` (UQ4.28 reference).
  - `uv[]` input vector in Q32.0.
  - `BUILD_ASSERT` enforces vector/reference size match.
- **Dependencies**: `sof/math/log.h`, `math.h`, Zephyr `ztest`.
- **Integration role**: Regression guard for `src/math/log_10.c`.
- **Risks**:
  - Numeric tolerance tightly tuned to current implementation; algorithmic changes may require retuning.
  - Uses floating-point comparison path in test logic.
- **Study notes**: Conversion check is `clogfxp / (1 << 28)` vs reference.

### `sources/multimedia/sof/test/ztest/unit/math/advanced/functions/test_base2_logarithm_ztest.c`
- **Purpose**: Tests `base2_logarithm()` fixed-point behavior against precomputed lookup references.
- **Important symbols/config**:
  - Includes `"log2_tables.h"` for reference data.
  - `CMP_TOLERANCE = 0.0000236785691029f`.
  - Uses `Q_CONVERT_QTOF(base2_logarithm(u[i]), 0)` and compares with Q16.16-scaled expectation.
  - Uses `memcpy_s` to copy `uv` into local buffer and validates return code.
- **Dependencies**: `sof/audio/format.h`, `sof/math/log.h`, `rtos/string.h`, Zephyr ztest.
- **Integration role**: Coverage for `src/math/base2log.c` fixed-point log pipeline.
- **Risks**:
  - Assumes secure C API (`memcpy_s`) behavior/platform availability in test environment.
  - Tolerance and scale arithmetic are easy places for silent mismatch if Q-format changes.
- **Study notes**: Error expression is based on normalized output `(double)y / (1 << 16)`.

### `sources/multimedia/sof/test/ztest/unit/math/advanced/functions/test_base_e_logarithm_ztest.c`
- **Purpose**: Validates natural log `ln_int32()` with MATLAB/Octave table.
- **Important symbols/config**:
  - `CMP_TOLERANCE = 0.0000164133276926`.
  - `natural_log_lookup_table[]` in UQ5.27.
  - Inputs `uv[]` in Q32.0.
- **Dependencies**: `sof/math/log.h`, standard `math.h`, Zephyr ztest.
- **Integration role**: Regression test for `src/math/log_e.c`.
- **Risks**:
  - Same fixed-point scaling sensitivity (`/ (1 << 27)`).
  - Large embedded reference table maintenance cost.
- **Study notes**: Straight one-loop compare; simpler than base2/base10 tests (no memcpy or extra helpers).

### `sources/multimedia/sof/test/ztest/unit/math/advanced/functions/test_exponential_ztest.c`
- **Purpose**: Multi-part validation for exponential-related math APIs:
  - `sofm_exp_approx()`
  - `sofm_exp_fixed()`
  - `sofm_db2lin_fixed()`
- **Important symbols/config**:
  - Several tolerances (`ULP_TOLERANCE`, absolute/relative tolerances per subtest).
  - Helper functions: `saturate32`, `gen_testvector_linspace_int32`, `ref_exp`, `test_exp_with_input_value`, `ref_db2lin`.
  - Input ranges include broad and focused domains (`-16..16`, `-11.5..7.6245`, `-128..128 dB`).
- **Dependencies**: `sof/math/exp_fcn.h`, `sof/audio/format.h`, `sof/common.h`, `math.h`, `rtos/string.h`, Zephyr logging/ztest.
- **Integration role**: Primary behavioral guard for `src/math/exp_fcn.c` and db-to-linear conversion logic.
- **Risks**:
  - Relative error tolerances are intentionally very loose near zero (`1000.0`), so some regressions might still pass.
  - Reference generation uses host `exp()`/`pow()`, so host-libm differences can influence marginal cases.
- **Study notes**: This is the most comprehensive file; helper functions are reusable patterns for other numeric tests.

### `sources/multimedia/sof/test/ztest/unit/math/advanced/functions/test_scalar_power_ztest.c`
- **Purpose**: Tests `power_int32()` over base/exponent grids using MATLAB-derived table.
- **Important symbols/config**:
  - Includes `"power_tables.h"` (base vector `b`, exponent vector `e`, expected `power_table`).
  - `CMP_TOLERANCE = 0.0000150363575813f`.
  - Declares `ZTEST_SUITE(math_advanced_functions_suite, ...)` (suite registration point).
- **Dependencies**: `sof/math/power.h`, `sof/audio/format.h`, `sof/common.h`, Zephyr logging/ztest, libm.
- **Integration role**: Regression test for `src/math/power.c`; also anchors the shared Ztest suite.
- **Risks**:
  - If suite registration file is excluded/renamed, other `ZTEST(...)` cases may not run as expected.
  - Dense grid increases coverage but may still miss edge saturation domains outside table range.
- **Study notes**: Nested loop compares Q16.15 normalized result against table entries.

### `sources/multimedia/sof/test/ztest/unit/math/advanced/functions/test_square_root_ztest.c`
- **Purpose**: Validates fixed-point square root `sofm_sqrt_int16()` against a large reference table.
- **Important symbols/config**:
  - `CMP_TOLERANCE = 0.0001689942`.
  - `sqrt_ref_table[]` and `uv[]` (Q4.12 inputs, includes duplicated `UINT16_MAX` tail values).
  - Uses `Q_CONVERT_QTOF(..., 12)` for output normalization.
  - `memcpy_s` + `BUILD_ASSERT` guard.
- **Dependencies**: `sof/math/sqrt.h`, `sof/audio/format.h`, `sof/common.h`, `rtos/string.h`, Zephyr ztest.
- **Integration role**: Direct guard for `src/math/sqrt_int16.c`.
- **Risks**:
  - Very large literal tables are error-prone to edit/review.
  - Last duplicated max entries may hide off-by-one table indexing issues unless intentionally documented elsewhere.
- **Study notes**: Uses conditional assert block (`if (diff > CMP_TOLERANCE)`) to improve failure message relevance.

### `sources/multimedia/sof/test/ztest/unit/math/advanced/functions/testcase.yaml`
- **Purpose**: Zephyr test manifest entry for this suite.
- **Important symbols/config**:
  - Test id: `sof.unit.math.advanced.functions`.
  - `platform_allow: native_sim`; `integration_platforms: [native_sim]`.
  - `build_only: false` means execute, not compile-only.
  - Rich `tags` for filtering/discovery.
- **Dependencies**: Zephyr test runner (`twister`) metadata parsing.
- **Integration role**: Connects source-level tests to CI/test orchestration.
- **Risks**:
  - Native-sim-only coverage misses architecture-specific DSP paths (notably HiFi/Xtensa behavior).
- **Study notes**: If expanding platform coverage, this file is the first control point.

