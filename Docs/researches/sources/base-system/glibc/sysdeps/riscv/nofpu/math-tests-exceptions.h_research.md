# Research: sources/base-system/glibc/sysdeps/riscv/nofpu/math-tests-exceptions.h

Source group: `group-002987-90c8f284bee4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/riscv/nofpu/Implies`

- **Purpose**: Declares an additional sysdeps dependency for the RISC-V no-FPU port.
- **Important symbols/configuration**: Single entry: `ieee754/soft-fp`.
- **Dependencies**: Pulls in glibc’s software floating-point support tree (`soft-fp`) instead of hardware-FPU-specific implementations.
- **Integration role**: In glibc sysdeps resolution, `Implies` augments the selected directory set; this ensures no-FPU RISC-V builds use shared soft-float IEEE754 machinery.
- **Risks**:  
  - If this implication is removed or mismatched, no-FPU builds may fail or incorrectly bind to hard-float paths.  
  - Behavior/performance differences vs hard-float are expected and must be accounted for in tests.
- **Study notes**: Review neighboring `sysdeps/riscv/*/Implies` variants to compare how hard-float vs soft-float dependency chains diverge.

---

### FILE: `sources/base-system/glibc/sysdeps/riscv/nofpu/math-tests-exceptions.h`

- **Purpose**: Configures math test exception support for RISC-V soft-float (`nofpu`) targets.
- **Important symbols/configuration**:  
  - `EXCEPTION_TESTS_float 0`  
  - `EXCEPTION_TESTS_double 0`  
  - `EXCEPTION_TESTS_long_double 0`  
  These explicitly disable exception-flag tests for all FP types.
- **Dependencies**: Consumed by glibc math test infrastructure; no direct function definitions here, only feature toggles.
- **Integration role**: Prevents test harnesses from expecting floating-point exception flag control on no-FPU targets.
- **Risks**:  
  - Incorrectly enabling these flags would create false test failures on soft-float systems.  
  - Could mask regressions only if software exception semantics are later introduced but macros remain `0`.
- **Study notes**: Compare with RISC-V hard-float equivalent header to see exactly which exception behaviors are test-gated by target ABI.

---

### FILE: `sources/base-system/glibc/sysdeps/riscv/nofpu/math-tests-rounding.h`

- **Purpose**: Defines which rounding modes are valid for math tests on RISC-V no-FPU targets.
- **Important symbols/configuration**:  
  - `ROUNDING_TESTS_float(MODE) ((MODE) == FE_TONEAREST)`  
  - `ROUNDING_TESTS_double(MODE) ((MODE) == FE_TONEAREST)`  
  - `ROUNDING_TESTS_long_double(MODE) ((MODE) == FE_TONEAREST)`  
  Only nearest rounding mode is accepted.
- **Dependencies**: Uses `FE_TONEAREST` (from floating-point environment definitions); consumed by test selection logic.
- **Integration role**: Restricts rounding-mode test matrix so soft-float runs only execute meaningful/implemented cases.
- **Risks**:  
  - If soft-float runtime later gains broader rounding support, these macros would under-test behavior until updated.  
  - Mismatch between toolchain/libm behavior and this gating can hide portability issues.
- **Study notes**: Check where these macros are evaluated in `math/` tests to understand skipped-case accounting and expected coverage on no-FPU platforms.

