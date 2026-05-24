# Research: sources/base-system/glibc/sysdeps/or1k/nofpu/math-tests-exceptions.h

Source group: `group-002845-5f017bf1d61b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/or1k/nofpu/Implies`

**Purpose**
- Declares an extra sysdeps dependency for OpenRISC no-FPU (`or1k/nofpu`) builds.

**Important symbols / configuration**
- Single entry: `ieee754/soft-fp`.

**Dependencies**
- Depends on glibc sysdeps resolution rules: `Implies` pulls in the `ieee754/soft-fp` subtree during configuration/build selection.

**Integration role**
- Ensures no-FPU OpenRISC uses software floating-point support paths instead of hardware-FPU implementations.

**Risks**
- If this implication is missing or overridden incorrectly, build/runtime may pick incompatible FP code paths.
- Any mismatch between soft-fp behavior and test expectations can surface as architecture-specific math divergences.

**Study notes**
- This file is purely declarative; behavior comes from sysdeps ordering and the referenced soft-fp implementation.

---

## FILE: `sources/base-system/glibc/sysdeps/or1k/nofpu/math-tests-exceptions.h`

**Purpose**
- Configures math test coverage for floating-point exception flags on OpenRISC soft-float targets.

**Important symbols / configuration**
- `EXCEPTION_TESTS_float 0`
- `EXCEPTION_TESTS_double 0`
- `EXCEPTION_TESTS_long_double 0`
- Include guard: `OR1K_NOFPU_MATH_TESTS_EXCEPTIONS_H`.

**Dependencies**
- Consumed by glibc math test framework macros that gate exception-related test cases by type.
- No direct function definitions; compile-time configuration only.

**Integration role**
- Explicitly disables exception-flag tests for all FP types on `or1k/nofpu`, aligning tests with soft-float capability limits.

**Risks**
- Prevents false failures on unsupported exception flag operations, but also reduces coverage for potential software-emulated exception semantics.
- If platform support changes and these remain `0`, tests may silently under-cover new functionality.

**Study notes**
- Comment states hard-float supports setting exception flags; soft-float here does not. This is a policy switch for test expectations, not math function behavior.

---

## FILE: `sources/base-system/glibc/sysdeps/or1k/nofpu/math-tests-rounding.h`

**Purpose**
- Configures rounding-mode test applicability for OpenRISC soft-float math tests.

**Important symbols / configuration**
- `ROUNDING_TESTS_float(MODE) ((MODE) == FE_TONEAREST)`
- `ROUNDING_TESTS_double(MODE) ((MODE) == FE_TONEAREST)`
- `ROUNDING_TESTS_long_double(MODE) ((MODE) == FE_TONEAREST)`
- Include guard: `OR1K_NOFPU_MATH_TESTS_ROUNDING_H`.

**Dependencies**
- Uses `FE_TONEAREST` (from floating-point environment definitions, typically via test framework includes such as `fenv.h`).
- Consumed by math test harness to filter rounding-mode variants.

**Integration role**
- Restricts test execution to nearest rounding mode on soft-float OpenRISC, skipping other IEEE rounding modes.

**Risks**
- Avoids unsupported-mode failures, but narrows behavioral validation across rounding modes.
- If soft-float runtime later gains broader rounding support, this gate could hide regressions until updated.

**Study notes**
- Like the exceptions header, this is test-policy metadata: it defines what is expected/testable on this target rather than implementing rounding logic itself.

