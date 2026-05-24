# Research: sources/multimedia/sof/test/ztest/unit/math/basic/complex/test_complex_polar_reference.m

Source group: `group-026129-d6b5edba23a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/test/ztest/unit/math/basic/complex/CMakeLists.txt`
- **Purpose:** Defines a Zephyr `ztest` unit-test app for SOF complex/polar math conversions.
- **Important symbols/config:** `SOF_ROOT` path backtracks to repo root; compile defs `CONFIG_ZEPHYR_POSIX=1`, `CONFIG_LIBRARY=1`, `UNIT_TEST=1`; includes SOF headers from `zephyr/include` and `src/include`.
- **Dependencies:** Zephyr build system (`find_package(Zephyr)`), SOF math sources (`complex.c`, `sqrt_int32.c`, `trig.c`, `atan2.c`), test source `test_complex_polar.c`, host libm (`target_link_libraries(... m)`).
- **Integration role:** Pulls production math implementation directly into host-native unit binary, so tests validate real SOF codepaths rather than mocks.
- **Risks:** Hard-coded relative `SOF_ROOT` is fragile to directory moves; test links multiple math units explicitly, so upstream source split/rename can silently break coverage or build.
- **Study notes:** This file is the coverage boundary for what logic is actually under test.

### FILE: `sources/multimedia/sof/test/ztest/unit/math/basic/complex/prj.conf`
- **Purpose:** Minimal Zephyr test configuration.
- **Important symbols/config:** `CONFIG_ZTEST=y`; `CONFIG_SOF_FULL_ZEPHYR_APPLICATION=n` keeps build in unit-test mode.
- **Dependencies:** Zephyr Kconfig resolution.
- **Integration role:** Ensures this target builds as a focused unit test, not a full SOF app image.
- **Risks:** Sparse config may rely on transitive defaults; future Zephyr/SOF Kconfig shifts could change behavior.
- **Study notes:** Good place to add explicit knobs if deterministic host behavior becomes an issue.

### FILE: `sources/multimedia/sof/test/ztest/unit/math/basic/complex/test_complex_polar.c`
- **Purpose:** Verifies bidirectional conversion between `icomplex32` (Q1.31) and `ipolar32` (Q2.30 magnitude, Q3.29 angle) against precomputed references.
- **Important symbols/config:** `COMPLEX_ABS_TOL=1.2e-8`, `MAGNITUDE_ABS_TOL=7.1e-8`, `ANGLE_ABS_TOL=2.0e-5`; test cases `ZTEST(math_complex, test_icomplex32_to_polar)` and `test_ipolar32_to_complex`; suite `ZTEST_SUITE(math_complex, ...)`.
- **Dependencies:** SOF APIs `sofm_icomplex32_to_polar`, `sofm_ipolar32_to_complex`; Zephyr `ztest`; reference arrays from `test_complex_polar_tables.h`; `fabs` from `<math.h>`.
- **Integration role:** Numerical regression guard for fixed-point math primitives used by SOF DSP pipelines.
- **Risks:** Angle tolerance is much looser than magnitude/real/imag (expected for phase quantization, but may mask subtle angle regressions); uses `printf` diagnostics in tests (can be noisy in CI logs); only checks 1000 predetermined points.
- **Study notes:** Worst-case tracking (`delta_*_max`) is useful for tuning tolerances and identifying boundary-value failures.

### FILE: `sources/multimedia/sof/test/ztest/unit/math/basic/complex/test_complex_polar_reference.m`
- **Purpose:** Octave/MATLAB generator for test vectors and C header fixture.
- **Important symbols/config:** `num_points=1000`; spiral trajectory in complex plane; quantization scales `2^31`, `2^30`, `2^29`; emits `test_complex_polar_tables.h` via helper functions `export_define`/`export_array`.
- **Dependencies:** Octave/MATLAB runtime, basic plotting and complex math functions.
- **Integration role:** Offline source of truth for deterministic fixture regeneration and reference provenance.
- **Risks:** Regeneration requires external toolchain not enforced by build; `int32` cast behavior near limits must match expectations; generated year changes header copyright.
- **Study notes:** Script intentionally clips re/im to `[-1,1]`, so dataset stresses saturation edges and phase wrap behavior.

### FILE: `sources/multimedia/sof/test/ztest/unit/math/basic/complex/test_complex_polar_tables.h`
- **Purpose:** Generated fixed-point reference dataset for 1000 test points.
- **Important symbols/config:** `TEST_COMPLEX_POLAR_NUM_POINTS`; arrays `test_real_values`, `test_imag_values`, `test_magnitude_values`, `test_angle_values` (`int32_t`).
- **Dependencies:** Included directly by the C test.
- **Integration role:** Removes runtime dependency on Octave and makes CI deterministic.
- **Risks:** Very large literal blob is hard to review manually; fixture drift/corruption can go unnoticed without regeneration checks; some magnitude entries appear locally non-smooth around high indices, worth validating against generator output when updating vectors.
- **Study notes:** Treat as generated artifact; edits should come from `.m` script, not hand modifications.

### FILE: `sources/multimedia/sof/test/ztest/unit/math/basic/complex/testcase.yaml`
- **Purpose:** Zephyr Twister metadata for selecting and tagging the test.
- **Important symbols/config:** Tags (`SOF`, `unit_test`, `math`, `complex`); `integration_platforms: native_sim`; `arch_exclude: xtensa`; test id `sof.unit.math.basic.complex` with `platform_allow: native_sim`.
- **Dependencies:** Twister test runner.
- **Integration role:** Constrains execution to host simulation, matching this test’s POSIX/libm-oriented setup.
- **Risks:** Host-only scope means no direct coverage of target DSP architecture differences.
- **Study notes:** `arch_exclude` + `platform_allow` duplication is intentional belt-and-suspenders filtering.

