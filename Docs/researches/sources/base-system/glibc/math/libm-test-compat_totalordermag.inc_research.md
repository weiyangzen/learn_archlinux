# Research: sources/base-system/glibc/math/libm-test-compat_totalordermag.inc

Source group: `group-002457-57d49c3beec5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/math/libm-test-canonicalize.inc`
- **Purpose:** Verifies `canonicalize` behavior for normal values, infinities, signed zeros, qNaN/sNaN, and NaN payload handling.
- **Key symbols/config:** `canonicalize_test_data` (`test_Ff_b1_data`), `TEST_Ffp_b1`, `TEST_NAN_SIGN`, `TEST_NAN_PAYLOAD`, `TEST_NAN_PAYLOAD_CANONICALIZE`, `HIGH_ORDER_BIT_IS_SET_FOR_SNAN`, `PAYLOAD_DIG`.
- **Dependencies:** `libm-test-driver.c` macros/types and floating-format config macros.
- **Integration role:** Stress-tests pointer-output + boolean-return contract through `RUN_TEST_LOOP_Ffp_b1` across all rounding modes.
- **Risks/study notes:** Highly format-dependent; payload/sign expectations vary by target NaN encoding and `SNAN_TESTS_PRESERVE_PAYLOAD`.

### FILE: `sources/base-system/glibc/math/libm-test-carg.inc`
- **Purpose:** Tests complex argument (`carg`) baseline behavior.
- **Key symbols/config:** `test_c_f_data`, one explicit qNaN case + `AUTO_TESTS_c_f (carg)`.
- **Dependencies:** `libm-test-driver.c`.
- **Integration role:** Minimal manual edge coverage; relies heavily on generated auto tests.
- **Risks/study notes:** Sparse hand-written cases may miss subtle branch-cut/sign-zero regressions without strong auto vectors.

### FILE: `sources/base-system/glibc/math/libm-test-casin.inc`
- **Purpose:** Validates complex arc-sine edge semantics (infinity, signed-zero, NaN propagation).
- **Key symbols/config:** `TEST_c_c`, constants `lit_pi_4_d`, `lit_pi_2_d`, flags like `IGNORE_ZERO_INF_SIGN`, `INVALID_EXCEPTION_OK`.
- **Dependencies:** Driver complex-check machinery and constant macros.
- **Integration role:** Canonical branch/exception matrix for `casin` across rounding modes.
- **Risks/study notes:** Correct sign of zero and infinity-directed imaginary parts are delicate and architecture-sensitive.

### FILE: `sources/base-system/glibc/math/libm-test-casinh.inc`
- **Purpose:** Tests complex inverse hyperbolic sine special-value behavior.
- **Key symbols/config:** Similar shape to `casin` with `lit_pi_4_d`/`lit_pi_2_d`, NaN/Inf combinations.
- **Dependencies:** `libm-test-driver.c` complex loops.
- **Integration role:** Ensures branch-cut continuity and signed-zero handling for `casinh`.
- **Risks/study notes:** `IGNORE_ZERO_INF_SIGN` entries indicate known implementation latitude; compare carefully during regressions.

### FILE: `sources/base-system/glibc/math/libm-test-catan.inc`
- **Purpose:** Tests complex arc-tangent behavior, especially singularities around imaginary `±1` and infinities.
- **Key symbols/config:** `DIVIDE_BY_ZERO_EXCEPTION`, `lit_pi_2_d`, NaN/Inf and sign-zero patterns.
- **Dependencies:** Driver complex test loop.
- **Integration role:** Covers principal value and exception signaling expectations for `catan`.
- **Risks/study notes:** Division-by-zero signaling and signed-zero in imaginary output are common portability pitfalls.

### FILE: `sources/base-system/glibc/math/libm-test-catanh.inc`
- **Purpose:** Validates `catanh` near poles at real `±1` and with infinite/NaN components.
- **Key symbols/config:** `DIVIDE_BY_ZERO_EXCEPTION`, `lit_pi_2_d`, `IGNORE_ZERO_INF_SIGN`.
- **Dependencies:** Driver macros/types.
- **Integration role:** Complements `catan` with hyperbolic inverse branch behavior.
- **Risks/study notes:** Pole handling and zero-sign propagation are subtle; this file is a strong oracle for those semantics.

### FILE: `sources/base-system/glibc/math/libm-test-cbrt.inc`
- **Purpose:** Tests scalar cube root core special cases.
- **Key symbols/config:** `test_f_f_data`, explicit Inf/NaN/sNaN cases + `AUTO_TESTS_f_f`.
- **Dependencies:** Driver float test loop.
- **Integration role:** Baseline correctness and exception signaling for `cbrt`.
- **Risks/study notes:** Manual coverage is short; numeric-accuracy burden is mostly in auto-generated vectors.

### FILE: `sources/base-system/glibc/math/libm-test-ccos.inc`
- **Purpose:** Exercises complex cosine over extensive Inf/NaN/sign-zero combinations.
- **Key symbols/config:** `INVALID_EXCEPTION`, `IGNORE_ZERO_INF_SIGN`, many explicit asymptotic expectations.
- **Dependencies:** Complex test framework in driver.
- **Integration role:** High-value conformance checks for transcendental complex behavior.
- **Risks/study notes:** Multiple accepted-sign exceptions mean some outputs are intentionally loose in sign details.

### FILE: `sources/base-system/glibc/math/libm-test-ccosh.inc`
- **Purpose:** Tests complex hyperbolic cosine special-case matrix.
- **Key symbols/config:** Similar structure to `ccos`, with different asymptotic signs for `ccosh`.
- **Dependencies:** Driver complex macros.
- **Integration role:** Verifies parity/branch behavior and exception model for `ccosh`.
- **Risks/study notes:** Inf×finite mappings and NaN interactions are implementation-sensitive.

### FILE: `sources/base-system/glibc/math/libm-test-ceil.inc`
- **Purpose:** Thoroughly validates `ceil` including huge exponents, subnormals, NaNs, and long-double-only cases.
- **Key symbols/config:** `MANT_DIG` gates, many exact integer-boundary vectors, `NO_INEXACT_EXCEPTION`.
- **Dependencies:** Driver float loop and type-format macros.
- **Integration role:** Strong boundary test suite for rounding-toward-`+∞` semantics.
- **Risks/study notes:** Dense architecture-conditional coverage; failures often indicate format-specific rounding implementation bugs.

### FILE: `sources/base-system/glibc/math/libm-test-cexp.inc`
- **Purpose:** Tests complex exponential for infinities, NaNs, and sign-zero behavior.
- **Key symbols/config:** `INVALID_EXCEPTION`, `IGNORE_ZERO_INF_SIGN`, explicit asymptotes.
- **Dependencies:** Complex test loop in driver.
- **Integration role:** Validates special-value conformance for `cexp`.
- **Risks/study notes:** Sign and NaN behavior around infinite imaginary parts can differ across libm backends.

### FILE: `sources/base-system/glibc/math/libm-test-cimag.inc`
- **Purpose:** Tests extraction of imaginary component from complex values.
- **Key symbols/config:** `test_c_f_data`, includes sNaN/qNaN, infinities, signed-zero preservation.
- **Dependencies:** Driver `RUN_TEST_LOOP_c_f`.
- **Integration role:** Confirms accessor-like behavior with no unexpected exceptions.
- **Risks/study notes:** Ensures no accidental canonicalization/quieting side effects during component extraction.

### FILE: `sources/base-system/glibc/math/libm-test-clog.inc`
- **Purpose:** Validates complex natural log branch cuts and argument conventions.
- **Key symbols/config:** `DIVIDE_BY_ZERO_EXCEPTION`, `lit_pi*` constants, NaN/Inf patterns.
- **Dependencies:** Driver complex checks and constants.
- **Integration role:** Primary special-case oracle for `clog` branch behavior.
- **Risks/study notes:** Correct angle (`arg`) signs at signed-zero boundaries are critical and easy to regress.

### FILE: `sources/base-system/glibc/math/libm-test-clog10.inc`
- **Purpose:** Same as `clog` but base-10 scaling in imaginary part.
- **Key symbols/config:** `lit_pi_ln10_d`, `lit_pi_2_ln10_m_d`, related constants.
- **Dependencies:** Driver constants/test loop.
- **Integration role:** Confirms `clog10` branch behavior and ln(10) scaling correctness.
- **Risks/study notes:** Constant-scaling mistakes show up here even if `clog` passes.

### FILE: `sources/base-system/glibc/math/libm-test-compat_totalorder.inc`
- **Purpose:** Tests versioned compatibility symbol resolution for `totalorder`.
- **Key symbols/config:** `TEST_COMPAT`, `COMPAT_VER`, `compat_symbol_reference`, `GLIBC_2_31` gate.
- **Dependencies:** `shlib-compat.h`, `first-versions.h`, included `libm-test-totalorder.c`.
- **Integration role:** ABI/backward-compat validation rather than numeric algorithm validation.
- **Risks/study notes:** Conditional compilation means test may be absent on some configs; ABI drift bugs can hide if gates don’t trigger.

### FILE: `sources/base-system/glibc/math/libm-test-compat_totalordermag.inc`
- **Purpose:** Compatibility-symbol test for `totalordermag`.
- **Key symbols/config:** Same pattern as compat `totalorder` with `compat_totalordermag`.
- **Dependencies:** `shlib-compat.h`, `first-versions.h`, included `libm-test-totalordermag.c`.
- **Integration role:** Ensures old symbol versions remain callable and semantically correct.
- **Risks/study notes:** Same gate-dependent coverage risk as other compat tests.

### FILE: `sources/base-system/glibc/math/libm-test-compoundn.inc`
- **Purpose:** Tests `compoundn` (newer function) over NaN/sNaN, negative-domain, infinities, and extreme integer exponents.
- **Key symbols/config:** `test_fL_f_data` (`long long` exponent), `LLONG_MAX/MIN`, error flags like `ERRNO_ERANGE`, `DIVIDE_BY_ZERO_EXCEPTION`.
- **Dependencies:** Driver 2-arg float/integer loop.
- **Integration role:** Defines normative edge behavior for recently added API.
- **Risks/study notes:** Domain and pole semantics are strict here; easy mismatch across implementations.

### FILE: `sources/base-system/glibc/math/libm-test-conj.inc`
- **Purpose:** Tests complex conjugation behavior and sign flip of imaginary component.
- **Key symbols/config:** sNaN/qNaN/infinity/signed-zero cases, `NO_INEXACT_EXCEPTION`.
- **Dependencies:** Driver complex loop.
- **Integration role:** Verifies low-level complex utility correctness.
- **Risks/study notes:** NaN payload/sign preservation expectations are implicit; regressions often subtle.

### FILE: `sources/base-system/glibc/math/libm-test-copysign.inc`
- **Purpose:** Exhaustively validates sign-bit transfer behavior across zeros, normals, infinities, qNaN/sNaN.
- **Key symbols/config:** `TEST_NAN_SIGN`, `NO_INEXACT_EXCEPTION`, wide matrix of sign combinations.
- **Dependencies:** Driver 2-arg float loop.
- **Integration role:** Foundational IEEE-754 primitive conformance test.
- **Risks/study notes:** Critical for NaN sign propagation policy and signed-zero correctness.

### FILE: `sources/base-system/glibc/math/libm-test-cos.inc`
- **Purpose:** Basic special-case tests for real cosine.
- **Key symbols/config:** Inf -> domain error (`ERRNO_EDOM`), NaN/sNaN handling, `AUTO_TESTS_f_f`.
- **Dependencies:** Driver float loop.
- **Integration role:** Minimal hand tests plus generated numeric corpus.
- **Risks/study notes:** Manual cases are sparse; rely on auto tests for accuracy/ULP coverage.

### FILE: `sources/base-system/glibc/math/libm-test-cosh.inc`
- **Purpose:** Basic special-case tests for real hyperbolic cosine.
- **Key symbols/config:** `cosh(±∞)=+∞`, NaN/sNaN signaling.
- **Dependencies:** Driver float loop.
- **Integration role:** Baseline correctness for special values.
- **Risks/study notes:** Limited manual set; numerical quality mostly delegated to `AUTO_TESTS`.

### FILE: `sources/base-system/glibc/math/libm-test-cospi.inc`
- **Purpose:** Tests `cospi` special-case behavior (newer API family).
- **Key symbols/config:** Inf domain errors, NaN/sNaN handling + auto tests.
- **Dependencies:** Driver float test framework.
- **Integration role:** Ensures parity with `cos`-style special handling for π-scaled argument variant.
- **Risks/study notes:** Important for new-function stabilization; sparse manual vectors.

### FILE: `sources/base-system/glibc/math/libm-test-cpow.inc`
- **Purpose:** Minimal explicit test for complex power plus auto-generated suite.
- **Key symbols/config:** `test_cc_c_data`, one qNaN baseline entry, `AUTO_TESTS_cc_c`.
- **Dependencies:** Driver complex binary-function loop.
- **Integration role:** Relies on generated vectors for meaningful coverage.
- **Risks/study notes:** Hand coverage is almost empty; debugging needs generated test source context.

### FILE: `sources/base-system/glibc/math/libm-test-cproj.inc`
- **Purpose:** Tests Riemann-sphere projection semantics for complex numbers.
- **Key symbols/config:** Extensive finite/Inf/NaN/signed-zero mapping expectations.
- **Dependencies:** Driver complex loop.
- **Integration role:** Captures canonicalization behavior when components are infinite.
- **Risks/study notes:** Zero-sign on projected imaginary component is intentionally specified; easy to break.

### FILE: `sources/base-system/glibc/math/libm-test-creal.inc`
- **Purpose:** Tests extraction of real component from complex values.
- **Key symbols/config:** Signed-zero, NaN/sNaN, infinities; `NO_INEXACT_EXCEPTION`.
- **Dependencies:** Driver `RUN_TEST_LOOP_c_f`.
- **Integration role:** Companion to `cimag` for accessor correctness.
- **Risks/study notes:** Confirms no unintended exceptions or value transformation.

### FILE: `sources/base-system/glibc/math/libm-test-csin.inc`
- **Purpose:** Extensive complex sine special-value behavior checks.
- **Key symbols/config:** `INVALID_EXCEPTION`, `IGNORE_ZERO_INF_SIGN`, NaN/Inf matrices.
- **Dependencies:** Driver complex loop and constants.
- **Integration role:** Branch/cut and asymptotic conformance oracle for `csin`.
- **Risks/study notes:** Mixed relaxed/strict sign expectations require careful interpretation of failures.

### FILE: `sources/base-system/glibc/math/libm-test-csinh.inc`
- **Purpose:** Complex hyperbolic sine edge-case suite.
- **Key symbols/config:** Similar to `csin` but hyperbolic mappings; multiple invalid/ignore-sign flags.
- **Dependencies:** Driver complex framework.
- **Integration role:** Ensures `csinh` special-value semantics match C/IEEE expectations.
- **Risks/study notes:** Distinguishing acceptable sign flexibility vs true errors is key.

### FILE: `sources/base-system/glibc/math/libm-test-csqrt.inc`
- **Purpose:** Tests principal complex square root branch behavior with Inf/NaN/signed-zero.
- **Key symbols/config:** Extensive quadrant/inf cases, `INVALID_EXCEPTION_OK` allowances.
- **Dependencies:** Driver complex loop.
- **Integration role:** Core branch-cut correctness test for `csqrt`.
- **Risks/study notes:** Principal-branch and sign conventions are highly sensitive and cross-platform fragile.

### FILE: `sources/base-system/glibc/math/libm-test-ctan.inc`
- **Purpose:** Very broad `ctan` special-case suite, especially `imag=±∞` limiting behavior and sign-zero parity cycles.
- **Key symbols/config:** Arch/format guards (`TEST_COND_binary32`, `MAX_EXP`), many explicit expected sign-zero outcomes.
- **Dependencies:** Driver complex loop and format macros.
- **Integration role:** High-coverage stress test for complex tangent asymptotics.
- **Risks/study notes:** Large matrix is regression-prone; failures often tied to reduction/parity handling at huge magnitudes.

### FILE: `sources/base-system/glibc/math/libm-test-ctanh.inc`
- **Purpose:** Analogous extensive suite for `ctanh`, with `real=±∞` limiting behavior.
- **Key symbols/config:** Same style guards and sign-pattern cycles as `ctan`.
- **Dependencies:** Driver complex framework.
- **Integration role:** Validates saturation to `±1` real part and sign handling of tiny imaginary outputs.
- **Risks/study notes:** Huge-magnitude parity/sign-zero rules are nuanced; architecture-dependent paths matter.

### FILE: `sources/base-system/glibc/math/libm-test-driver.c`
- **Purpose:** Central libm test harness providing constants, data structs, per-signature runners, rounding-mode orchestration, and test program entrypoint.
- **Key symbols/config:** `ALL_RM_TEST`, `RUN_TEST_LOOP_*`, `START/END`, `TEST_NAN_PAYLOAD_CANONICALIZE`, type-dependent constants/macros (`FLOAT`, `ARG_FLOAT`, `TYPE_MAX`, `MANT_DIG`, etc.), rounding-mode guards/fallbacks.
- **Dependencies:** `libm-test-support.h`, `math-tests-arch.h`, libc `fenv`, generated per-function `.inc` files.
- **Integration role:** All per-function test includes compile against this driver; it enforces common behavior for exception checking, errno, and max-error tracking.
- **Risks/study notes:** Macro-heavy design is powerful but hard to audit; signature mismatch or macro misuse can silently skew test meaning. This file is the primary place to understand framework semantics.

### FILE: `sources/base-system/glibc/math/libm-test-erf.inc`
- **Purpose:** Special-value tests for `erf`.
- **Key symbols/config:** `erf(±∞)=±1`, NaN/sNaN handling, `AUTO_TESTS_f_f`.
- **Dependencies:** Driver float loop.
- **Integration role:** Baseline conformance plus auto-generated accuracy tests.
- **Risks/study notes:** Handwritten set is tiny; numeric regression detection depends on auto vectors.

### FILE: `sources/base-system/glibc/math/libm-test-erfc.inc`
- **Purpose:** Special-value tests for `erfc`.
- **Key symbols/config:** `erfc(+∞)=0`, `erfc(-∞)=2`, NaN behavior.
- **Dependencies:** Driver float macros.
- **Integration role:** Edge-value conformance guard for complementary error function.
- **Risks/study notes:** No explicit sNaN lines here unlike many files; potential signaling differences rely on generated tests/framework defaults.

### FILE: `sources/base-system/glibc/math/libm-test-exp.inc`
- **Purpose:** Special-case checks for `exp`.
- **Key symbols/config:** `exp(+∞)=+∞`, `exp(-∞)=0`, NaN/sNaN behavior + auto tests.
- **Dependencies:** Driver float loop.
- **Integration role:** Baseline correctness plus generated range/accuracy coverage.
- **Risks/study notes:** Manual suite mostly validates special values and exceptions, not approximation quality.

### FILE: `sources/base-system/glibc/math/libm-test-exp10.inc`
- **Purpose:** Special-case checks for `exp10`.
- **Key symbols/config:** Same style as `exp`; NaN/sNaN and infinities.
- **Dependencies:** Driver framework.
- **Integration role:** Ensures base-10 exponential API has consistent special-case semantics.
- **Risks/study notes:** Numerical precision behavior is delegated to auto tests.

### FILE: `sources/base-system/glibc/math/libm-test-exp10m1.inc`
- **Purpose:** Tests `exp10m1` edge behavior.
- **Key symbols/config:** `exp10m1(-∞)=-1`, `exp10m1(+∞)=+∞`, NaN/sNaN handling.
- **Dependencies:** Driver float loop.
- **Integration role:** Regression guard for newer “minus-one” API semantics.
- **Risks/study notes:** Corner-case cancellation quality not visible in manual vectors.

### FILE: `sources/base-system/glibc/math/libm-test-exp2.inc`
- **Purpose:** Special-case checks for `exp2`.
- **Key symbols/config:** `exp2(+∞)=+∞`, `exp2(-∞)=0`, NaN/sNaN handling.
- **Dependencies:** Driver loop macros.
- **Integration role:** Baseline IEEE-style behavior for base-2 exponentiation.
- **Risks/study notes:** Manual cases limited; trust auto suite for deeper coverage.

### FILE: `sources/base-system/glibc/math/libm-test-exp2m1.inc`
- **Purpose:** Tests `exp2m1` special values.
- **Key symbols/config:** `exp2m1(-∞)=-1`, NaN/sNaN signaling patterns.
- **Dependencies:** Driver float framework.
- **Integration role:** Companion to `exp10m1` and `expm1` for new APIs.
- **Risks/study notes:** Same limited manual-depth caveat.

### FILE: `sources/base-system/glibc/math/libm-test-expm1.inc`
- **Purpose:** Special-value checks for `expm1`.
- **Key symbols/config:** `expm1(+∞)=+∞`, `expm1(-∞)=-1`, NaN/sNaN behavior.
- **Dependencies:** Driver loop macros.
- **Integration role:** Baseline semantic guard for cancellation-friendly exponential minus one.
- **Risks/study notes:** Fine-grained near-zero accuracy largely in auto tests, not handwritten entries.

### FILE: `sources/base-system/glibc/math/libm-test-fabs.inc`
- **Purpose:** Tests absolute value semantics including NaN sign behavior.
- **Key symbols/config:** `TEST_NAN_SIGN`, infinities, min/max/subnormal coverage, `NO_INEXACT_EXCEPTION`.
- **Dependencies:** Driver float loop.
- **Integration role:** Foundational primitive validation for sign stripping.
- **Risks/study notes:** Includes sNaN pass-through expectations (non-quieting here), which can reveal implementation differences.

### FILE: `sources/base-system/glibc/math/libm-test-fdim.inc`
- **Purpose:** Extensive `fdim(x,y)=max(x-y,0)` conformance suite with overflow/NaN/Inf/signaling cases.
- **Key symbols/config:** rounding-specific expected variants, `plus_oflow`, `ERRNO_PLUS_OFLOW`, `XFAIL_ROUNDING_IBM128_LIBGCC`.
- **Dependencies:** Driver 2-arg float runner and per-rounding support.
- **Integration role:** Strong oracle for exceptions, errno, and corner arithmetic semantics.
- **Risks/study notes:** Architecture-specific XFAIL markers indicate known backend differences; interpret failures with target format context.

### FILE: `sources/base-system/glibc/math/libm-test-floor.inc`
- **Purpose:** Thorough `floor` validation across tiny/huge magnitudes and long-double precision boundaries.
- **Key symbols/config:** `MANT_DIG`-gated long-double vectors, signed-zero expectations, many power-of-two boundaries.
- **Dependencies:** Driver float loop and format macros.
- **Integration role:** Complement to `ceil`, ensuring robust rounding-toward-`-∞` semantics.
- **Risks/study notes:** Large conditional matrix can mask coverage gaps on narrower formats.

### FILE: `sources/base-system/glibc/math/libm-test-fma.inc`
- **Purpose:** Massive edge-case suite for fused multiply-add, especially NaN/sNaN, Inf*0 invalids, overflow, and sign combinations.
- **Key symbols/config:** `test_fff_f_data`, flags like `INVALID_EXCEPTION_OK`, `XFAIL_ROUNDING_IBM128_LIBGCC`, comments referencing historical bug 6801.
- **Dependencies:** Driver 3-arg float loop and exception/errno checks.
- **Integration role:** Critical correctness guard for one of the most subtle IEEE-754 operations.
- **Risks/study notes:** Extremely dense and policy-sensitive; differences in invalid precedence, signaling, or backend fma implementation show up quickly.

### FILE: `sources/base-system/glibc/math/libm-test-fmax.inc`
- **Purpose:** Tests legacy `fmax` semantics (quiet NaN preference behavior where numeric operand can win).
- **Key symbols/config:** Explicit signed-zero QoI note, broad NaN/sNaN/Inf matrix.
- **Dependencies:** Driver 2-arg float loop.
- **Integration role:** Differentiates legacy `fmax` behavior from newer `fmaximum*` APIs.
- **Risks/study notes:** Semantics around NaNs are intentionally different from `fmaximum`; easy confusion source.

### FILE: `sources/base-system/glibc/math/libm-test-fmaximum.inc`
- **Purpose:** Tests IEEE-754-2019 style `fmaximum` behavior where any qNaN generally propagates.
- **Key symbols/config:** Similar matrix to `fmax`, but expected outputs differ notably on NaN inputs.
- **Dependencies:** Driver float loop.
- **Integration role:** Defines modern maximum semantics distinct from C legacy `fmax`.
- **Risks/study notes:** Side-by-side comparison with `fmax` is essential to avoid accidental semantic conflation.

### FILE: `sources/base-system/glibc/math/libm-test-fmaximum_mag.inc`
- **Purpose:** Tests `fmaximum_mag` (choose operand with greater magnitude, with tie/sign rules plus NaN behavior).
- **Key symbols/config:** Rich signed/tie combinations for subnormals/normals/infinities and NaN cases.
- **Dependencies:** Driver 2-arg float loop.
- **Integration role:** Validates magnitude-based max API semantics introduced in newer standards.
- **Risks/study notes:** Tie-breaking and sign retention are subtle; this file is a key oracle for those policy choices.

