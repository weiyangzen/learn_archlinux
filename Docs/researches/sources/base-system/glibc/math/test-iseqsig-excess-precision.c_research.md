# Research: sources/base-system/glibc/math/test-iseqsig-excess-precision.c

Source group: `group-002462-960546ebdcd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/math/s_compoundn_template.c`
- **Purpose:** Implements `__compoundn(x, y)` = `(1+x)^y` for integer `y`, with careful error/exception semantics.
- **Important symbols/config:** `add_split`, `mul3_split`, `compare`, `M_SET_RESTORE_ROUND(FE_TONEAREST)`, `M_SUF(__pown)`, compensated summation over `parts[]`, `declare_mgen_alias`.
- **Deps/integration:** Uses internal libm helpers (`math_narrow_eval`, `math_force_eval`, `math_opt_barrier`, `fma`, `__exp`, `__nextup/down`) and `errno`.
- **Risks/study notes:** Numerically complex path for correction factor; sensitive to rounding mode, signaling NaN, and overflow/underflow edge cases.

### `sources/base-system/glibc/math/s_cospi_template.c`
- **Purpose:** Computes `cos(pi*x)` with argument reduction specialized for multiples/fractions of 1.
- **Important symbols/config:** reduction via `x - 2*round(0.5*x)`, branches at `0.25/0.5/0.75`, `EDOM` on `inf`.
- **Deps/integration:** Calls internal `__cos`/`__sin`; template macros provide float-type variants.
- **Risks/study notes:** Exact-half comparisons and reduction quality are key for correct signed zero and quadrant behavior.

### `sources/base-system/glibc/math/s_cpow_template.c`
- **Purpose:** Complex power implementation via identity `exp(c*log(x))`.
- **Important symbols/config:** Single expression `M_SUF(__cexp)(c * M_SUF(__clog)(x))`.
- **Deps/integration:** Delegates all special-case behavior to `__clog` and `__cexp`.
- **Risks/study notes:** Branch-cut/NaN/Inf semantics fully inherited from dependencies; minimal local logic.

### `sources/base-system/glibc/math/s_cproj_template.c`
- **Purpose:** Projects complex value onto Riemann sphere (`cproj`).
- **Important symbols/config:** If either part infinite: real `= INFINITY`, imag `= copysign(0, imag(x))`.
- **Deps/integration:** Uses `isinf`, `M_COPYSIGN`, aliasing macros.
- **Risks/study notes:** Signed-zero preservation in imaginary component is intentional and standards-relevant.

### `sources/base-system/glibc/math/s_csin_template.c`
- **Purpose:** Complex sine for all classes (finite/inf/nan), with overflow-avoidance scaling.
- **Important symbols/config:** `fpclassify`, `M_SINCOS`, threshold `t=(M_MAX_EXP-1)*ln2`, staged `exp` scaling, `feraiseexcept(FE_INVALID)`.
- **Deps/integration:** Uses internal underflow check helper and many libm primitives.
- **Risks/study notes:** Dense branch matrix; correctness depends on class handling and large-imaginary scaling path.

### `sources/base-system/glibc/math/s_csinh_template.c`
- **Purpose:** Complex hyperbolic sine counterpart to `csin`, similarly robust for extremes.
- **Important symbols/config:** Similar `t` scaling strategy, finite/inf/nan class matrix, sign handling via `negate`.
- **Deps/integration:** Same math-private/underflow framework as `csin`.
- **Risks/study notes:** Easy to regress symmetry/sign rules; large-real overflow handling is subtle.

### `sources/base-system/glibc/math/s_csqrt_template.c`
- **Purpose:** Complex square root with robust scaling to avoid overflow/underflow/cancellation.
- **Important symbols/config:** classification fast paths, scaling by `scalbn`, uses `hypot`, computes `r/s` via stable formulas.
- **Deps/integration:** Internal underflow forcing and math-private macros.
- **Risks/study notes:** Precision-sensitive; branch correctness for zeros/infinities/NaNs and sign of imag part is critical.

### `sources/base-system/glibc/math/s_ctan_template.c`
- **Purpose:** Complex tangent with stable formulations and huge-imaginary asymptotics.
- **Important symbols/config:** formula using `sin/cos/sinh/cosh`, threshold `t`, asymptotic imag `-> ±1`.
- **Deps/integration:** relies on `M_SINCOS`, hyperbolics, underflow helper, `FE_INVALID` for some non-finite cases.
- **Risks/study notes:** Denominator conditioning and asymptotic branch can affect subnormal/sign behavior.

### `sources/base-system/glibc/math/s_ctanh_template.c`
- **Purpose:** Complex hyperbolic tangent; dual of `ctan`.
- **Important symbols/config:** asymptotic real `-> ±1` for large real part; finite/non-finite case handling mirrors `ctan`.
- **Deps/integration:** same support stack as `ctan`.
- **Risks/study notes:** Non-finite path and trap behavior (`FE_INVALID`) need architecture-aware testing.

### `sources/base-system/glibc/math/s_exp10m1_template.c`
- **Purpose:** Computes `10^x - 1` with better accuracy near zero and sensible extreme handling.
- **Important symbols/config:** small range uses `expm1(ln10*x)`, large positive delegates to `__ieee754_exp10` with `ERANGE`, large negative returns `-1`.
- **Deps/integration:** uses `math_check_force_underflow`, `errno`.
- **Risks/study notes:** cutoff heuristics (`M_MANT_DIG/3 + 2`) govern accuracy/perf tradeoff.

### `sources/base-system/glibc/math/s_exp2m1_template.c`
- **Purpose:** Computes `2^x - 1` with near-zero accuracy and rounding-mode corner handling.
- **Important symbols/config:** small range via `expm1(ln2*x)`; special `x==M_MAX_EXP` handling in downward/towardzero modes.
- **Deps/integration:** uses `fenv` (`fegetround`) and `__ieee754_exp2`.
- **Risks/study notes:** Rounding-mode-specific overflow behavior is easy to break.

### `sources/base-system/glibc/math/s_fdim_template.c`
- **Purpose:** Positive difference `max(x-y,0)`.
- **Important symbols/config:** returns `0` if `x<=y`; sets `ERANGE` if subtraction overflows to inf from finite inputs.
- **Deps/integration:** `math_narrow_eval` for proper evaluation width.
- **Risks/study notes:** Straightforward, but overflow detection semantics are important.

### `sources/base-system/glibc/math/s_fmax_template.c`
- **Purpose:** C `fmax` numeric maximum with NaN/signaling semantics.
- **Important symbols/config:** builtin fast path optional; tie keeps `+0` over `-0`; signaling NaN via `x+y`.
- **Deps/integration:** template/builtin selection by `M_USE_BUILTIN(FMAX)`.
- **Risks/study notes:** Distinguish from `fmaximum*` family (different NaN rules).

### `sources/base-system/glibc/math/s_fmaximum_mag_num_template.c`
- **Purpose:** Return number with larger magnitude, treating quiet NaN as missing operand.
- **Important symbols/config:** compares `fabs`; tie-breaking by sign; unordered path prefers non-NaN.
- **Deps/integration:** IEC 60559 “*_num” style behavior.
- **Risks/study notes:** NaN policy differs from non-`num` variant.

### `sources/base-system/glibc/math/s_fmaximum_mag_template.c`
- **Purpose:** Max-magnitude operation that propagates NaN on unordered.
- **Important symbols/config:** same magnitude comparison/tie rules as above; unordered returns `x+y`.
- **Deps/integration:** complements `_mag_num` variant.
- **Risks/study notes:** `x+y` path intentionally raises invalid for sNaN.

### `sources/base-system/glibc/math/s_fmaximum_num_template.c`
- **Purpose:** Maximum-number operation (ignore quiet NaN if possible).
- **Important symbols/config:** ordered case uses builtin/manual compare and signed-zero tie rule; unordered picks non-NaN.
- **Deps/integration:** IEC 60559 number-style max function.
- **Risks/study notes:** Different from `fmax`/`fmaximum` under NaNs; test coverage should separate all three.

### `sources/base-system/glibc/math/s_fmaximum_template.c`
- **Purpose:** Maximum operation that propagates NaN on unordered.
- **Important symbols/config:** ordered compare + signed-zero tie; unordered returns `x+y`.
- **Deps/integration:** non-`num` counterpart.
- **Risks/study notes:** Expected to trap on signaling NaNs through arithmetic path.

### `sources/base-system/glibc/math/s_fmaxmag_template.c`
- **Purpose:** C-style max-magnitude with signaling-NaN handling.
- **Important symbols/config:** ordered compares `fabs`; unordered: if sNaN then `x+y`, else choose non-NaN.
- **Deps/integration:** analogous to `fmax` but magnitude-based.
- **Risks/study notes:** Subtle distinction from `fmaximum_mag*` pair.

### `sources/base-system/glibc/math/s_fmin_template.c`
- **Purpose:** C `fmin` numeric minimum.
- **Important symbols/config:** builtin optional; tie keeps `-0`; signaling NaN via `x+y`; quiet-NaN chooses numeric arg.
- **Deps/integration:** mirror of `s_fmax_template.c`.
- **Risks/study notes:** Signed-zero tie semantics are standards-critical.

### `sources/base-system/glibc/math/s_fminimum_mag_num_template.c`
- **Purpose:** Minimum-magnitude number operation (quiet-NaN as missing).
- **Important symbols/config:** `fabs` compare, sign-based tie, unordered chooses non-NaN.
- **Deps/integration:** `_num` flavor.
- **Risks/study notes:** Different NaN behavior from non-`num`.

### `sources/base-system/glibc/math/s_fminimum_mag_template.c`
- **Purpose:** Minimum-magnitude operation with NaN propagation.
- **Important symbols/config:** ordered magnitude compare; unordered returns `x+y`.
- **Deps/integration:** paired with `_mag_num`.
- **Risks/study notes:** `x+y` trap behavior intentional.

### `sources/base-system/glibc/math/s_fminimum_num_template.c`
- **Purpose:** Minimum-number operation.
- **Important symbols/config:** ordered compare/tie via sign; unordered chooses non-NaN.
- **Deps/integration:** counterpart to `fmaximum_num`.
- **Risks/study notes:** Must keep consistent with IEC 60559 “minimumNumber”.

### `sources/base-system/glibc/math/s_fminimum_template.c`
- **Purpose:** Minimum operation propagating NaN.
- **Important symbols/config:** ordered min; unordered `x+y`.
- **Deps/integration:** counterpart to `fmaximum`.
- **Risks/study notes:** NaN/sNaN behavior differs from `fmin`.

### `sources/base-system/glibc/math/s_fminmag_template.c`
- **Purpose:** C-style minimum magnitude.
- **Important symbols/config:** ordered magnitude compare; unordered handles sNaN via `x+y`, else non-NaN selection.
- **Deps/integration:** mirror of `fmaxmag`.
- **Risks/study notes:** Tie and NaN semantics matter for conformance.

### `sources/base-system/glibc/math/s_iscanonicall.c`
- **Purpose:** Stub marker; no default implementation needed.
- **Important symbols/config:** comment-only.
- **Deps/integration:** likely architecture-specific replacement elsewhere.
- **Risks/study notes:** Missing implementation is intentional.

### `sources/base-system/glibc/math/s_iseqsig_template.c`
- **Purpose:** Implements signaling equality test `iseqsig`.
- **Important symbols/config:** uses `x<=y` and `x>=y` to detect equality/unordered; raises `FE_INVALID` and sets `EDOM` on unordered.
- **Deps/integration:** depends on `fix-fp-int-compare-invalid.h` for platform compare-invalid behavior.
- **Risks/study notes:** Excess-precision and compare-invalid quirks are key portability concern.

### `sources/base-system/glibc/math/s_ldexp_template.c`
- **Purpose:** Legacy `ldexp` wrapper via `scalbn`.
- **Important symbols/config:** finite/nonzero early return, `M_SCALBN(value,exp)`, `ERANGE` on inf/zero result.
- **Deps/integration:** exports aliases for `ldexp`, wrapper `scalbn`.
- **Risks/study notes:** Historical implementation; errno behavior tied to range result, not full exception detail.

### `sources/base-system/glibc/math/s_log10p1_template.c`
- **Purpose:** Computes `log10(1+x)` with near-zero care and proper domain/range errno.
- **Important symbols/config:** `x<=-1` sets `ERANGE`/`EDOM`; tiny `x` uses linearized `LOG10E*x` with forced underflow checks.
- **Deps/integration:** combines `__log1p` with scaling constant.
- **Risks/study notes:** Narrow-eval path avoids missed underflow and zero-from-nonzero corner cases.

### `sources/base-system/glibc/math/s_log2p1_template.c`
- **Purpose:** Computes `log2(1+x)` with small-x optimization.
- **Important symbols/config:** same `x<=-1` errno logic; tiny x uses `LOG2E*x` then underflow check.
- **Deps/integration:** main path uses `__log1p`.
- **Risks/study notes:** comment notes avoiding spurious underflow compared with raw `log1p`.

### `sources/base-system/glibc/math/s_nan_template.c`
- **Purpose:** `nan` constructor returning quiet NaN from payload string.
- **Important symbols/config:** single call `M_STRTO_NAN(tagp,NULL,0)`.
- **Deps/integration:** relies on string-to-NaN backend and alias generation.
- **Risks/study notes:** Payload interpretation delegated; correctness tested elsewhere.

### `sources/base-system/glibc/math/s_nextafter.c`
- **Purpose:** Double-precision `nextafter`.
- **Important symbols/config:** bit-level word extraction/insertion, NaN handling via `x+y`, explicit underflow/overflow forcing and `ERANGE`.
- **Deps/integration:** classic fdlibm-derived core plus glibc alias plumbing.
- **Risks/study notes:** Bit-manipulation correctness and exception-raising side effects are critical.

### `sources/base-system/glibc/math/s_nextdown_template.c`
- **Purpose:** `nextdown(x)` implemented as `-nextup(-x)`.
- **Important symbols/config:** simple wrapper around `__nextup`.
- **Deps/integration:** shared semantics with nextup implementation.
- **Risks/study notes:** correctness inherited from `nextup`; tiny surface area.

### `sources/base-system/glibc/math/s_nexttowardf.c`
- **Purpose:** `nexttowardf(float,long double)` stepping float toward long-double target.
- **Important symbols/config:** bit-word manipulation, NaN checks, underflow/overflow forcing with `ERANGE`.
- **Deps/integration:** fdlibm style, for ABI where double/long double relation fits this path.
- **Risks/study notes:** mixed-type compare and architecture assumptions can be delicate.

### `sources/base-system/glibc/math/s_nexttowardl.c`
- **Purpose:** Stub note that `nexttowardl` aliases `nextafterl`.
- **Important symbols/config:** comment-only.
- **Deps/integration:** implemented via alias elsewhere.
- **Risks/study notes:** intentional no-op file.

### `sources/base-system/glibc/math/s_pown_template.c`
- **Purpose:** Integer-power `pown(x,y)` with robust large-exponent handling and errno semantics.
- **Important symbols/config:** small-exponent fast path via `__ieee754_pow`; large `y` split into chunks (`M_MANT_DIG` bits) under forced round-to-nearest.
- **Deps/integration:** uses fenv private restore macro, narrow eval, overflow/underflow correction.
- **Risks/study notes:** Chunking logic and rounding-mode isolation are subtle but central.

### `sources/base-system/glibc/math/s_powr_template.c`
- **Purpose:** Implements IEEE `powr` semantics (`exp(y*log(x))`-based domain rules).
- **Important symbols/config:** explicit domain-invalid cases (`x<0`, `0^0`, `1^inf`, `inf^0`) -> `EDOM` and NaN.
- **Deps/integration:** core compute uses `__ieee754_pow(fabs(x),y)`.
- **Risks/study notes:** Semantics intentionally differ from C `pow`; domain matrix is key.

### `sources/base-system/glibc/math/s_rootn_template.c`
- **Purpose:** Integer-root `rootn(x,y)` with full special-case handling.
- **Important symbols/config:** `y==0` domain error; negative-even root invalid; huge `|y|` shortcut; otherwise split `1/y` into `qhi+qlo` with `fma`.
- **Deps/integration:** uses `__ieee754_pow`, `math_narrow_eval`, errno.
- **Risks/study notes:** Sign/parity handling and reciprocal splitting affect correctness.

### `sources/base-system/glibc/math/s_rsqrt_template.c`
- **Purpose:** Reciprocal square root `1/sqrt(x)` with errno policy.
- **Important symbols/config:** sets `EDOM` for `x<0`, `ERANGE` for `x==0`.
- **Deps/integration:** thin wrapper around `M_SQRT`.
- **Risks/study notes:** Simple, but relies on `sqrt` for NaN/Inf propagation.

### `sources/base-system/glibc/math/s_significand_template.c`
- **Purpose:** BSD-style `significand(x)` = `scalb(x,-ilogb(x))`.
- **Important symbols/config:** call to `__ieee754_scalb` and `__ilogb`; alias macros intentionally disabled for `_FloatN`.
- **Deps/integration:** nonstandard extension; integrates as legacy API.
- **Risks/study notes:** Explicitly avoids wide alias exposure to newer float types.

### `sources/base-system/glibc/math/s_sinpi_template.c`
- **Purpose:** Computes `sin(pi*x)` with specialized reduction and exact-zero sign behavior.
- **Important symbols/config:** tiny-x linearization with underflow check; reduction mod 2; exact cases at integers.
- **Deps/integration:** internal `__sin`/`__cos`, `round`.
- **Risks/study notes:** Signed zero at integer points and quadrant mapping are central.

### `sources/base-system/glibc/math/s_tanpi_template.c`
- **Purpose:** Computes `tan(pi*x)` with correct poles/sign zeros and range handling.
- **Important symbols/config:** explicit branches for integer/half-integer cases; sets `ERANGE` at poles.
- **Deps/integration:** uses reduced argument then `__tan` or reciprocal form.
- **Risks/study notes:** Exact comparisons at `0, 0.5, 1` are critical for conformance.

### `sources/base-system/glibc/math/setfpucw.c`
- **Purpose:** Sets FPU control word while preserving reserved bits.
- **Important symbols/config:** `_FPU_GETCW`, `_FPU_SETCW`, `_FPU_RESERVED`.
- **Deps/integration:** architecture FPU control interface.
- **Risks/study notes:** Low-level ABI-sensitive behavior; reserved-bit masking prevents undefined settings.

### `sources/base-system/glibc/math/t_sincosl.c`
- **Purpose:** Empty placeholder unless long-double kernel sincos needs it.
- **Important symbols/config:** comment-only.
- **Deps/integration:** build-system hook/stub.
- **Risks/study notes:** Intentionally inert.

### `sources/base-system/glibc/math/test-arg-double.h`
- **Purpose:** Type-parameter header for narrowing tests with `double` argument type.
- **Important symbols/config:** defines `ARG_FUNC`, `ARG_FLOAT`, `ARG_PREFIX`, `FUNC_NARROW_SUFFIX`.
- **Deps/integration:** included by generic test templates.
- **Risks/study notes:** Macro consistency drives generated test symbol names.

### `sources/base-system/glibc/math/test-arg-float128.h`
- **Purpose:** Argument config for `_Float128` narrowing tests.
- **Important symbols/config:** `ARG_LIT(__f128)`, `ARG_TYPE_STR` conditional on ABI equality with long double.
- **Deps/integration:** depends on `bits/floatn.h`.
- **Risks/study notes:** ABI-dependent naming/expectations (ldouble vs float128) are explicit.

### `sources/base-system/glibc/math/test-arg-float32x.h`
- **Purpose:** Argument config for `_Float32x` tests.
- **Important symbols/config:** `ARG_FUNC(function##f32x)`, `ARG_TYPE_STR "double"`.
- **Deps/integration:** TS 18661 type plumbing.
- **Risks/study notes:** assumes `_Float32x` test expectations match double precision class.

### `sources/base-system/glibc/math/test-arg-float64.h`
- **Purpose:** Argument config for `_Float64` tests.
- **Important symbols/config:** suffix `f64`, type string `"double"`.
- **Deps/integration:** floatn headers.
- **Risks/study notes:** mostly mechanical macro mapping.

### `sources/base-system/glibc/math/test-arg-float64x.h`
- **Purpose:** Argument config for `_Float64x`.
- **Important symbols/config:** `ARG_TYPE_STR` switches between `ldouble`/`float128` based on mantissa.
- **Deps/integration:** ABI-sensitive test metadata.
- **Risks/study notes:** correct type labeling matters for expected-ULP tables/logging.

### `sources/base-system/glibc/math/test-arg-ldouble.h`
- **Purpose:** Argument config for `long double`.
- **Important symbols/config:** `ARG_LIT(x##L)`, type string conditional on mantissa equality with double.
- **Deps/integration:** generic narrowing tests.
- **Risks/study notes:** architecture-dependent long-double model accounted for.

### `sources/base-system/glibc/math/test-ceil-except-2.c`
- **Purpose:** Ensures `ceil*` calls do not disable `FE_INEXACT` traps.
- **Important symbols/config:** macro-generated tests for float/double/ldouble; checks `fegetexcept()==FE_INEXACT`.
- **Deps/integration:** fenv trap support and support test driver.
- **Risks/study notes:** trap support may be unavailable -> returns 77.

### `sources/base-system/glibc/math/test-double-static.h`
- **Purpose:** Static test include shim for double tests.
- **Important symbols/config:** includes `test-double.h`.
- **Deps/integration:** build variant convenience.
- **Risks/study notes:** none beyond include wiring.

### `sources/base-system/glibc/math/test-double-vlen2.h`
- **Purpose:** Configures vector math tests for double with vector length 2.
- **Important symbols/config:** `VEC_SUFF _vlen2`, `VEC_LEN 2`.
- **Deps/integration:** works with `test-math-vector.h`.
- **Risks/study notes:** vector ABI/backend must match wrapper expectations.

### `sources/base-system/glibc/math/test-double-vlen4.h`
- **Purpose:** Same as above for vector length 4.
- **Important symbols/config:** `_vlen4`, `VEC_LEN 4`.
- **Deps/integration:** vector wrapper macros.
- **Risks/study notes:** same.

### `sources/base-system/glibc/math/test-double-vlen8.h`
- **Purpose:** Same as above for vector length 8.
- **Important symbols/config:** `_vlen8`, `VEC_LEN 8`.
- **Deps/integration:** vector test framework.
- **Risks/study notes:** same.

### `sources/base-system/glibc/math/test-double.h`
- **Purpose:** Core macro type map for double scalar/vector test templates.
- **Important symbols/config:** `FUNC`, `FLOAT`, `CFLOAT`, `ULP_IDX ULP_DBL`, string/NaN macros.
- **Deps/integration:** foundational include for many tests.
- **Risks/study notes:** any macro drift cascades across broad test suite.

### `sources/base-system/glibc/math/test-fe-snans-always-signal.c`
- **Purpose:** Compile-time contract test for `FE_SNANS_ALWAYS_SIGNAL`.
- **Important symbols/config:** preprocessor `#error` checks against `FE_INVALID` availability.
- **Deps/integration:** no runtime logic beyond trivial `do_test`.
- **Risks/study notes:** catches header-definition inconsistencies early.

### `sources/base-system/glibc/math/test-femode-traps.c`
- **Purpose:** Tests `femode_t` save/restore with enabled exception traps.
- **Important symbols/config:** `fegetmode/fesetmode`, `feenableexcept/fedisableexcept`, parameterized cross-product of exception sets.
- **Deps/integration:** uses `math-tests.h` capability macros.
- **Risks/study notes:** architecture variability heavily handled via “cannot test” branches.

### `sources/base-system/glibc/math/test-femode.c`
- **Purpose:** Tests `femode_t` save/restore for rounding mode + exception flags interaction.
- **Important symbols/config:** verifies rounding restored, flags intentionally preserved across `fesetmode`.
- **Deps/integration:** cross-product framework over rounding modes/exceptions.
- **Risks/study notes:** very broad combinatorics; sensitive to partial platform support.

### `sources/base-system/glibc/math/test-fenv-clear-main.c`
- **Purpose:** Regression test (bug 19181): `fesetenv(FE_DFL_ENV/FE_NOMASK_ENV)` clears exceptions.
- **Important symbols/config:** raises exceptions through both APIs and arithmetic on float/long double.
- **Deps/integration:** reused via wrapper file(s) with environment-check macro.
- **Risks/study notes:** multi-FPU architectures motivated dual-raising strategy.

### `sources/base-system/glibc/math/test-fenv-clear.c`
- **Purpose:** Concrete harness enabling `test-fenv-clear-main.c` without extra gating.
- **Important symbols/config:** defines `CHECK_CAN_TEST` as no-op.
- **Deps/integration:** include-based test composition pattern.
- **Risks/study notes:** trivial adapter.

### `sources/base-system/glibc/math/test-fenv-preserve.c`
- **Purpose:** Regression test (bug 16198): `fegetenv` preserves exception mask.
- **Important symbols/config:** enable `FE_INVALID`, snapshot env, verify `fegetexcept`.
- **Deps/integration:** uses trap-enable APIs conditionally.
- **Risks/study notes:** skips when exceptions unsupported.

### `sources/base-system/glibc/math/test-fenv-return.c`
- **Purpose:** Tests return values and effects for `feenableexcept`, `fesetenv(FE_NOMASK_ENV)`, `feupdateenv(FE_NOMASK_ENV)`.
- **Important symbols/config:** checks behavior under `EXCEPTION_ENABLE_SUPPORTED`.
- **Deps/integration:** validates both API return and resulting mask state.
- **Risks/study notes:** compatibility path where support is absent must not false-fail.

### `sources/base-system/glibc/math/test-fenv-tls.c`
- **Purpose:** Verifies floating-point environment is thread-local.
- **Important symbols/config:** parallel thread + main thread loops for rounding, exception flags, trap masks.
- **Deps/integration:** pthread-based stress style test.
- **Risks/study notes:** includes likely typo guards (`#ifdef UNDERFLOW` instead of `FE_UNDERFLOW`) worth scrutiny.

### `sources/base-system/glibc/math/test-fenv.c`
- **Purpose:** Large comprehensive C99 fenv conformance/regression test suite.
- **Important symbols/config:** exception map constants, fork-based SIGFPE tests, `fe*env`, `feenable/fedisableexcept`, `feholdexcept`, `feupdateenv`.
- **Deps/integration:** central integration test using `math-tests.h` capability probes and support driver.
- **Risks/study notes:** highest complexity; platform-specific exception/trap semantics dominate fragility.

### `sources/base-system/glibc/math/test-fesetexcept-traps.c`
- **Purpose:** Ensures `fesetexcept` doesn’t spuriously trap when traps are enabled, or fails where required.
- **Important symbols/config:** `EXCEPTION_SET_FORCES_TRAP` contract, mask-preservation check.
- **Deps/integration:** uses barrier/forced FP ops after call for delayed-trap CPUs.
- **Risks/study notes:** architecture behavior split is explicitly encoded.

### `sources/base-system/glibc/math/test-fesetexcept.c`
- **Purpose:** Functional tests for `fesetexcept` across exception masks.
- **Important symbols/config:** validates exact raised flags and interactions with already-raised sets.
- **Deps/integration:** relies on `EXCEPTION_TESTS(float)` to interpret unsupported cases.
- **Risks/study notes:** good matrix coverage for idempotence/merge behavior.

### `sources/base-system/glibc/math/test-fetestexceptflag.c`
- **Purpose:** Tests `fetestexceptflag` correctness for saved exception flags.
- **Important symbols/config:** `test_one(exc_test, exc_set, exc_save)` matrix.
- **Deps/integration:** paired with `fegetexceptflag`/`fesetexcept`.
- **Risks/study notes:** verifies partial-mask and full-mask read semantics.

### `sources/base-system/glibc/math/test-fexcept-traps.c`
- **Purpose:** Trap-enabled behavior test for `fegetexceptflag`/`fesetexceptflag`.
- **Important symbols/config:** saves flags with traps off, restores with traps on, checks mask unchanged.
- **Deps/integration:** architecture contract via `EXCEPTION_SET_FORCES_TRAP`.
- **Risks/study notes:** delayed trap CPUs handled by post-call FP operations.

### `sources/base-system/glibc/math/test-fexcept.c`
- **Purpose:** Functional matrix tests for `fegetexceptflag` and `fesetexceptflag`.
- **Important symbols/config:** helper `feraiseexcept_exact` avoids incidental inexact; extensive `test_set` combinations.
- **Deps/integration:** relies on full fenv exception machinery.
- **Risks/study notes:** one of the more exhaustive state-transition tests in this group.

### `sources/base-system/glibc/math/test-float-static.h`
- **Purpose:** Static include shim for float test config.
- **Important symbols/config:** includes `test-float.h`.
- **Deps/integration:** build-system convenience.
- **Risks/study notes:** none.

### `sources/base-system/glibc/math/test-float-vlen16.h`
- **Purpose:** Vector-test config for float length 16.
- **Important symbols/config:** `VEC_SUFF _vlen16`, `VEC_LEN 16`.
- **Deps/integration:** vector wrapper tests.
- **Risks/study notes:** backend vector ABI support required.

### `sources/base-system/glibc/math/test-float-vlen4.h`
- **Purpose:** Vector-test config for float length 4.
- **Important symbols/config:** `_vlen4`, `VEC_LEN 4`.
- **Deps/integration:** same framework.
- **Risks/study notes:** same.

### `sources/base-system/glibc/math/test-float-vlen8.h`
- **Purpose:** Vector-test config for float length 8.
- **Important symbols/config:** `_vlen8`, `VEC_LEN 8`.
- **Deps/integration:** same framework.
- **Risks/study notes:** same.

### `sources/base-system/glibc/math/test-float.h`
- **Purpose:** Core macro mapping for float tests.
- **Important symbols/config:** function suffix `f`, type/ULP/literal/formatter/NaN macros.
- **Deps/integration:** widely included by test templates.
- **Risks/study notes:** foundational; macro mismatch propagates broadly.

### `sources/base-system/glibc/math/test-float128-static.h`
- **Purpose:** Static shim include for `_Float128` tests.
- **Important symbols/config:** includes `test-float128.h`.
- **Deps/integration:** build variant helper.
- **Risks/study notes:** none.

### `sources/base-system/glibc/math/test-float128.h`
- **Purpose:** Macro/type config for `_Float128` tests.
- **Important symbols/config:** `CFLOAT __CFLOAT128`, ABI-dependent `TYPE_STR/ULP_IDX`, `strfromf128`.
- **Deps/integration:** includes floatn compatibility and test floatn base.
- **Risks/study notes:** must track compiler/ABI support for `_Float128`.

### `sources/base-system/glibc/math/test-float32-static.h`
- **Purpose:** Static shim for `_Float32` tests.
- **Important symbols/config:** includes `test-float32.h`.
- **Deps/integration:** build helper.
- **Risks/study notes:** none.

### `sources/base-system/glibc/math/test-float32.h`
- **Purpose:** Macro/type config for `_Float32` tests.
- **Important symbols/config:** `_Float32` function suffix `f32`, `ULP_IDX ULP_FLT`.
- **Deps/integration:** floatn test infra.
- **Risks/study notes:** compiler support gating via included headers.

### `sources/base-system/glibc/math/test-float32x-static.h`
- **Purpose:** Static shim for `_Float32x`.
- **Important symbols/config:** includes `test-float32x.h`.
- **Deps/integration:** build helper.
- **Risks/study notes:** none.

### `sources/base-system/glibc/math/test-float32x.h`
- **Purpose:** Macro/type config for `_Float32x` tests.
- **Important symbols/config:** `TYPE_STR "double"`, `ULP_IDX ULP_DBL`, suffix `f32x`.
- **Deps/integration:** floatn framework.
- **Risks/study notes:** precision-class assumptions should match target ABI.

### `sources/base-system/glibc/math/test-float64-static.h`
- **Purpose:** Static shim for `_Float64`.
- **Important symbols/config:** includes `test-float64.h`.
- **Deps/integration:** build helper.
- **Risks/study notes:** none.

### `sources/base-system/glibc/math/test-float64.h`
- **Purpose:** Macro/type config for `_Float64` tests.
- **Important symbols/config:** suffix `f64`, ULP index double.
- **Deps/integration:** floatn test base.
- **Risks/study notes:** mostly mechanical.

### `sources/base-system/glibc/math/test-float64x-static.h`
- **Purpose:** Static shim for `_Float64x`.
- **Important symbols/config:** includes `test-float64x.h`.
- **Deps/integration:** build helper.
- **Risks/study notes:** none.

### `sources/base-system/glibc/math/test-float64x.h`
- **Purpose:** Macro/type config for `_Float64x` tests with ABI-dependent type labeling.
- **Important symbols/config:** `TYPE_STR/ULP_IDX` conditional on mantissa vs `LDBL`.
- **Deps/integration:** floatn framework.
- **Risks/study notes:** important for platforms where `_Float64x` maps to distinct precision.

### `sources/base-system/glibc/math/test-floor-except-2.c`
- **Purpose:** Mirror of ceil trap-preservation test for `floor*`.
- **Important symbols/config:** generated tests per float type; verifies `FE_INEXACT` trap remains enabled.
- **Deps/integration:** fenv trap APIs + support driver.
- **Risks/study notes:** returns 77 when trap-enabling unsupported.

### `sources/base-system/glibc/math/test-flt-eval-method.c`
- **Purpose:** Compile-time validation that typedefs like `float_t` match `FLT_EVAL_METHOD`.
- **Important symbols/config:** exhaustive preprocessor branches for standard and TS 18661 extended method values.
- **Deps/integration:** heavy on `<float.h>/<math.h>` type contracts.
- **Risks/study notes:** catches ABI/compiler header mismatches early.

### `sources/base-system/glibc/math/test-fp-ilogb-constants.c`
- **Purpose:** Compile-time checks for `FP_ILOGB0` and `FP_ILOGBNAN` constraints.
- **Important symbols/config:** `#error` checks against `INT_MIN/INT_MAX` rules.
- **Deps/integration:** standards conformance for math constants.
- **Risks/study notes:** no runtime path; header contract only.

### `sources/base-system/glibc/math/test-fp-llogb-constants.c`
- **Purpose:** Compile-time checks for `FP_LLOGB*` constants and consistency with `FP_ILOGB*`.
- **Important symbols/config:** validates sign/value constraints and cross-constant alignment.
- **Deps/integration:** standards conformance guardrail.
- **Risks/study notes:** catches subtle macro inconsistencies.

### `sources/base-system/glibc/math/test-fpucw-ieee-static.c`
- **Purpose:** Static test wrapper include for IEEE-control-word variant.
- **Important symbols/config:** includes `test-fpucw-ieee.c`.
- **Deps/integration:** build configuration helper.
- **Risks/study notes:** none.

### `sources/base-system/glibc/math/test-fpucw-ieee.c`
- **Purpose:** Tests startup FPU control word when overriding `__fpu_control` with `_FPU_IEEE`.
- **Important symbols/config:** defines `FPU_CONTROL` and preempts library symbol.
- **Deps/integration:** reuses `test-fpucw.c`.
- **Risks/study notes:** architecture-dependent (`_FPU_IEEE` availability).

### `sources/base-system/glibc/math/test-fpucw-static.c`
- **Purpose:** Static wrapper include for default FPU control word test.
- **Important symbols/config:** includes `test-fpucw.c`.
- **Deps/integration:** build variant helper.
- **Risks/study notes:** none.

### `sources/base-system/glibc/math/test-fpucw.c`
- **Purpose:** Verifies runtime FPU control word matches expected default.
- **Important symbols/config:** `_FPU_GETCW`, `_FPU_RESERVED`, compares against `FPU_CONTROL`.
- **Deps/integration:** low-level fpu_control interface.
- **Risks/study notes:** only applicable where `_FPU_GETCW` exists.

### `sources/base-system/glibc/math/test-ibm128-static.h`
- **Purpose:** Static shim for IBM long-double test config.
- **Important symbols/config:** includes `test-ibm128.h`.
- **Deps/integration:** build helper.
- **Risks/study notes:** none.

### `sources/base-system/glibc/math/test-ibm128.h`
- **Purpose:** Selects long-double test config for IBM128 format.
- **Important symbols/config:** includes `test-ldouble.h`.
- **Deps/integration:** specialization point for architecture format.
- **Risks/study notes:** minimal indirection.

### `sources/base-system/glibc/math/test-iseqsig-excess-precision.c`
- **Purpose:** Ensures `iseqsig` preserves excess precision/range semantics under various `FLT_EVAL_METHOD` cases.
- **Important symbols/config:** compares values differing only beyond nominal type precision/range.
- **Deps/integration:** validates interaction between macro-based `iseqsig` and evaluation format.
- **Risks/study notes:** crucial for x87/extended-eval targets.

### `sources/base-system/glibc/math/test-iszero-excess-precision.c`
- **Purpose:** Tests `iszero` removes excess precision properly near subnormal boundaries.
- **Important symbols/config:** `TEST(TYPE, TRUE_MIN)` macro on float/double/ldouble.
- **Deps/integration:** checks generic math macro behavior.
- **Risks/study notes:** catches evaluation-width bugs in zero classification.

### `sources/base-system/glibc/math/test-ldouble-static.h`
- **Purpose:** Static shim include for long-double tests.
- **Important symbols/config:** includes `test-ldouble.h`.
- **Deps/integration:** build helper.
- **Risks/study notes:** none.

### `sources/base-system/glibc/math/test-ldouble.h`
- **Purpose:** Core macro mapping for long-double tests with ABI-aware type labeling.
- **Important symbols/config:** conditional `TYPE_STR/ULP_IDX` for double, float128-redirection, or true long double.
- **Deps/integration:** foundational for ldouble test generation.
- **Risks/study notes:** ABI redirection handling is key on mixed long-double platforms.

### `sources/base-system/glibc/math/test-math-cxx11.cc`
- **Purpose:** Verifies C11/C99 math identifiers are visible in C++11 without `_GNU_SOURCE`.
- **Important symbols/config:** exhaustive symbol reference list; checks `_GNU_SOURCE` unset.
- **Deps/integration:** header API compatibility regression (BZ #21326).
- **Risks/study notes:** compile/link availability test more than numeric behavior.

### `sources/base-system/glibc/math/test-math-errno.h`
- **Purpose:** Enables errno checks in generic math test templates.
- **Important symbols/config:** `#define TEST_ERRNO 1`.
- **Deps/integration:** included by test generators.
- **Risks/study notes:** simple feature flag.

### `sources/base-system/glibc/math/test-math-exceptions.h`
- **Purpose:** Enables exception-flag checks in generic math tests.
- **Important symbols/config:** `#define TEST_EXCEPTIONS 1`.
- **Deps/integration:** template config.
- **Risks/study notes:** simple flag.

### `sources/base-system/glibc/math/test-math-floatn.h`
- **Purpose:** Common setup for TS 18661 floatN tests.
- **Important symbols/config:** `TEST_FLOATN 1`, requests IEC 60559 types ext.
- **Deps/integration:** shared include for floatN type-specific headers.
- **Risks/study notes:** must be included before headers relying on extension typedefs.

### `sources/base-system/glibc/math/test-math-iscanonical.cc`
- **Purpose:** C++ availability sanity test for `iscanonical`.
- **Important symbols/config:** templated `check_type<T>()`; counts errors if call result unexpected.
- **Deps/integration:** C++ header exposure verification.
- **Risks/study notes:** minimal functional depth; mostly compile/interface check.

### `sources/base-system/glibc/math/test-math-iseqsig.cc`
- **Purpose:** C++ test for `iseqsig` across many type combinations including floatN.
- **Important symbols/config:** `CHECK` helper, template matrix, manual `_Float128` NaN construction.
- **Deps/integration:** validates overload/macro behavior and NaN handling in C++ mode.
- **Risks/study notes:** broad type matrix; useful for detecting C++ interoperability regressions.

### `sources/base-system/glibc/math/test-math-isinff.cc`
- **Purpose:** Regression test (bug 19439) for C++ visibility/callability of `isinff/isinfl/isnanf/isnanl`.
- **Important symbols/config:** direct calls with finite/inf/nan values.
- **Deps/integration:** header API test.
- **Risks/study notes:** compile-time namespace/macro issues are primary failure mode.

### `sources/base-system/glibc/math/test-math-issignaling.cc`
- **Purpose:** C++ correctness test for `issignaling`.
- **Important symbols/config:** templated checks over finite/inf/qNaN/sNaN; manual `_Float128` signaling NaN bits.
- **Deps/integration:** relies on limits and ieee754 float128 structures.
- **Risks/study notes:** signaling-NaN representation differences are architecture-sensitive.

### `sources/base-system/glibc/math/test-math-iszero.cc`
- **Purpose:** C++ correctness test for `iszero`.
- **Important symbols/config:** extensive template checks over zeros, normals, infinities, NaNs, denormals; manual `_Float128` cases.
- **Deps/integration:** tests C++ API correctness and classification semantics.
- **Risks/study notes:** denormal behavior (`has_denorm`) handled explicitly.

### `sources/base-system/glibc/math/test-math-narrow.h`
- **Purpose:** Macro framework for narrowing-function test naming and mode flags.
- **Important symbols/config:** `FUNC_TEST` concatenation with `FUNC_NARROW_PREFIX/SUFFIX`, `TEST_NARROW 1`.
- **Deps/integration:** consumed by generic math test generators.
- **Risks/study notes:** macro concatenation correctness is critical.

### `sources/base-system/glibc/math/test-math-scalar.h`
- **Purpose:** Macro framework for scalar (non-narrowing) function tests.
- **Important symbols/config:** `FUNC_TEST(function) FUNC(function)`, `TEST_NARROW 0`.
- **Deps/integration:** generic test templates.
- **Risks/study notes:** minimal.

### `sources/base-system/glibc/math/test-math-vector.h`
- **Purpose:** Shared vector-test wrappers and controls.
- **Important symbols/config:** `TEST_MATHVEC=1`, wrapper macros (`VECTOR_WRAPPER*`), vector init/check loops.
- **Deps/integration:** bridges scalar test harness to architecture vector entry points.
- **Risks/study notes:** assumes lane-wise identical results; wrappers detect divergence.

### `sources/base-system/glibc/math/test-matherr-2.c`
- **Purpose:** Compatibility test where binary defines own `_LIB_VERSION` and expects old `matherr` symbol behavior.
- **Important symbols/config:** `compat_symbol_reference` guarded by `TEST_COMPAT`, `_LIB_VERSION=_SVID_`.
- **Deps/integration:** old libm compatibility path validation.
- **Risks/study notes:** versioned-symbol availability dependent; returns 77 when not applicable.

### `sources/base-system/glibc/math/test-matherr-3.c`
- **Purpose:** Ensures `matherr` is not used for new binaries.
- **Important symbols/config:** local `matherr` sets failure if invoked; calls `acos(2.0)`.
- **Deps/integration:** verifies modern behavior drops old hook.
- **Risks/study notes:** regression guard against accidental compat leakage.

### `sources/base-system/glibc/math/test-matherr.c`
- **Purpose:** Compatibility test where binary mutates library `_LIB_VERSION` and expects `matherr` hook.
- **Important symbols/config:** symbol references to GLIBC_2.0 compat `matherr/_LIB_VERSION`.
- **Deps/integration:** exercises legacy SVID error handling path.
- **Risks/study notes:** strong dependence on symbol versioning behavior.

### `sources/base-system/glibc/math/test-misc.c`
- **Purpose:** Large miscellaneous regression suite for classification, nextafter/nexttoward behavior, rounding, exceptions, edge arithmetic.
- **Important symbols/config:** extensive checks across float/double/ldouble, unions for bitwise checks, fenv exception assertions, platform-conditional blocks.
- **Deps/integration:** broad integration test touching many libm/fenv primitives.
- **Risks/study notes:** very architecture-sensitive; includes deep corner-case invariants and historical bug traps.

### `sources/base-system/glibc/math/test-nan-const.c`
- **Purpose:** Regression (bug 23277): ensure `nan*` functions are not treated as `const` by compiler.
- **Important symbols/config:** mutate payload string between calls; compare bit patterns.
- **Deps/integration:** tests compiler+header attributes indirectly.
- **Risks/study notes:** catches mis-annotation that would enable wrong CSE.

### `sources/base-system/glibc/math/test-nan-overflow.c`
- **Purpose:** Regression (bug 16962): ensure huge payload strings for `nan*` do not cause stack overflow.
- **Important symbols/config:** reduces stack limit, allocates large heap string, calls `nanf/nan/nanl`.
- **Deps/integration:** runtime robustness test for parser implementation.
- **Risks/study notes:** depends on `setrlimit`/resource behavior; can be environment-sensitive.

### `sources/base-system/glibc/math/test-nan-payload.c`
- **Purpose:** Regression (bug 16961): verifies payload parsing/propagation for `nan*` and `strto*` forms across float families.
- **Important symbols/config:** macro-generated checks for NaN-ness, payload extraction (`getpayload*`), errno preservation, bitwise equality/difference.
- **Deps/integration:** wide type coverage including floatN/x variants and IEC 60559 extensions.
- **Risks/study notes:** one of the key correctness suites for NaN payload semantics; some formats excluded from memcmp-equality assumptions.

### `sources/base-system/glibc/math/test-narrow-macros.c`
- **Purpose:** Compile-time test that narrowing-function declarations are robust against hostile user macros.
- **Important symbols/config:** defines many token-fragment macros (`f`, `d`, `add`, etc.) before including `<math.h>`.
- **Deps/integration:** protects header macro hygiene in generated declarations.
- **Risks/study notes:** catches accidental macro expansion in token concatenation paths.

