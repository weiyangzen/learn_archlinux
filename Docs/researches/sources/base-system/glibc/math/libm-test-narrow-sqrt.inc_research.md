# Research: sources/base-system/glibc/math/libm-test-narrow-sqrt.inc

Source group: `group-002459-62cd49893ede`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/math/libm-test-llround.inc`
- **Purpose:** Validates `llround` conversion to `long long` with ties-away-from-zero semantics, including overflow/NaN/infinity behavior.
- **Key symbols/config:** `llround_test_data` (`test_f_L_data`), `TEST_f_L`, `ALL_RM_TEST(llround, 1, ...)`, heavy use of `MANT_DIG`, `TEST_COND_binary32`.
- **Dependencies:** `libm-test-driver.c` macros, constants (`plus_infty`, `qnan_value`, `LLONG_MIN`, flags like `INVALID_EXCEPTION`).
- **Integration role:** Canonical boundary/exception regression suite for integer rounding in libm.
- **Risks/study notes:** Dense architecture/format conditionals can hide gaps; many cases depend on long-double precision variants and exact overflow signaling (`Bug 6797` comment).

### `sources/base-system/glibc/math/libm-test-log.inc`
- **Purpose:** Checks domain/range/NaN semantics for `log`.
- **Key symbols/config:** `log_test_data` (`test_f_f_data`), `AUTO_TESTS_f_f(log)`, `ALL_RM_TEST(log, 0, ...)`.
- **Dependencies:** Driver macros and IEEE exception/errno flags (`DIVIDE_BY_ZERO_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_ERANGE`).
- **Integration role:** Base correctness gate for natural log edge handling.
- **Risks/study notes:** Manual vectors are mostly special cases; typical numeric accuracy coverage is delegated to `AUTO_TESTS_f_f`.

### `sources/base-system/glibc/math/libm-test-log10.inc`
- **Purpose:** Same pattern as `log`, specialized for `log10`.
- **Key symbols/config:** `log10_test_data`, `AUTO_TESTS_f_f(log10)`, explicit negative-input invalid-domain checks.
- **Dependencies:** `libm-test-driver.c`, shared special-value constants/flags.
- **Integration role:** Ensures decimal-log API follows libm exception/errno contract.
- **Risks/study notes:** Very similar to `log`; risk is divergence if one file is updated without the other.

### `sources/base-system/glibc/math/libm-test-log10p1.inc`
- **Purpose:** Tests `log10p1` edge semantics near `x = -1` and below-domain inputs.
- **Key symbols/config:** `log10p1_test_data`, `AUTO_TESTS_f_f(log10p1)`, `XFAIL_ROUNDING_IBM128_LIBGCC` on one domain case.
- **Dependencies:** Driver macros and platform xfail tagging.
- **Integration role:** Newer-function coverage (`Copyright 2024+`) for base-10 log(1+x).
- **Risks/study notes:** IBM128 xfail indicates known platform/toolchain mismatch; monitor when toolchain changes.

### `sources/base-system/glibc/math/libm-test-log1p.inc`
- **Purpose:** Tests `log1p` (and alias `logp1`) for domain/infinity/NaN handling.
- **Key symbols/config:** Shared `log1p_test_data`; `logp1_test` compiled when `!TEST_MATHVEC`.
- **Dependencies:** `libm-test-driver.c`, `TEST_MATHVEC` conditional path.
- **Integration role:** Verifies both canonical and alternate symbol behavior with identical vectors.
- **Risks/study notes:** Dual-entry testing can drift if one symbol gets implementation-specific behavior.

### `sources/base-system/glibc/math/libm-test-log2.inc`
- **Purpose:** Domain/range/NaN tests for `log2`.
- **Key symbols/config:** `log2_test_data`, `AUTO_TESTS_f_f(log2)`.
- **Dependencies:** Common driver macros and exception flags.
- **Integration role:** Base-2 logarithm contract compliance.
- **Risks/study notes:** Same maintenance pattern as `log`/`log10`; consistency across the trio is important.

### `sources/base-system/glibc/math/libm-test-log2p1.inc`
- **Purpose:** Edge-case tests for `log2p1`.
- **Key symbols/config:** `log2p1_test_data`, `AUTO_TESTS_f_f(log2p1)`, IBM128 xfail marker.
- **Dependencies:** Shared driver and architecture condition flags.
- **Integration role:** Completes +1-log family coverage (`log1p`, `log10p1`, `log2p1`).
- **Risks/study notes:** Same known rounding/platform caveat as `log10p1`.

### `sources/base-system/glibc/math/libm-test-logb.inc`
- **Purpose:** Verifies exponent extraction behavior of `logb`, including subnormal handling.
- **Key symbols/config:** `logb_test_data`, checks against `MIN_EXP`, `MAX_EXP`, `MANT_DIG`; `ALL_RM_TEST(logb, 1, ...)`.
- **Dependencies:** Driver constants and compile-time FP format macros.
- **Integration role:** Guards low-level exponent semantics used by numeric algorithms.
- **Risks/study notes:** Format-dependent expected exponents are easy to regress when porting to new long-double formats.

### `sources/base-system/glibc/math/libm-test-lrint.inc`
- **Purpose:** Validates `lrint` conversion to `long`, including rounding-mode-dependent results and overflow invalid exceptions.
- **Key symbols/config:** `lrint_test_data` (`test_f_l_data`) with many entries containing 4 expected outputs (per rounding mode), `LONG_MAX` and `MANT_DIG` gates.
- **Dependencies:** Driver’s multi-rounding test support and errno/exception flags.
- **Integration role:** Critical conformance test for mode-sensitive integer conversion.
- **Risks/study notes:** Very high conditional complexity; 32-bit vs 64-bit `long` paths must be kept coherent.

### `sources/base-system/glibc/math/libm-test-lround.inc`
- **Purpose:** Tests `lround` (ties-away-from-zero, rounding-mode independent) with `long` range constraints.
- **Key symbols/config:** `lround_test_data`, extensive `LONG_MAX` guards for 32-bit vs 64-bit `long`.
- **Dependencies:** Shared driver macros and architecture conditionals.
- **Integration role:** Companion to `llround` and `lrint`, covering distinct API semantics.
- **Risks/study notes:** Large overlap with `llround`; synchronization errors between files are likely maintenance risk.

### `sources/base-system/glibc/math/libm-test-modf.inc`
- **Purpose:** Validates `modf` split into fractional return + integral output parameter, with sign-of-zero behavior.
- **Key symbols/config:** `test_fF_f1_data`, `TEST_fF_f1`, local `FLOAT x` output storage, `XFAIL_ROUNDING_IBM128_LIBGCC` on max-value cases.
- **Dependencies:** Driver support for functions with out-parameter results.
- **Integration role:** Ensures decomposition semantics and signed-zero preservation.
- **Risks/study notes:** Out-parameter verification is structurally different from unary/binary tests and can fail silently if harness contracts change.

### `sources/base-system/glibc/math/libm-test-narrow-add.inc`
- **Purpose:** Tests narrowing `add` behavior across NaN/sNaN/infinities/zeros and special errno/exception contracts.
- **Key symbols/config:** `test_aa_f_data`, `TEST_aa_f`, huge explicit matrix plus `AUTO_TESTS_aa_f(add)`.
- **Dependencies:** Driver narrow-operation infrastructure and `arg_*` typed operands.
- **Integration role:** Stress-tests float narrowing semantics and special-case propagation.
- **Risks/study notes:** Matrix is exhaustive but verbose; high chance of accidental inconsistency when editing.

### `sources/base-system/glibc/math/libm-test-narrow-div.inc`
- **Purpose:** Narrowing `div` test matrix, especially invalid operations (`0/0`, `inf/inf`) and divide-by-zero signaling.
- **Key symbols/config:** `div_test_data`, explicit checks for `ERRNO_EDOM`, `ERRNO_ERANGE`, `DIVIDE_BY_ZERO_EXCEPTION`.
- **Dependencies:** Same narrow test harness and constants.
- **Integration role:** Covers hardest exception/errno combinations among narrowing binary ops.
- **Risks/study notes:** Domain/range expectations are subtle and platform-sensitive; regression triage can be noisy.

### `sources/base-system/glibc/math/libm-test-narrow-fma.inc`
- **Purpose:** Exhaustive narrowing tests for `fma` special values and invalid combinations (`inf*0 + ...`, conflicting infinities).
- **Key symbols/config:** `test_aaa_f_data`, `TEST_aaa_f`, `INVALID_EXCEPTION_OK`, bug note (`Bug 6801`), many IBM128 xfails.
- **Dependencies:** Triple-argument narrow harness and special-value constants.
- **Integration role:** High-coverage safety net for one of the most complex libm operations.
- **Risks/study notes:** Extremely large table is hard to maintain/review; xfail usage should be periodically reevaluated.

### `sources/base-system/glibc/math/libm-test-narrow-mul.inc`
- **Purpose:** Narrowing `mul` behavior over NaN/inf/zero/domain-invalid combinations.
- **Key symbols/config:** `mul_test_data`, invalid checks for `inf * 0` with `ERRNO_EDOM`.
- **Dependencies:** Common narrow binary test framework.
- **Integration role:** Complements add/sub/div narrow suites to enforce uniform IEEE handling.
- **Risks/study notes:** Duplication with add/sub pattern invites copy-paste mistakes in flags/expected signs.

### `sources/base-system/glibc/math/libm-test-narrow-sqrt.inc`
- **Purpose:** Narrowing `sqrt` special/domain behavior (`x < 0` invalid).
- **Key symbols/config:** `test_a_f_data`, `AUTO_TESTS_a_f(sqrt)`, explicit negative finite/infinite checks.
- **Dependencies:** Unary narrow harness.
- **Integration role:** Basic correctness gate for narrowed square root semantics.
- **Risks/study notes:** Manual vectors emphasize domain handling; relies on auto-generated vectors for broader numeric coverage.

### `sources/base-system/glibc/math/libm-test-narrow-sub.inc`
- **Purpose:** Narrowing `sub` test matrix across exceptional operands/sign combinations.
- **Key symbols/config:** `sub_test_data`, explicit `inf - inf` invalid/`EDOM` behavior.
- **Dependencies:** Standard narrow binary driver macros.
- **Integration role:** Completes arithmetic narrow-operation quartet with add/mul/div.
- **Risks/study notes:** Same maintainability pressure as other matrix-heavy narrow files.

### `sources/base-system/glibc/math/libm-test-nearbyint.inc`
- **Purpose:** Tests `nearbyint` across all rounding modes, with required **no inexact exception** behavior.
- **Key symbols/config:** `nearbyint_test_data`, many 4-result entries (per mode), extensive precision-boundary long-double cases under `MANT_DIG`.
- **Dependencies:** Multi-rounding harness in `libm-test-driver.c`.
- **Integration role:** Verifies rounding-mode semantics distinct from `rint`-style exception behavior.
- **Risks/study notes:** Large mode-dependent numeric table is sensitive to format-specific ULP boundaries.

### `sources/base-system/glibc/math/libm-test-nextafter.inc`
- **Purpose:** Validates next-representable stepping toward target (`nextafter`) including NaN rules, overflow/underflow signaling, and format-specific increments.
- **Key symbols/config:** `test_ff_f_data`, many `TEST_COND_*` blocks (`binary32`, `binary64`, `intel96`, `ibm128`, `binary128`).
- **Dependencies:** Driver macros plus format-detection conditionals.
- **Integration role:** Core IEEE-754 adjacency behavior coverage across all supported FP formats.
- **Risks/study notes:** Architecture-specific literals are correctness-critical; easy to break during format refactors.

### `sources/base-system/glibc/math/libm-test-nextdown.inc`
- **Purpose:** Tests `nextdown` one-step decrement API semantics.
- **Key symbols/config:** `nextdown_test_data`, explicit signed-zero/subnormal transitions, `TEST_COND_*` format literals.
- **Dependencies:** Shared test driver and format conditionals.
- **Integration role:** Convenience wrapper verification aligned with `nextafter`.
- **Risks/study notes:** Must stay consistent with equivalent `nextafter(x, -inf)` behavior expectations.

### `sources/base-system/glibc/math/libm-test-nexttoward.inc`
- **Purpose:** Tests `nexttoward` (second arg always `long double`) for cross-precision stepping behavior.
- **Key symbols/config:** `test_fj_f_data`, `TEST_fj_f`, guarded by `!TEST_FLOATN` and `!TEST_FLOATN` runtime entry, extensive `LDBL_MANT_DIG` branches.
- **Dependencies:** Driver handling for `j`-typed literal argument and long-double constants.
- **Integration role:** Ensures mixed-precision neighbor stepping correctness where target precision exceeds source.
- **Risks/study notes:** Subtle differences vs `nextafter` when `long double` has extra precision; easy source of latent bugs.

### `sources/base-system/glibc/math/libm-test-nextup.inc`
- **Purpose:** Tests `nextup` one-step increment API semantics.
- **Key symbols/config:** `nextup_test_data`, signed-zero/subnormal edge checks, per-format literal expectations.
- **Dependencies:** Common driver + `TEST_COND_*` formatting branches.
- **Integration role:** Companion to `nextdown`, validating monotonic step-up behavior and NaN propagation.
- **Risks/study notes:** Consistency with `nextafter(x, +inf)` should be periodically cross-checked.

