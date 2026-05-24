# Research: sources/base-system/glibc/sysdeps/arc/nofpu/math-tests-exceptions.h

Source group: `group-002648-6e040d2944d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/arc/nofpu/Implies`

**Purpose**
- Declares sysdeps inheritance for ARC `nofpu` builds in glibc.
- The single line `ieee754/soft-fp` indicates this variant pulls in software floating-point support code instead of hardware-FPU paths.

**Important symbols / configuration**
- Not C code; this is a sysdeps metadata file.
- Key configuration value: `ieee754/soft-fp` (dependency edge in glibc’s sysdeps resolution graph).

**Dependencies**
- Depends on glibc’s `ieee754/soft-fp` subtree being available and selected during build for ARC no-FPU targets.

**Integration role**
- Controls which implementation directories are composed into the final libc for ARC no-FPU.
- Provides the basis for behavior reflected in related test config headers (no exception support, limited rounding support).

**Risks**
- If sysdeps ordering or `Implies` relationships are changed incorrectly, builds may silently pick incompatible math/FPU behavior.
- Potential mismatch risk if runtime expectations assume hardware FP features that this profile intentionally omits.

**Study notes**
- In glibc, `Implies` files are architecture-profile wiring, not feature logic themselves.
- This line explains why nearby test headers aggressively restrict FP test coverage.

---

### FILE: `sources/base-system/glibc/sysdeps/arc/nofpu/math-tests-exceptions.h`

**Purpose**
- Configures math test framework behavior for ARC soft-float (`nofpu`) by disabling FP exception tests.

**Important symbols / configuration**
- `EXCEPTION_TESTS_float 0`
- `EXCEPTION_TESTS_double 0`
- `EXCEPTION_TESTS_long_double 0`
- Include guard: `ARC_NOFPU_MATH_TESTS_EXCEPTIONS_H`.

**Dependencies**
- Consumed by glibc math test infrastructure (macro-driven test selection).
- Semantically tied to soft-fp capability limits from the ARC no-FPU profile.

**Integration role**
- Prevents running exception-related tests that soft-float ARC does not support, avoiding false failures.
- Keeps per-arch test expectations aligned with implementation capabilities.

**Risks**
- Capability drift risk: if soft-fp gains exception support later, these hardcoded `0` values could mask missing coverage.
- Broad disablement across all FP types may hide type-specific behavior regressions.

**Study notes**
- This file is policy for tests, not implementation of exceptions.
- Good place to audit when enabling new FP environment functionality on ARC no-FPU.

---

### FILE: `sources/base-system/glibc/sysdeps/arc/nofpu/math-tests-rounding.h`

**Purpose**
- Restricts rounding-mode test execution for ARC soft-float to only `FE_TONEAREST`.

**Important symbols / configuration**
- `ROUNDING_TESTS_float(MODE) ((MODE) == FE_TONEAREST)`
- `ROUNDING_TESTS_double(MODE) ((MODE) == FE_TONEAREST)`
- `ROUNDING_TESTS_long_double(MODE) ((MODE) == FE_TONEAREST)`
- Include guard: `ARC_NOFPU_MATH_TESTS_ROUNDING_H`.

**Dependencies**
- Requires `FE_TONEAREST` definition from floating-point environment headers used by test harness.
- Used by glibc math tests to gate per-rounding-mode cases.

**Integration role**
- Aligns tests with stated soft-float limitation: only round-to-nearest is supported.
- Avoids unsupported-mode failures while still validating supported rounding behavior.

**Risks**
- If implementation partially supports additional modes, tests won’t exercise them until macros are widened.
- Assumes uniform limitation across `float`, `double`, `long double`; any divergence would need per-type refinement.

**Study notes**
- Macro-as-predicate pattern is a lightweight per-arch test filter.
- This is complementary to exceptions header: together they define ARC no-FPU FP test envelope.

