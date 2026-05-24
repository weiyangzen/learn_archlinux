# Research: sources/base-system/glibc/sysdeps/sparc/sparc32/fpu/fix-fp-int-convert-overflow.h

Source group: `group-003033-c386abc1ec9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/fpu/e_sqrtl.c`
- **Purpose**: SPARC32 `long double` square root backend for glibc/libm, implementing `__ieee754_sqrtl`.
- **Important symbols/config**:
  - `extern long double _Q_sqrt(const long double a);` (toolchain/ABI-provided quad-precision sqrt routine).
  - `__ieee754_sqrtl(long double x)` returns `_Q_sqrt(x)`.
  - `versioned_symbol(libm, __ieee754_sqrtl, __sqrtl_finite, GLIBC_2_23);` exports compatibility alias/version.
- **Dependencies**:
  - `<math.h>` for math interface typing.
  - `<shlib-compat.h>` for symbol versioning macros.
  - External `_Q_sqrt` implementation (not in this file).
- **Integration role**: Thin architecture-specific shim binding glibc’s IEEE sqrtl entrypoint and finite-symbol ABI to SPARC32 quad-precision runtime.
- **Risks**:
  - Correctness/exception behavior depends entirely on `_Q_sqrt`.
  - ABI/versioning mistakes would break symbol compatibility (`__sqrtl_finite` consumers).
- **Study notes**: This file intentionally avoids algorithmic code; behavior tracing must continue into `_Q_sqrt` provider and libm symbol maps.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/fpu/fix-fp-int-convert-overflow.h`
- **Purpose**: Per-target policy macros for whether glibc must apply software workarounds for FP→integer overflow/exception bugs.
- **Important symbols/config**:
  - Family of `FIX_*_CONVERT_OVERFLOW` macros.
  - Most are `0` on sparc32 here.
  - `FIX_FLT_LLONG_CONVERT_OVERFLOW` and `FIX_DBL_LLONG_CONVERT_OVERFLOW` are conditional:
    - `0` for `__sparcv9`
    - `1` otherwise.
- **Dependencies**:
  - Preprocessor architecture macro `__sparcv9`.
  - Consumed by generic conversion code paths that gate workaround logic.
- **Integration role**: Central switchboard for exception-correctness workarounds on this target/compiler codegen combination.
- **Risks**:
  - Wrong macro values can cause missing `invalid` exceptions or spurious `inexact`/other exceptions.
  - Behavior differs by compilation target (`__sparcv9`), so cross-build consistency must be verified.
- **Study notes**: Comment indicates sparcv9 uses `fdtox/fstox` generation; macro policy is tied to emitted instructions, not just ISA name.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/fpu/math-tests-snan-payload.h`
- **Purpose**: Configures expected signaling-NaN payload preservation behavior in math tests on SPARC variants.
- **Important symbols/config**:
  - `SNAN_TESTS_PRESERVE_PAYLOAD`:
    - `0` when `__leon__` is defined.
    - `1` otherwise.
- **Dependencies**:
  - Preprocessor macro `__leon__`.
  - Test framework logic that checks/relaxes sNaN payload expectations.
- **Integration role**: Prevents false test failures on LEON FPUs known not to preserve sNaN payloads.
- **Risks**:
  - Incorrect target detection can either mask real regressions or cause expected failures.
- **Study notes**: Test-only policy header; does not change runtime libm behavior directly.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/fpu/s_signbit.S`
- **Purpose**: Assembly implementation of `signbit` core for sparc32 (and alias for float variant).
- **Important symbols/config**:
  - `ENTRY (__signbit)` returns sign bit via `srl %o0, 31, %o0`.
  - `strong_alias(__signbit, __signbitf)` and `hidden_def(__signbitf)`.
- **Dependencies**:
  - `<sysdep.h>` for glibc asm/linkage macros.
  - SPARC calling convention assumption: relevant word is in `%o0`.
- **Integration role**: Fast low-level bit-test primitive used for sign classification without FP operations.
- **Risks**:
  - Relies on argument-passing layout assumptions (documented in comment for 32-bit single/double handling).
- **Study notes**: No branching or FP instructions; pure integer-bit extraction path.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/fpu/s_signbitf.S`
- **Purpose**: Stub marker indicating `signbitf` is implemented in `s_signbit.S`.
- **Important symbols/config**: No code; single comment only.
- **Dependencies**: Build system/source layout expecting this file for variant completeness.
- **Integration role**: Documentation/placeholder to avoid duplicate implementation.
- **Risks**: Low; risk is mainly maintenance confusion if aliasing in `s_signbit.S` changes.
- **Study notes**: Real symbol wiring for `__signbitf` is in `s_signbit.S` via `strong_alias`.

### `sources/base-system/glibc/sysdeps/sparc/sparc32/fpu/s_signbitl.S`
- **Purpose**: sparc32 `long double` signbit implementation.
- **Important symbols/config**:
  - `ENTRY (___signbitl)`: loads first word from pointer argument (`ld [%o0], %o1`) then extracts top bit (`srl %o1, 31, %o0`).
  - `long_double_symbol(...)` maps internal `___signbitl` to exported `__signbitl`, selecting `libm` or `libc` via `IS_IN(libm)`.
- **Dependencies**:
  - `<sysdep.h>` for asm glue.
  - `<math_ldbl_opt.h>` for long-double symbol selection macros.
  - Long-double memory layout assumption: sign bit in loaded word.
- **Integration role**: Architecture-specific long-double classification entrypoint with dual libc/libm export handling.
- **Risks**:
  - Sensitive to long-double representation/layout conventions.
  - Symbol-routing complexity (`libm` vs `libc`) can affect linkage/visibility if misconfigured.
- **Study notes**: Unlike `__signbit`, this takes a pointer (not raw register word), reflecting long-double ABI passing differences.

