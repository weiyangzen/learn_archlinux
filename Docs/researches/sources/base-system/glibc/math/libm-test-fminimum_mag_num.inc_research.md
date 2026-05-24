# Research: sources/base-system/glibc/math/libm-test-fminimum_mag_num.inc

Source group: `group-002458-69a8c4e0f25a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `libm-test-fmaximum_mag_num.inc`
- **Purpose:** Validates `fmaximum_mag_num` (max by magnitude, “number-preferred” NaN behavior).
- **Important symbols/config:** `fmaximum_mag_num_test_data`, `TEST_ff_f`, flags like `INVALID_EXCEPTION`, `ERRNO_UNCHANGED`; explicit cases for signed zero, subnormals, infinities, qNaN/sNaN.
- **Dependencies/integration role:** Uses `libm-test-driver.c`; executed via `ALL_RM_TEST(... RUN_TEST_LOOP_ff_f ...)` across rounding modes.
- **Risks/study notes:** Key semantic: qNaN is ignored if the other operand is numeric; sNaN raises invalid but still returns numeric in mixed cases. Good file for distinguishing IEEE-2019 “*_num” behavior from strict NaN-propagating variants.

### `libm-test-fmaximum_num.inc`
- **Purpose:** Tests `fmaximum_num` (value-based max, not magnitude-based) with number-preferred NaN handling.
- **Important symbols/config:** Dense matrix of sign/ordering/NaN combinations; notable cases: `fmaximum_num(-9, 0) -> 0`, `(-∞, 9) -> 9`.
- **Dependencies/integration role:** Same shared driver/macro path; `do_test` only dispatches this suite.
- **Risks/study notes:** Different from `fmax` and `fmaximum`; especially around NaN and sNaN result value vs exception signaling.

### `libm-test-fmaxmag.inc`
- **Purpose:** Verifies legacy `fmaxmag` semantics (choose operand with larger absolute value).
- **Important symbols/config:** Includes QoI note on signed-zero ordering; extensive NaN/sNaN expectations.
- **Dependencies/integration role:** Standard `test_ff_f_data` + `ALL_RM_TEST`.
- **Risks/study notes:** Critical difference vs `fmaximum_mag_num`: mixed numeric+sNaN returns `qnan_value` here (with invalid), not numeric. This is a frequent source of confusion.

### `libm-test-fmin.inc`
- **Purpose:** Tests C `fmin` behavior (minimum with “ignore qNaN if other arg numeric” style).
- **Important symbols/config:** Comment documents signed-zero ordering expectation (`0` with `-0` returns `-0`).
- **Dependencies/integration role:** Driver macros and rounding-mode loop.
- **Risks/study notes:** Mixed numeric+sNaN yields qNaN + invalid in this suite; contrasts with `fminimum_num` which keeps numeric result for mixed sNaN cases.

### `libm-test-fminimum.inc`
- **Purpose:** Validates IEEE-2019 `fminimum` (strict NaN-propagating minimum).
- **Important symbols/config:** Any NaN input (quiet or signaling) expects `qnan_value`; sNaN additionally expects invalid.
- **Dependencies/integration role:** Standard `libm-test-driver.c` harness path.
- **Risks/study notes:** Semantics intentionally differ from C99 `fmin`; this file encodes that distinction clearly.

### `libm-test-fminimum_mag.inc`
- **Purpose:** Tests `fminimum_mag` (minimum by absolute value, strict NaN-propagating flavor).
- **Important symbols/config:** Ties by magnitude preserve sign-specific expectations (`min_subnorm` +/- cases).
- **Dependencies/integration role:** Same table-driven macro test infrastructure.
- **Risks/study notes:** Mixed numeric+qNaN returns qNaN (unlike *_num versions). Useful for mapping IEEE minimumMagnitude semantics.

### `libm-test-fminimum_mag_num.inc`
- **Purpose:** Tests `fminimum_mag_num` (min-by-magnitude with number-preferred NaN behavior).
- **Important symbols/config:** Full Cartesian-like coverage of infinities and NaN sign variants.
- **Dependencies/integration role:** Integrated via `ALL_RM_TEST` and `RUN_TEST_LOOP_ff_f`.
- **Risks/study notes:** qNaN is ignored in mixed numeric cases; sNaN raises invalid but returns numeric in mixed cases.

### `libm-test-fminimum_num.inc`
- **Purpose:** Validates `fminimum_num` (value minimum, number-preferred NaN handling).
- **Important symbols/config:** Standard min ordering cases plus NaN/sNaN permutations.
- **Dependencies/integration role:** Shared libm test driver and loop macros.
- **Risks/study notes:** Differentiator from `fmin`: mixed sNaN+number returns number here (with invalid), not qNaN.

### `libm-test-fminmag.inc`
- **Purpose:** Tests legacy `fminmag` (minimum by absolute value).
- **Important symbols/config:** Includes signed-zero QoI note; broad edge coverage.
- **Dependencies/integration role:** Standard `test_ff_f_data` harnessed by `ALL_RM_TEST`.
- **Risks/study notes:** Mixed sNaN behavior is NaN-producing (legacy semantics), unlike `fminimum_mag_num`.

### `libm-test-fmod.inc`
- **Purpose:** Exhaustive conformance tests for remainder operation `fmod`.
- **Important symbols/config:** Domain-error checks (`ERRNO_EDOM`), invalid/div-by-zero behavior, signed-zero preservation, huge hex literals, conditional blocks (`TEST_COND_binary32`, `MIN_EXP`, `MANT_DIG`).
- **Dependencies/integration role:** Heavily table-driven through shared runner; one of the broader arithmetic edge-case suites.
- **Risks/study notes:** High portability sensitivity due to type-width/format conditionals and exact hex expectations; good stress source for backend/arch-specific bugs.

### `libm-test-fpclassify.inc`
- **Purpose:** Tests classification macro/function `fpclassify`.
- **Important symbols/config:** Expects `FP_NAN`, `FP_INFINITE`, `FP_ZERO`, `FP_NORMAL`, `FP_SUBNORMAL`; extra Intel80 pseudo-value block under `TEST_COND_intel96`.
- **Dependencies/integration role:** Uses both normal and `_u` test table variants (`RUN_TEST_LOOP_f_i_tg` / `RUN_TEST_LOOP_j_i_tg_u`).
- **Risks/study notes:** Extended-format pseudo encodings are architecture-specific and easy to regress when soft-fp/classification code changes.

### `libm-test-frexp.inc`
- **Purpose:** Verifies `frexp` mantissa/exponent decomposition and exception behavior.
- **Important symbols/config:** `test_f_f1_data`, `TEST_fI_f1`; exponent output includes `IGNORE` for NaN/Inf cases; conditional coverage for binary32/binary64/extended.
- **Dependencies/integration role:** `ALL_RM_TEST(..., x)` passes an integer exponent out-parameter through runner.
- **Risks/study notes:** Boundary exponents/subnormals are key; precision-conditional tests guard against silent normalization bugs.

### `libm-test-getpayload.inc`
- **Purpose:** Tests NaN payload extraction API `getpayload`.
- **Important symbols/config:** Payload constructors `qnan_value_pl(...)`, `snan_value_pl(...)`; guards `PAYLOAD_DIG`, `HIGH_ORDER_BIT_IS_SET_FOR_SNAN`; expected-failure marker `XFAIL_FLOAT128_PAYLOAD`.
- **Dependencies/integration role:** Uses `TEST_fp_f` path in the shared driver.
- **Risks/study notes:** Payload layout is ABI/format-specific; this file documents expected portability pain points explicitly via XFAIL and compile-time feature gates.

### `libm-test-hypot.inc`
- **Purpose:** Tests `hypot` with special-value precedence, NaN rules, and broad numeric auto-vectors.
- **Important symbols/config:** Many infinity/NaN precedence cases; `AUTO_TESTS_ff_f(hypot)` expands generated numeric checks; `XFAIL_ROUNDING_IBM128_LIBGCC` marks known platform rounding issues.
- **Dependencies/integration role:** Round-mode aware run with tolerance-driven auto-tests through shared infrastructure.
- **Risks/study notes:** Correct precedence of infinity vs qNaN/sNaN and overflow-safe implementation are primary regression hotspots.

### `libm-test-ilogb.inc`
- **Purpose:** Validates integer exponent extraction `ilogb`.
- **Important symbols/config:** Constants `FP_ILOGB0`, `FP_ILOGBNAN`, `INT_MAX`; domain-error expectations for zero/NaN/Inf.
- **Dependencies/integration role:** Standard scalar-to-int test path `RUN_TEST_LOOP_f_i`.
- **Risks/study notes:** Exception/errno semantics are as important as returned exponent; min-subnormal exponent formula (`MIN_EXP-MANT_DIG`) is a key invariant.

### `libm-test-iscanonical.inc`
- **Purpose:** Tests `iscanonical` predicate.
- **Important symbols/config:** Every tested standard value returns true (`1`), including NaNs/infinities.
- **Dependencies/integration role:** Boolean test loop `RUN_TEST_LOOP_f_b_tg`.
- **Risks/study notes:** Minimal suite; mostly a sanity check for platforms without non-canonical encodings in normal paths.

### `libm-test-iseqsig.inc`
- **Purpose:** Tests signaling equality predicate `iseqsig`.
- **Important symbols/config:** NaN involvement always returns false and raises invalid/`ERRNO_EDOM`; signed zeros compare equal.
- **Dependencies/integration role:** Pairwise boolean loop `RUN_TEST_LOOP_ff_i_tg`.
- **Risks/study notes:** Differs from quiet comparisons (`isgreater` family) because qNaN also signals invalid here; easy to mis-implement with reused comparison helpers.

### `libm-test-isfinite.inc`
- **Purpose:** Verifies `isfinite` (and legacy `finite`) classification.
- **Important symbols/config:** `finite_test` reuses same data; guarded by `!TEST_FLOATN`.
- **Dependencies/integration role:** Both tgeneric and direct loop variants are exercised.
- **Risks/study notes:** Dual-API coverage helps catch symbol/macro drift between old and new interfaces.

### `libm-test-isgreater.inc`
- **Purpose:** Tests ordered comparison `isgreater`.
- **Important symbols/config:** qNaN gives false without invalid; sNaN gives false with invalid; standard ordered comparisons for zeros/ones.
- **Dependencies/integration role:** Uses `RUN_TEST_LOOP_ff_i_tg`.
- **Risks/study notes:** Distinguishing qNaN vs sNaN exception behavior is the main semantic checkpoint.

### `libm-test-isgreaterequal.inc`
- **Purpose:** Tests `isgreaterequal`.
- **Important symbols/config:** Same NaN signaling pattern as `isgreater`, equality-including ordered relation.
- **Dependencies/integration role:** Pairwise predicate in shared harness.
- **Risks/study notes:** Mostly matrix completeness; regressions typically come from macro lowering differences across compilers.

### `libm-test-isinf.inc`
- **Purpose:** Validates `isinf` predicate.
- **Important symbols/config:** Standard values/infinities plus Intel96 pseudo-encodings under `TEST_COND_intel96`.
- **Dependencies/integration role:** Uses both normal and `_u` pseudo-format loop runners.
- **Risks/study notes:** Pseudo encodings expected false here; useful contrast with `isnan`/`issignaling` pseudo tests.

### `libm-test-isless.inc`
- **Purpose:** Tests ordered less-than predicate `isless`.
- **Important symbols/config:** qNaN false/no-invalid; sNaN false/invalid; zero vs one ordering.
- **Dependencies/integration role:** Shared pairwise boolean loop.
- **Risks/study notes:** Same signaling subtleties as other ordered predicates; matrix symmetry with `isgreater` is useful for review.

### `libm-test-islessequal.inc`
- **Purpose:** Tests `islessequal`.
- **Important symbols/config:** Equality-inclusive relation plus NaN signaling split.
- **Dependencies/integration role:** Standard `RUN_TEST_LOOP_ff_i_tg`.
- **Risks/study notes:** Redundant-by-design with other comparators; protects macro rewrites and builtin substitutions.

### `libm-test-islessgreater.inc`
- **Purpose:** Tests `islessgreater` (ordered and not equal).
- **Important symbols/config:** Equal operands -> false; NaN unordered cases -> false (invalid only for sNaN).
- **Dependencies/integration role:** Pairwise comparator loop through driver.
- **Risks/study notes:** Semantics can be mistaken for logical `!=`; this file enforces ordered-only behavior.

### `libm-test-isnan.inc`
- **Purpose:** Validates `isnan` detection.
- **Important symbols/config:** qNaN true; optional sNaN true under `__SUPPORT_SNAN__`; Intel96 pseudo values treated as NaN via `_u` table.
- **Dependencies/integration role:** Standard + extended-format loops.
- **Risks/study notes:** Pseudo-value handling is nontrivial and architecture-specific.

### `libm-test-isnormal.inc`
- **Purpose:** Tests `isnormal` classification.
- **Important symbols/config:** normals true; zeros/subnormals/infinities/NaNs false.
- **Dependencies/integration role:** Boolean tgeneric loop.
- **Risks/study notes:** Straightforward but valuable for subnormal boundary coverage.

### `libm-test-issignaling.inc`
- **Purpose:** Verifies `issignaling` predicate.
- **Important symbols/config:** only sNaN paths true; includes `snan_value_MACRO`; Intel96 pseudo encodings expected signaling (`1`) under `_u`.
- **Dependencies/integration role:** dual loop paths (normal + pseudo).
- **Risks/study notes:** Strong architecture dependence; particularly useful when NaN-bit conventions change.

### `libm-test-issubnormal.inc`
- **Purpose:** Tests `issubnormal`.
- **Important symbols/config:** only ±`min_subnorm_value` expected true.
- **Dependencies/integration role:** standard boolean test loop.
- **Risks/study notes:** Minimal but critical for denormal handling correctness.

### `libm-test-isunordered.inc`
- **Purpose:** Tests `isunordered` predicate.
- **Important symbols/config:** any NaN input -> true; sNaN also invalid; ordered numeric comparisons -> false.
- **Dependencies/integration role:** pairwise boolean loop via shared runner.
- **Risks/study notes:** Complements ordered predicate suites; useful for verifying compiler builtin lowering.

### `libm-test-iszero.inc`
- **Purpose:** Verifies `iszero` predicate.
- **Important symbols/config:** only ±0 return true.
- **Dependencies/integration role:** boolean tgeneric runner.
- **Risks/study notes:** Basic guard against sign/zero classification regressions.

### `libm-test-j0.inc`
- **Purpose:** Tests Bessel `j0` special-value handling.
- **Important symbols/config:** NaN propagation, sNaN invalid, ±∞ -> zero (sign ignored via `IGNORE_ZERO_INF_SIGN`), plus `AUTO_TESTS_f_f(j0)`.
- **Dependencies/integration role:** hybrid of explicit specials and autogenerated numeric vectors.
- **Risks/study notes:** Infinite-input sign treatment is intentionally relaxed in assertions.

### `libm-test-j1.inc`
- **Purpose:** Tests Bessel `j1` special-value handling.
- **Important symbols/config:** Similar to `j0`, but `j1(-∞)` expects `-0`.
- **Dependencies/integration role:** explicit specials + `AUTO_TESTS_f_f(j1)`.
- **Risks/study notes:** Odd-function sign behavior at infinity is a key check.

### `libm-test-jn.inc`
- **Purpose:** Tests order-`n` Bessel `jn` with representative orders (0,1,3,10) and specials.
- **Important symbols/config:** `test_if_f_data` (`int` + float arg); explicit equivalence intent (`jn(0,x)=j0(x)`, `jn(1,x)=j1(x)`).
- **Dependencies/integration role:** uses integer+float loop and auto-generated vectors (`AUTO_TESTS_if_f`).
- **Risks/study notes:** Combines order-dispatch correctness with special-value semantics.

### `libm-test-lgamma.inc`
- **Purpose:** Validates `lgamma` (and `gamma` alias where enabled), including `signgam` side output.
- **Important symbols/config:** `test_f_f1_data`; poles at nonpositive integers expect `+∞` + divide-by-zero + `ERANGE`; NaN/sNaN handling covered.
- **Dependencies/integration role:** runner passes `signgam` out param; `gamma_test` reused under `!TEST_FLOATN`.
- **Risks/study notes:** Pole behavior and `signgam` correctness are typical failure points; reuse across two APIs increases coverage value.

### `libm-test-llogb.inc`
- **Purpose:** Tests `llogb` long-integer exponent extraction.
- **Important symbols/config:** constants `FP_LLOGB0`, `FP_LLOGBNAN`, `LONG_MAX`; domain/invalid expectations for zero/NaN/Inf.
- **Dependencies/integration role:** `RUN_TEST_LOOP_f_l` in shared driver.
- **Risks/study notes:** Mirrors `ilogb` semantics but with long range; watch exception+errno alignment.

### `libm-test-llrint.inc`
- **Purpose:** Very extensive conformance and boundary suite for `llrint` (round-to-integer in current rounding mode to `long long`).
- **Important symbols/config:** `test_f_L_data`; multi-outcome entries encode per-rounding-mode expected results/exceptions; heavy use of `MANT_DIG`, `TEST_COND_binary32`; overflow paths expect invalid.
- **Dependencies/integration role:** round-mode-aware runner `RUN_TEST_LOOP_f_L`; central for verifying FENV-sensitive conversion behavior.
- **Risks/study notes:** Highest regression risk in this group: ties, huge boundaries near `LLONG_{MIN,MAX}`, precision-dependent literals, and mode-specific exact/inexact signaling.

