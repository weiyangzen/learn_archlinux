# Research: sources/base-system/glibc/math/libm-test-setpayloadsig.inc

Source group: `group-002460-a88288610a0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/math/libm-test-pow.inc`
- **Purpose:** Exhaustive conformance tests for `pow(x, y)` across NaN/sNaN, signed zero, infinities, odd/even-integer exponent logic, domain/range errors, and exception/`errno` behavior.
- **Important symbols/config:** `TEST_ff_f`, `AUTO_TESTS_ff_f(pow)`, `ALL_RM_TEST`; heavy gating via `MANT_DIG` and `TEST_COND_binary32`; expected flags like `INVALID_EXCEPTION`, `DIVIDE_BY_ZERO_EXCEPTION`, `ERRNO_EDOM/ERANGE`, `XFAIL_ROUNDING_IBM128_LIBGCC`.
- **Dependencies/integration:** Uses `libm-test-driver.c` harness constants (`qnan_value`, `minus_zero`, `min_subnorm_value`, etc.) and rounding-mode sweep runner.
- **Risks:** Very architecture-sensitive around huge integer-like exponents and sign of zero; special-case standard changes (comment on C99/C11/C23 behavior for `pow(0, -inf)`).
- **Study notes:** Good reference for exact `pow` edge semantics, especially negative base with non-integer exponent and odd/even detection at precision limits.

### `sources/base-system/glibc/math/libm-test-pown.inc`
- **Purpose:** Tests `pown(x, n)` where exponent is integer (`long long` path in test type), focusing on parity/sign behavior and overflow/underflow/domain edges.
- **Important symbols/config:** `struct test_fL_f_data`, `TEST_fL_f`, `AUTO_TESTS_fL_f(pown)`; many large literal integer exponents to validate odd/even handling.
- **Dependencies/integration:** Same harness/runner pattern as `pow`, but integer-exponent API path (`RUN_TEST_LOOP_fL_f`).
- **Risks:** Correct odd/even classification for very large signed integers; platform quirks marked with `XFAIL_ROUNDING_IBM128_LIBGCC`.
- **Study notes:** Contrast with `pow`: `pown` keeps integer semantics, so many negative-base cases are valid where `pow` would be domain-invalid.

### `sources/base-system/glibc/math/libm-test-powr.inc`
- **Purpose:** Validates `powr(x, y)` semantics (stricter real-domain power), especially that negative bases generally produce NaN+`EDOM`.
- **Important symbols/config:** `TEST_ff_f`, `AUTO_TESTS_ff_f(powr)`, many explicit “unlike pow” comments documenting intentional divergence.
- **Dependencies/integration:** Same harness as `pow`, same precision/architecture gating via `MANT_DIG` and `TEST_COND_binary32`.
- **Risks:** Easy to regress by reusing `pow` logic; `powr` expects NaN in many `pow`-finite-result cases (notably `-inf` inputs).
- **Study notes:** Use this file as the clearest behavior spec for `powr` vs `pow`.

### `sources/base-system/glibc/math/libm-test-remainder.inc`
- **Purpose:** Tests IEEE remainder semantics (`remainder`) including invalid denominator/inf cases, NaN propagation, tie behavior, signed zero results, and extreme magnitudes.
- **Important symbols/config:** `TEST_ff_f`, `ALL_RM_TEST(remainder, 1, ...)`; `drem` reuses same vectors when `!TEST_FLOATN`.
- **Dependencies/integration:** Shared harness constants; cross-checks both `remainder` and legacy alias/function `drem`.
- **Risks:** Signed-zero correctness and tie-to-even quotient rule are subtle; several `XFAIL_ROUNDING_IBM128_LIBGCC` markers show fragile platform corners.
- **Study notes:** Contains many high-value regression vectors for exact cancellation and huge/small operand combinations.

### `sources/base-system/glibc/math/libm-test-remquo.inc`
- **Purpose:** Tests `remquo`, validating both remainder value and low bits/sign of quotient output.
- **Important symbols/config:** `struct test_ffI_f1_data`, `TEST_ffI_f1`, `RUN_TEST_LOOP_ffI_f1_mod8`; uses `IGNORE` for quotient in NaN/invalid cases.
- **Dependencies/integration:** Same domain as `remainder`, but with extra integer out-parameter path.
- **Risks:** Quotient-bit conventions differ by implementation width; harness normalizes via `mod8` checking to avoid over-constraining.
- **Study notes:** Includes historical bug note (Bug 6802) around missing `errno` behavior in invalid cases.

### `sources/base-system/glibc/math/libm-test-rint.inc`
- **Purpose:** Verifies `rint` under all rounding modes, including exact/inexact flag behavior and huge-magnitude tie cases.
- **Important symbols/config:** `TEST_f_f` entries often supply 4 expected results (per rounding mode); `ALL_RM_TEST(..., 1, ...)` enables mode sweep.
- **Dependencies/integration:** Strongly tied to FP environment rounding mode and exception flags.
- **Risks:** High for precision-specific failures (`MANT_DIG` branches, IBM long-double quirks), especially near representability boundaries.
- **Study notes:** Best file for understanding rounding-mode-dependent integer rounding behavior and inexact signaling.

### `sources/base-system/glibc/math/libm-test-rootn.inc`
- **Purpose:** Tests new `rootn(x, n)` function semantics, especially `n==0` invalid domain, sign rules for odd/even roots, and reciprocal behavior for negative `n`.
- **Important symbols/config:** `TEST_fL_f`, `AUTO_TESTS_fL_f(rootn)`, explicit `LLONG_MIN/MAX` stress cases.
- **Dependencies/integration:** Uses integer-exponent test harness path; added recently (copyright starts 2025).
- **Risks:** Edge handling for `LLONG_MIN` and zero/infinity sign outcomes can break if implemented via naïve exponent transforms.
- **Study notes:** Good map of standards-level corner rules for integer roots, including domain rejection for negative radicand with even `n`.

### `sources/base-system/glibc/math/libm-test-round.inc`
- **Purpose:** Tests `round` (ties away from zero, independent of current rounding mode in result selection).
- **Important symbols/config:** `TEST_f_f`, no per-rounding-mode expected variants for most entries; extensive large-precision vectors under `MANT_DIG` gates.
- **Dependencies/integration:** Still run through `ALL_RM_TEST`, but expected outputs are mode-invariant.
- **Risks:** Distinguishing from `rint`/`nearbyint`: here tests generally expect no inexact exception signaling.
- **Study notes:** Useful to compare directly with `rint` and `roundeven` semantics.

### `sources/base-system/glibc/math/libm-test-roundeven.inc`
- **Purpose:** Verifies `roundeven` (ties-to-even) across dense boundary vectors and many mantissa widths.
- **Important symbols/config:** Massive hex-float “±1 ulp around tie” datasets; gated by `MANT_DIG` (53/64/106/113) to target each format.
- **Dependencies/integration:** Same harness; mode-invariant function behavior validated under all RM anyway.
- **Risks:** Extremely sensitive to exact bit-level rounding implementation and payload of long-double formats.
- **Study notes:** This is the deepest tie-break corpus in this group; ideal for auditing final-bit correctness.

### `sources/base-system/glibc/math/libm-test-rsqrt.inc`
- **Purpose:** Basic semantic tests for `rsqrt(x)` including NaN handling, zero/infinity reciprocal behavior, and domain errors for negatives.
- **Important symbols/config:** `TEST_f_f`, `AUTO_TESTS_f_f(rsqrt)`; explicit divide-by-zero expectations for `±0`.
- **Dependencies/integration:** Newer function coverage (2025+), integrated with standard harness.
- **Risks:** Sign of infinity for `-0` and invalid handling for negative finite inputs are common pitfalls.
- **Study notes:** Short but high-signal edge-case contract for reciprocal square root.

### `sources/base-system/glibc/math/libm-test-scalb.inc`
- **Purpose:** Legacy `scalb(x, y)` testing (floating exponent argument), including unspecified POSIX corners and broad NaN/inf/error behavior.
- **Important symbols/config:** Wrapped in `#if !TEST_FLOATN`; notes unspecified results for non-integer exponent inputs; uses many exception/errno expectations.
- **Dependencies/integration:** Harness-driven; disabled for floatN paths, reflecting API obsolescence/portability issues.
- **Risks:** Semantics are less stable/standardized than `scalbn/scalbln`; platform divergence likely.
- **Study notes:** Treat as compatibility coverage, not a modern primary scaling API spec.

### `sources/base-system/glibc/math/libm-test-scalbln.inc`
- **Purpose:** Tests `scalbln(x, long n)` scaling by powers of two with comprehensive overflow/underflow and subnormal transitions.
- **Important symbols/config:** `TEST_fl_f`, heavy use of `MANT_DIG`, `INT_MAX/MIN`, `LONG_MAX/MIN`, and rounding-mode-dependent underflow expectations.
- **Dependencies/integration:** Shared harness constants for canonical overflow/underflow sentinels (`plus_oflow`, `plus_uflow`, etc.).
- **Risks:** Underflow rounding-mode differences and extreme exponent handling are fragile; several `XFAIL_ROUNDING_IBM128_LIBGCC`.
- **Study notes:** Core reference for gradual underflow expectations when scaling exactly by powers of two.

### `sources/base-system/glibc/math/libm-test-scalbn.inc`
- **Purpose:** Tests `scalbn(x, int n)` with same semantic space as `scalbln`, plus `ldexp` alias behavior.
- **Important symbols/config:** `TEST_fi_f`; `ldexp_test` reuses `scalbn_test_data`.
- **Dependencies/integration:** Same runner + constants as `scalbln`; integrates legacy `ldexp` coverage via shared vectors.
- **Risks:** Ensuring `ldexp` remains behaviorally aligned with `scalbn` (exceptions/errno/sign of zero included).
- **Study notes:** Good file for int-exponent scaling behavior, especially min/subnormal boundary transitions.

### `sources/base-system/glibc/math/libm-test-setpayload.inc`
- **Purpose:** Tests `setpayload` NaN payload construction API, including success/failure returns and payload bit preservation.
- **Important symbols/config:** `TEST_Ff_b1`, `qnan_value_pl(...)`, flags `TEST_NAN_SIGN|TEST_NAN_PAYLOAD`; gated by `PAYLOAD_DIG` and `HIGH_ORDER_BIT_IS_SET_FOR_SNAN`.
- **Dependencies/integration:** Uses output-variable runner (`RUN_TEST_LOOP_Ff_b1`) and architecture-format conditionals.
- **Risks:** Payload-width and quiet/signaling-bit conventions vary by format; float128 payload handling has expected failures.
- **Study notes:** Important for understanding ABI-dependent NaN payload constraints and return-code contract.

### `sources/base-system/glibc/math/libm-test-setpayloadsig.inc`
- **Purpose:** Companion tests for `setpayloadsig`, constructing signaling NaNs with payload.
- **Important symbols/config:** Similar to `setpayload` but expected value uses `snan_value_pl(...)`; same payload/sign flags and `PAYLOAD_DIG` gates.
- **Dependencies/integration:** Same harness path and format-dependent behavior checks.
- **Risks:** sNaN encoding convention differences are especially platform-sensitive.
- **Study notes:** Compare directly with `setpayload.inc` to see quiet-vs-signaling payload policy differences.

### `sources/base-system/glibc/math/libm-test-signbit.inc`
- **Purpose:** Validates `signbit` classification across zeros, infinities, NaNs (including signed NaNs), and finite extrema.
- **Important symbols/config:** `TEST_f_b` with boolean expectations; `RUN_TEST_LOOP_f_b_tg`.
- **Dependencies/integration:** Pure classification path; no math exceptions expected.
- **Risks:** NaN sign preservation assumptions can vary if intermediate canonicalization leaks in.
- **Study notes:** Compact sanity suite for sign extraction behavior, including `-0`.

### `sources/base-system/glibc/math/libm-test-significand.inc`
- **Purpose:** Tests nonstandard/legacy `significand` behavior; comments explicitly note implementation-defined nature for NaN/inf/zero.
- **Important symbols/config:** Entire test body under `#if !TEST_FLOATN`; uses permissive flags like `INVALID_EXCEPTION_OK`.
- **Dependencies/integration:** Legacy compatibility function, not strict modern spec conformance.
- **Risks:** High portability variance by architecture and libc internals.
- **Study notes:** Treat as implementation regression tests rather than normative specification tests.

### `sources/base-system/glibc/math/libm-test-sin.inc`
- **Purpose:** Covers principal special cases for `sin` plus autogenerated accuracy vectors.
- **Important symbols/config:** Explicit checks for `sin(±inf)` invalid+`EDOM`; NaN/sNaN propagation; `AUTO_TESTS_f_f(sin)` for bulk numeric checks.
- **Dependencies/integration:** Standard harness with all-rounding-mode run (though `sin` behavior here is mostly mode-insensitive in special cases).
- **Risks:** Special-case errno/exception policy for infinities can differ across libm implementations.
- **Study notes:** Minimal manual vectors because core numeric coverage is delegated to `AUTO_TESTS`.

