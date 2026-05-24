# Research: sources/base-system/glibc/sysdeps/loongarch/nofpu/math-tests-exceptions.h

Source group: `group-002768-206f751a758e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/loongarch/nofpu/Implies`

**Purpose**
- Declares an architecture sysdeps implication: LoongArch `nofpu` builds should include `ieee754/soft-fp`.

**Important symbols / configuration**
- Single line: `ieee754/soft-fp`.
- In glibc sysdeps resolution, this acts as a dependency hint so soft-float IEEE-754 helper code is selected for this target variant.

**Dependencies**
- Depends on glibc’s sysdeps/Implies mechanism and the presence of `ieee754/soft-fp` implementation directories.
- Indirectly tied to build-time target selection for LoongArch soft-float ABI/profile.

**Integration role**
- Connects LoongArch no-FPU configuration to the software floating-point backend.
- Ensures math/FP behavior is provided through soft-fp paths instead of hardware-FPU-specialized paths.

**Risks**
- If sysdeps ordering or implication resolution changes, wrong FP backend could be chosen.
- Soft-fp behavior/performance tradeoffs apply; ABI mismatches could surface if mixed with hard-float assumptions elsewhere.

**Study notes**
- Verify where this implication lands in final sysdeps search order for LoongArch nofpu.
- Cross-check with LoongArch hard-float sysdeps to understand divergence points.

---

## FILE: `sources/base-system/glibc/sysdeps/loongarch/nofpu/math-tests-exceptions.h`

**Purpose**
- Configures glibc math test capabilities for FP exception-flag tests on LoongArch soft-float (`nofpu`) targets.

**Important symbols / configuration**
- Include guard: `LOONGARCH_NOFPU_MATH_TESTS_EXCEPTIONS_H`.
- Capability macros all disabled:
  - `EXCEPTION_TESTS_float 0`
  - `EXCEPTION_TESTS_double 0`
  - `EXCEPTION_TESTS_long_double 0`
- Comment states exception-flag setting is supported on hard-float, not soft-float.

**Dependencies**
- Consumed by glibc math test framework headers/suites that gate exception-related test cases via these macros.
- Assumes C floating exception model constants/APIs exist elsewhere, but explicitly opts out here.

**Integration role**
- Prevents unsupported exception-flag tests from running/failing on LoongArch no-FPU builds.
- Encodes target capability policy at per-type granularity (float/double/long double), currently uniform.

**Risks**
- Potential under-testing: real soft-fp behavior around exceptions may exist but is not validated by these tests.
- If soft-float support improves, stale `0` macros could hide new capability unless updated.

**Study notes**
- Compare with LoongArch hard-float version of this header to see expected enabled matrix.
- Trace test harness usage of `EXCEPTION_TESTS_*` to understand skipped coverage scope.

---

## FILE: `sources/base-system/glibc/sysdeps/loongarch/nofpu/math-tests-rounding.h`

**Purpose**
- Defines rounding-mode test support for LoongArch soft-float math tests.

**Important symbols / configuration**
- Include guard: `LOONGARCH_NOFPU_MATH_TESTS_ROUNDING_H`.
- Macros restrict supported test modes to nearest-even:
  - `ROUNDING_TESTS_float(MODE) ((MODE) == FE_TONEAREST)`
  - `ROUNDING_TESTS_double(MODE) ((MODE) == FE_TONEAREST)`
  - `ROUNDING_TESTS_long_double(MODE) ((MODE) == FE_TONEAREST)`

**Dependencies**
- Uses `FE_TONEAREST` (from floating-point environment definitions included by callers/framework).
- Consumed by math test infrastructure to filter rounding-mode permutations per type.

**Integration role**
- Gates rounding tests so nofpu target only executes “to nearest” cases.
- Aligns test expectations with soft-float limitations stated in comments.

**Risks**
- Reduced conformance coverage for directed round modes (`FE_DOWNWARD`, `FE_UPWARD`, `FE_TOWARDZERO`).
- If runtime/library later supports more modes, this file can silently keep tests narrowed until updated.

**Study notes**
- Inspect where rounding-mode loops are defined in glibc math tests to quantify skipped combinations.
- Compare with other soft-float architectures for consistency of policy and macro pattern.

