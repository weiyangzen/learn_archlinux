# Research: sources/base-system/glibc/sysdeps/arm/nofpu/math-tests-exceptions.h

Source group: `group-002673-6fb2d420c9b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/arm/nofpu/Implies`
- **Purpose**: Declares an implied sysdeps dependency for ARM `nofpu` builds.
- **Important symbol/config**: Single line `ieee754/soft-fp` means this variant pulls in the software floating-point IEEE-754 implementation layer.
- **Dependencies**: Depends on glibc’s `ieee754/soft-fp` sysdeps subtree being available and selected by sysdeps resolution.
- **Integration role**: Acts as build-configuration glue so ARM no-FPU targets resolve FP behavior through soft-fp code paths instead of hardware-FPU-specific ones.
- **Risks**: If sysdeps ordering/selection is changed elsewhere, this implicit dependency could be bypassed, causing inconsistent FP behavior or missing symbols at build/link time.
- **Study notes**: Review neighboring ARM sysdeps `Implies` files to compare how FPU vs no-FPU variants alter dependency selection.

### `sources/base-system/glibc/sysdeps/arm/nofpu/math-tests-exceptions.h`
- **Purpose**: Configures libm/math test expectations for floating-point exception support on ARM no-FPU builds.
- **Important symbol/config**:
  - `EXCEPTION_TESTS_float 0`
  - `EXCEPTION_TESTS_double 0`
  - `EXCEPTION_TESTS_long_double 0`
  These explicitly disable exception-behavior tests for all FP precisions.
- **Dependencies**: Tied to the behavior of libgcc soft-float helper routines used by libc/libm; comments state they do not support exceptions in this build mode.
- **Integration role**: Prevents false test failures by aligning the test suite with known platform/toolchain limits in soft-float configurations.
- **Risks**: Can mask real regressions if exception support changes upstream (toolchain/libgcc/libm) but this header is not updated; test coverage for exception semantics is intentionally absent here.
- **Study notes**: Cross-check with non-`nofpu` ARM test config headers to see which exception tests are expected when hard-float/VFP paths are active.

### `sources/base-system/glibc/sysdeps/arm/nofpu/math-tests-rounding.h`
- **Purpose**: Configures math test expectations for rounding-mode support on ARM no-FPU builds.
- **Important symbol/config**:
  - `ROUNDING_TESTS_float(MODE) ((MODE) == FE_TONEAREST)`
  - `ROUNDING_TESTS_double(MODE) ((MODE) == FE_TONEAREST)`
  - `ROUNDING_TESTS_long_double(MODE) ((MODE) == FE_TONEAREST)`
  Only nearest rounding mode is considered test-valid.
- **Dependencies**: Uses `FE_TONEAREST` from fenv-related interfaces; comments indicate libgcc soft-float helpers ignore non-nearest modes even if `fesetround` reports success.
- **Integration role**: Narrows rounding-mode test matrix to match actual runtime behavior under soft-float, avoiding expected-failure noise across other modes.
- **Risks**: Semantic mismatch risk: API-level rounding control may appear functional while computations remain fixed to nearest; this can hide portability bugs in consumers expecting dynamic rounding.
- **Study notes**: Investigate where these macros are consumed in glibc math test harness to understand how mode-specific cases are filtered and reported.

