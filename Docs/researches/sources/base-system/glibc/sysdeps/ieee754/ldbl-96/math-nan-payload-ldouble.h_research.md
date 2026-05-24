# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-96/math-nan-payload-ldouble.h

Source group: `group-002753-467715922b13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/Makeconfig`
- **Purpose:** Enables ldbl-96-specific build behavior early in make processing.
- **Key symbol/config:** `float96-fcts = yes`.
- **Integration:** Consumed by sysdeps make logic to select 96-bit long-double math paths.
- **Risk/study note:** Small flag, high impact; changing it can silently redirect many implementations.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/Makefile`
- **Purpose:** Subdir build/test rules and per-file compiler flags for ldbl-96 math/stdio pieces.
- **Key symbols/config:** Adds tests (`test-canonical-ldbl-96`, `test-totalorderl-ldbl-96`, etc.); extensive `CFLAGS-*.c += -fno-builtin-*f64x`.
- **Dependencies:** Ties into `math` and `stdio-common` subdirs; `fmt-xscanf-real-convs += ldouble`.
- **Integration/risk:** Preventing builtin folding is critical so libm entrypoints are actually tested/linked; wrong flags can hide ABI/semantic bugs.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/e_acoshl.c`
- **Purpose:** IEEE core `acoshl` kernel for 80-bit extended precision.
- **Key symbols:** `__ieee754_acoshl`, constants `one`, `ln2`, bit tests via `GET_LDOUBLE_WORDS`.
- **Dependencies:** Uses `__ieee754_logl`, `__log1pl`, `sqrtl`; exports alias via `libm_alias_finite`.
- **Risk/study note:** Branch thresholds (`x<1`, huge x, near 1) are numerically sensitive and exception behavior-critical.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/e_asinl.c`
- **Purpose:** IEEE `asinl` with piecewise rational approximations and high-accuracy range handling.
- **Key symbols:** `__ieee754_asinl`; polynomial sets `pS*`, `qS*`; constants `pio2_hi/lo`, `pio4_hi`.
- **Dependencies:** `sqrtl`, `fabsl`, underflow helpers, bit macros.
- **Integration/risk:** Precision near `|x|≈1` depends on split constants and `f+c` correction; regression risk is ulp spikes.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/e_atanhl.c`
- **Purpose:** IEEE `atanhl` kernel with sign reduction and log1p-based formulas.
- **Key symbols:** `__ieee754_atanhl`, constants `one`, `huge`, `zero`.
- **Dependencies:** `__log1pl`, `SET_LDOUBLE_EXP`, underflow/force-eval helpers.
- **Risk/study note:** Domain handling (`|x|>1`, `|x|=1`) and tiny-input exception semantics are primary correctness points.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/e_coshl.c`
- **Purpose:** IEEE `coshl` implementation across small/medium/large magnitude regions.
- **Key symbols:** `__ieee754_coshl`, constants `one`, `half`, `huge`.
- **Dependencies:** `__expm1l`, `__ieee754_expl`, `sqrtl`, bit extraction.
- **Risk/study note:** Overflow-threshold path (`exp(x/2)*exp(x/2)`) avoids premature overflow; boundary constants must stay exact.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/e_gammal_r.c`
- **Purpose:** ISO C `gammal_r` core with sign output and wide-range handling.
- **Key symbols:** `__ieee754_gammal_r`, helper `gammal_positive`, `gamma_coeff[]`.
- **Dependencies:** `__ieee754_lgammal_r`, `__gamma_productl`, `__scalbnl`, trig/log/exp helpers, fenv rounding guard.
- **Integration/risk:** Complex overflow/underflow/sign reflection logic; high sensitivity to round mode and cancellation.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/e_hypotl.c`
- **Purpose:** Robust `hypotl` based on Borges-style corrected kernel.
- **Key symbols:** `__ieee754_hypotl`, inline `kernel`, scale constants (`SCALE`, `LARGE_VAL`, `TINY_VAL`, `EPS`).
- **Dependencies:** `sqrtl`, `isfinite/isinf/issignaling`, underflow check helper.
- **Risk/study note:** Scaling and “widely varying operands” fast returns are key to avoiding spurious overflow/underflow and wrong rounding.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/e_j0l.c`
- **Purpose:** Bessel `j0l` and `y0l` with rational and asymptotic approximations.
- **Key symbols:** `__ieee754_j0l`, `__ieee754_y0l`, helpers `pzero`, `qzero`, many coefficient tables.
- **Dependencies:** `__sincosl`, `__cosl`, `sqrtl`, `__ieee754_logl`.
- **Integration/risk:** Multi-interval coefficient dispatch and cancellation-avoidance identities are numerically delicate.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/e_j1l.c`
- **Purpose:** Bessel `j1l` and `y1l` implementations for long double.
- **Key symbols:** `__ieee754_j1l`, `__ieee754_y1l`, helpers `pone`, `qone`, large coefficient sets.
- **Dependencies:** `__sincosl`, `__cosl`, `sqrtl`, `__ieee754_logl`, errno for range cases.
- **Risk/study note:** Tiny-input underflow/ERANGE behavior and large-argument asymptotics are key review points.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/e_jnl.c`
- **Purpose:** General-order Bessel `jnl/ynl` with forward/backward recurrence and asymptotics.
- **Key symbols:** `__ieee754_jnl`, `__ieee754_ynl`, continued-fraction/backward-recursion logic.
- **Dependencies:** `j0l/j1l/y0l/y1l`, `__sincosl`, fenv round-mode guard, underflow helpers, errno.
- **Integration/risk:** Numerically hardest area: recurrence stability, scaling, sign handling for negative orders, ERANGE behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/e_lgammal_r.c`
- **Purpose:** Reentrant `lgammal_r` main implementation with sign output.
- **Key symbols:** `__ieee754_lgammal_r`, local `sin_pi`, large rational/Stirling coefficient blocks.
- **Dependencies:** `__lgamma_negl`, `__ieee754_logl`, `__sinl/__cosl`, bit macros, diag pragmas.
- **Risk/study note:** Heavy piecewise logic; negative-argument reflection and polynomial interval switches are easy regression targets.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/e_rem_pio2l.c`
- **Purpose:** High-precision argument reduction `x -> y0+y1` modulo `pi/2`.
- **Key symbols:** `__ieee754_rem_pio2l`, giant `two_over_pi[]` table.
- **Dependencies:** `__kernel_rem_pio2`, ldbl bit layout macros.
- **Integration/risk:** Core dependency for trig; pseudo/unnormal handling prevents corruption; reduction accuracy drives sin/cos/tan correctness.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/e_sinhl.c`
- **Purpose:** IEEE `sinhl` kernel with range-split exponential formulas.
- **Key symbols:** `__ieee754_sinhl`, constants `one`, `shuge`.
- **Dependencies:** `__expm1l`, `__ieee754_expl`, underflow helper.
- **Risk/study note:** Overflow threshold logic and sign-propagation must match IEEE/errno expectations.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/gamma_productl.c`
- **Purpose:** Computes product `x...(x+n-1)` with explicit relative-error accumulator.
- **Key symbols:** `__gamma_productl`.
- **Dependencies:** `mul_splitl`, fenv round-to-nearest guard.
- **Integration/risk:** Used by gamma/ lgamma paths; error model assumes `x_eps/x` small (documented precondition).

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/k_cosl.c`
- **Purpose:** Kernel cosine on reduced interval (`[-pi/4, pi/4]` input + tail).
- **Key symbols:** `__kernel_cosl`, polynomial constants, table indexing into `__sincosl_table`.
- **Dependencies:** `k_sinl`-shared table concept, `signbit`, ldbl math helpers.
- **Risk/study note:** Split-argument (`h+l`) table path and tiny-argument inexact generation are critical for ulp behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/k_sinl.c`
- **Purpose:** Kernel sine on reduced interval with optional tail correction.
- **Key symbols:** `__kernel_sinl(x,y,iy)`, polynomial coefficients and table interpolation.
- **Dependencies:** `__sincosl_table`, underflow helper.
- **Integration/risk:** `iy` tail handling interacts with argument reduction precision; bugs propagate to all trig frontends.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/k_tanl.c`
- **Purpose:** Kernel tangent on `[-pi/4,pi/4]`, supports tan and `-1/tan`.
- **Key symbols:** `__kernel_tanl`, coefficients `T*`, `U*`, constants `pio4hi/lo`.
- **Dependencies:** underflow helpers, fabs/signbit, diag pragmas.
- **Risk/study note:** Near `pi/4` transform and reciprocal path (`iy=-1`) are cancellation-sensitive.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/ldbl2mpn.c`
- **Purpose:** Convert ldbl-96 significand/exponent to GMP limb representation.
- **Key symbols:** `__mpn_extract_long_double`.
- **Dependencies:** `ieee754.h` union layout, `gmp-impl.h`, `stdbit` leading-zero ops.
- **Integration/risk:** Parsing denormals/canonical form is critical for decimal conversion internals.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/lgamma_negl.c`
- **Purpose:** Specialized `lgamma` for `-33 < x < -2`, expanding around zeros.
- **Key symbols:** `__lgamma_negl`, zero tables `lgamma_zeros`, polynomial blocks, Stirling coeffs.
- **Dependencies:** `__lgamma_productl`, trig helpers (`__sinl/__cosl`), fenv rounding guard.
- **Risk/study note:** Dense numerics and region indexing; sign and pole handling must be exact.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/lgamma_productl.c`
- **Purpose:** Computes product of `1 + t/(x+i)` terms with compensated error accumulation.
- **Key symbols:** `__lgamma_productl`.
- **Dependencies:** `mul_splitl`.
- **Integration/risk:** Used in negative-lgamma correction terms; assumes small `x_eps` perturbation regime.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/math-nan-payload-ldouble.h`
- **Purpose:** Macro utility to write NaN payload bits for ldbl-96.
- **Key symbols:** `SET_NAN_PAYLOAD(flt, mant)`.
- **Dependencies:** `union ieee854_long_double`.
- **Risk/study note:** Writes mantissa directly; must preserve nonzero payload rule and architecture layout assumptions.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/math_ldbl.h`
- **Purpose:** Canonical bit-manipulation macros for ldbl-96 words/exponent.
- **Key symbols:** `GET_LDOUBLE_WORDS`, `SET_LDOUBLE_WORDS`, `GET/SET_LDOUBLE_EXP`, etc.
- **Dependencies:** Endianness via `__FLOAT_WORD_ORDER`.
- **Integration/risk:** Foundational header used everywhere; any layout mismatch breaks most libm functions.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/mpn2ldbl.c`
- **Purpose:** Build ldbl-96 value from GMP limbs + exponent + sign.
- **Key symbols:** `__mpn_construct_long_double`.
- **Dependencies:** `ieee754.h`, limb-size conditional code.
- **Risk/study note:** Conversion correctness for both 32/64-bit limb builds matters for parsing/formatting exactness.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/nan-pseudo-number.h`
- **Purpose:** Default policy hook for pseudo-number signaling classification.
- **Key symbols:** `is_pseudo_signaling(...)` returns 0.
- **Dependencies:** included by signaling-NaN logic.
- **Integration/risk:** Architecture overrides may differ (comment references x87 behavior); default is conservative.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/printf_fphex.c`
- **Purpose:** ldbl-96 glue for `%a/%A` hexadecimal FP formatting.
- **Key symbols:** `PRINT_FPHEX_LONG_DOUBLE` macro and denorm bias handling.
- **Dependencies:** `stdio-common/printf_fphex.c`, `union ieee854_long_double`.
- **Risk/study note:** Explicit integer bit semantics of x87 80-bit format are central to correct digit/exponent output.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_asinhl.c`
- **Purpose:** Public `asinhl` wrapper-style implementation (non-IEEE-prefixed).
- **Key symbols:** `__asinhl`, constants `ln2`, `huge`; alias `libm_alias_ldouble`.
- **Dependencies:** `__ieee754_logl`, `__log1pl`, `sqrtl`, underflow helper.
- **Risk/study note:** Piecewise formulas mirror acosh-like stability concerns; alias/version linkage matters.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_cbrtl.c`
- **Purpose:** `cbrtl` using range reduction, polynomial seed, and Newton refinement.
- **Key symbols:** `__cbrtl`, factors `CBRT2`, `SQR_CBRT2`, `factor[]`.
- **Dependencies:** `__frexpl`, `__ldexpl`, `fpclassify`.
- **Integration/risk:** Handles Inf/NaN via frexp contract; precision depends on seed + two Newton steps.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_compat_fromfpl.c`
- **Purpose:** Pre-C23 compat entrypoint generator for signed `fromfp` (no inexact mode).
- **Key symbols:** macro config `UNSIGNED 0`, `INEXACT 0`, `FUNC __compat_fromfpl`.
- **Dependencies:** includes `s_compat_fromfpl_main.c`; symbol-version compatibility macros.
- **Risk/study note:** Mostly ABI plumbing; mis-versioning risks symbol conflicts.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_compat_fromfpl_main.c`
- **Purpose:** Core compat conversion routine to integer with width/round-mode semantics.
- **Key symbols:** `FUNC(...)`, `BIAS`, `MANT_DIG`, bit extraction and rounding-flow helpers.
- **Dependencies:** `compat_fromfp.h`, `fromfp_*` helper APIs.
- **Integration/risk:** Width/domain rules and half-bit handling are subtle ABI-visible behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_compat_fromfpxl.c`
- **Purpose:** Compat wrapper variant with `INEXACT 1`.
- **Key symbols:** `FUNC __compat_fromfpxl`, versioned aliases.
- **Dependencies:** shared main include file.
- **Risk/study note:** Same core logic; different API contract around inexact reporting.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_compat_ufromfpl.c`
- **Purpose:** Compat unsigned `ufromfp` wrapper (`INEXACT 0`).
- **Key symbols:** `UNSIGNED 1`, `FUNC __compat_ufromfpl`.
- **Dependencies:** shared compat main + symbol compatibility macros.
- **Risk/study note:** Unsigned domain overflow boundaries are key behavior difference.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_compat_ufromfpxl.c`
- **Purpose:** Compat unsigned + inexact variant wrapper.
- **Key symbols:** `UNSIGNED 1`, `INEXACT 1`, `FUNC __compat_ufromfpxl`.
- **Dependencies:** same shared compat core.
- **Risk/study note:** ABI/version wiring only; functional core unchanged.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_copysignl.c`
- **Purpose:** `copysignl` frontend using compiler builtin.
- **Key symbols:** `__copysignl`.
- **Dependencies:** `__builtin_copysignl`, alias macros.
- **Integration/risk:** Minimal risk; keeps semantics compiler-provided.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_cosl.c`
- **Purpose:** Public `cosl` function with fast path + argument reduction + kernels.
- **Key symbols:** `__cosl`, calls `__kernel_cosl`, `__kernel_sinl`, `__ieee754_rem_pio2l`.
- **Dependencies:** errno handling for `Inf`.
- **Risk/study note:** Correct quadrant switch after reduction is core; domain-error behavior for infinities preserved.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_daddl.c`
- **Purpose:** `f64addf64x` path: add two long doubles, narrow to `double` with round-to-odd.
- **Key symbols:** `__daddl`, `NARROW_ADD_ROUND_TO_ODD`.
- **Dependencies:** `math-narrow.h`, union layout.
- **Risk/study note:** Prevents double-rounding artifacts for new C23-style mixed-precision ops.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_ddivl.c`
- **Purpose:** divide long doubles and narrow to `double`.
- **Key symbols:** `__ddivl`, `NARROW_DIV_ROUND_TO_ODD`.
- **Dependencies:** math-narrow macros.
- **Risk/study note:** Rounding/exception forwarding relies on macro implementation consistency.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_dfmal.c`
- **Purpose:** fused multiply-add long double operands, narrow result to `double`.
- **Key symbols:** `__dfmal`, `NARROW_FMA_ROUND_TO_ODD`.
- **Dependencies:** math-narrow helpers.
- **Risk/study note:** FMA narrowing is especially sensitive to double-rounding hazards.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_dmull.c`
- **Purpose:** multiply long doubles and narrow to `double`.
- **Key symbols:** `__dmull`, `NARROW_MUL_ROUND_TO_ODD`.
- **Dependencies:** math-narrow.
- **Risk/study note:** Macro-driven behavior; check for consistency with sibling add/div/sub implementations.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_dsqrtl.c`
- **Purpose:** sqrt long double then narrow to `double`.
- **Key symbols:** `__dsqrtl`, `NARROW_SQRT_ROUND_TO_ODD`.
- **Dependencies:** math-narrow.
- **Risk/study note:** Must preserve IEEE special-case behavior during narrowing.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_dsubl.c`
- **Purpose:** subtract long doubles and narrow to `double`.
- **Key symbols:** `__dsubl`, `NARROW_SUB_ROUND_TO_ODD`.
- **Dependencies:** math-narrow.
- **Risk/study note:** Same mixed-precision ABI pathway as other `d*` helpers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_erfcl.c`
- **Purpose:** Placeholder marker.
- **Key symbol/config:** File contains only `/* Not required. */`.
- **Integration:** likely superseded by combined `s_erfl.c` implementation containing `erfcl`.
- **Risk/study note:** Keep as intentional stub; accidental removal may affect build expectations.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_erfl.c`
- **Purpose:** Implements both `erfl` and `erfcl` with multi-range rational/asymptotic approximations.
- **Key symbols:** `__erfl`, `__erfcl`, many coefficient arrays (`pp/qq`, `pa/qa`, `ra/rb/rc` etc.).
- **Dependencies:** `__ieee754_expl`, `__ieee754_logl`, underflow helper, errno on underflow range.
- **Risk/study note:** One of the densest approximation files; boundaries and split-exponential trick are crucial for precision.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_fabsl.c`
- **Purpose:** `fabsl` via compiler builtin.
- **Key symbols:** `__fabsl`.
- **Dependencies:** builtin + alias.
- **Risk/study note:** Low complexity; mostly ABI symbol exposure.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_faddl.c`
- **Purpose:** add long doubles and narrow to `float`.
- **Key symbols:** `__faddl`, `NARROW_ADD_ROUND_TO_ODD`.
- **Dependencies:** math-narrow.
- **Risk/study note:** float narrowing path mirrors `d*` files; validate inexact/exception behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_fdivl.c`
- **Purpose:** divide long doubles and narrow to `float`.
- **Key symbols:** `__fdivl`, `NARROW_DIV_ROUND_TO_ODD`.
- **Dependencies:** math-narrow.
- **Risk/study note:** Precision and exception mapping determined by macro backend.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_ffmal.c`
- **Purpose:** FMA long doubles narrowed to `float`.
- **Key symbols:** `__ffmal`, `NARROW_FMA_ROUND_TO_ODD`.
- **Dependencies:** math-narrow.
- **Risk/study note:** FMA correctness under narrowing is high-value test target.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_fmal.c`
- **Purpose:** Full long-double `fmal` implementation with round-to-odd technique to avoid double rounding.
- **Key symbols:** `__fmal`; extensive scaling/exception control; Dekker+Knuth decomposition.
- **Dependencies:** fenv APIs, `math-barriers`, `tininess.h`, `ieee754` unions.
- **Integration/risk:** Very complex and exception-sensitive; critical for standards-conformant fused behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_fmull.c`
- **Purpose:** multiply long doubles and narrow to `float`.
- **Key symbols:** `__fmull`, `NARROW_MUL_ROUND_TO_ODD`.
- **Dependencies:** math-narrow.
- **Risk/study note:** Shared rounding strategy with sibling narrowing helpers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_frexpl.c`
- **Purpose:** optimized ldbl-96 `frexpl`.
- **Key symbols:** `__frexpl`, `EXPONENT_BIAS`, `two65`.
- **Dependencies:** bit macros, alias.
- **Integration/risk:** Fast normal-number path; special handling of subnormals/NaN/Inf depends on representation assumptions.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_fromfpl.c`
- **Purpose:** C23 `fromfp` signed wrapper (`INEXACT 0`).
- **Key symbols:** macro config and `libm_alias_ldouble (__fromfp, fromfp)`.
- **Dependencies:** includes `s_fromfpl_main.c`, versioned symbol glue in shared builds.
- **Risk/study note:** ABI/versioning route to new GLIBC_2_43 symbol set.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_fromfpl_main.c`
- **Purpose:** shared C23 fromfp conversion core for ldbl-96.
- **Key symbols:** `FUNC`, `fromfp_round`, width/exponent checks.
- **Dependencies:** generic `<fromfp.h>` framework + ldbl bit extraction.
- **Integration/risk:** Behavior visible to language/runtime users; domain/width edge cases matter.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_fromfpxl.c`
- **Purpose:** C23 signed inexact-aware `fromfpx` wrapper.
- **Key symbols:** `INEXACT 1`, `FUNC __fromfpxl`.
- **Dependencies:** shared main include + versioned symbol glue.
- **Risk/study note:** Functional diff from `fromfp` is in inexact contract and rounding signaling expectations.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_fsqrtl.c`
- **Purpose:** sqrt long double narrowed to `float`.
- **Key symbols:** `__fsqrtl`, `NARROW_SQRT_ROUND_TO_ODD`.
- **Dependencies:** math-narrow.
- **Risk/study note:** Simple wrapper but semantically important mixed-precision primitive.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_fsubl.c`
- **Purpose:** subtract long doubles narrowed to `float`.
- **Key symbols:** `__fsubl`.
- **Dependencies:** math-narrow.
- **Risk/study note:** Completes float narrowing arithmetic set.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_getpayloadl.c`
- **Purpose:** Extract NaN payload from `long double`.
- **Key symbols:** `__getpayloadl`; returns `-1` for non-NaN/no-payload.
- **Dependencies:** ldbl word macros.
- **Integration/risk:** Payload bit-mask interpretation must match `setpayload` counterpart.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_iscanonicall.c`
- **Purpose:** Check canonical bit-pattern validity for ldbl-96 values.
- **Key symbols:** `__iscanonicall`.
- **Dependencies:** `LDBL_MIN_EXP` branch distinguishes Intel vs m68k variant rules.
- **Risk/study note:** Important for rejecting pseudo/unnormal forms where required.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_issignalingl.c`
- **Purpose:** Test whether `long double` is signaling NaN (including pseudo hook).
- **Key symbols:** `__issignalingl`; toggles quiet/signaling bit semantics per format.
- **Dependencies:** `nan-high-order-bit.h`, `nan-pseudo-number.h`.
- **Integration/risk:** Format-specific bit conventions are subtle and architecture-dependent.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_llrintl.c`
- **Purpose:** `llrintl` under current rounding mode.
- **Key symbols:** `__llrintl`, `two63` trick.
- **Dependencies:** fenv exceptions (`FE_INVALID/FE_INEXACT`), `__nearbyintl`.
- **Risk/study note:** Overflow-to-exception behavior is implementation-sensitive but ABI-visible.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_llroundl.c`
- **Purpose:** `llroundl` (round half away from zero to `long long`).
- **Key symbols:** `__llroundl`, bitwise rounding logic.
- **Dependencies:** optional `FE_INVALID` raise path.
- **Risk/study note:** Boundary case when rounding crosses representable max is key.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_lrintl.c`
- **Purpose:** `lrintl` under current rounding mode.
- **Key symbols:** `__lrintl`, `two63` assisted rounding extraction.
- **Dependencies:** fenv exception control and word-level integer reconstruction.
- **Risk/study note:** 32-bit vs 64-bit `long` code paths differ; both need validation.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_lroundl.c`
- **Purpose:** `lroundl` conversion to `long`.
- **Key symbols:** `__lroundl`.
- **Dependencies:** optional `FE_INVALID` signaling on overflowed positive rounding.
- **Risk/study note:** Architecture-width-dependent corner behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_modfl.c`
- **Purpose:** Split `x` into integral and fractional parts (`modfl`).
- **Key symbols:** `__modfl`; direct bit masking by exponent ranges.
- **Dependencies:** ldbl word macros.
- **Risk/study note:** NaN/integer/large exponent branches need exact sign-of-zero semantics.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_nexttoward.c`
- **Purpose:** `nexttoward(double,long double)` implementation.
- **Key symbols:** `__nexttoward`.
- **Dependencies:** double-word macros + ldbl-word macros, errno on range.
- **Integration/risk:** Mixed-format compare step and underflow/overflow flag raising are critical.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_nexttowardf.c`
- **Purpose:** `nexttowardf(float,long double)` implementation.
- **Key symbols:** `__nexttowardf`.
- **Dependencies:** float-word + ldbl-word macros.
- **Risk/study note:** Similar to double version but with tighter range/precision and different thresholds.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_nextupl.c`
- **Purpose:** Return least representable ldbl-96 value greater than input.
- **Key symbols:** `__nextupl`.
- **Dependencies:** direct word manipulation; uses `LDBL_TRUE_MIN`, `isinf`.
- **Integration/risk:** Intel-vs-m68k handling via `LDBL_MIN_EXP` branch; signed-zero and infinity behavior matter.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_remquol.c`
- **Purpose:** Compute IEEE remainder plus low quotient bits (`remquol`).
- **Key symbols:** `__remquol`, quotient accumulator `cquo`.
- **Dependencies:** `__ieee754_fmodl`, bit extraction, fabs.
- **Risk/study note:** Quotient parity/sign and exact-half handling are typical bug points.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_roundevenl.c`
- **Purpose:** `roundevenl` (ties-to-even integer rounding).
- **Key symbols:** `__roundevenl`, constants `BIAS`, `MANT_DIG`, `MAX_EXP`.
- **Dependencies:** raw ldbl bit operations.
- **Integration/risk:** Many exponent windows; tie-bit logic must be exact across normal/subnormal cases.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_roundl.c`
- **Purpose:** `roundl` (away-from-zero integer rounding).
- **Key symbols:** `__roundl`.
- **Dependencies:** bit-level mantissa manipulation.
- **Risk/study note:** Distinct mid-point rule from `roundevenl`; easy source of behavioral confusion.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_scalblnl.c`
- **Purpose:** Scale by power of two using exponent manipulation (`scalblnl`).
- **Key symbols:** `__scalblnl`, constants `two63`, `twom64`, `huge`, `tiny`.
- **Dependencies:** ldbl exponent macros, `copysignl`.
- **Integration/risk:** Handles subnormal normalization/renormalization and large `n` clipping explicitly.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_setpayloadl.c`
- **Purpose:** Public wrapper to set quiet NaN payload.
- **Key symbols:** `SIG 0`, `FUNC __setpayloadl`.
- **Dependencies:** includes `s_setpayloadl_main.c`.
- **Risk/study note:** Behavior entirely delegated to shared payload core.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_setpayloadl_main.c`
- **Purpose:** Shared implementation for `setpayloadl` and `setpayloadsigl`.
- **Key symbols:** `FUNC`, `SIG`, `SET_HIGH_BIT`, payload sizing constants.
- **Dependencies:** nan-high-order-bit policy, ldbl bit macros.
- **Integration/risk:** Validates payload integer-ness/range; incorrect shifts would corrupt NaN encoding.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_setpayloadsigl.c`
- **Purpose:** Public wrapper for signaling-NaN payload setter.
- **Key symbols:** `SIG 1`, `FUNC __setpayloadsigl`.
- **Dependencies:** shared main include.
- **Risk/study note:** Diff from quiet version is one policy bit; must match `issignalingl` interpretation.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_signbitl.c`
- **Purpose:** Export `signbitl` check.
- **Key symbols:** `__signbitl` -> `__builtin_signbitl`.
- **Dependencies:** compiler builtin.
- **Risk/study note:** Minimal logic; mostly symbol plumbing.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_sincosl.c`
- **Purpose:** Combined sine/cosine computation with shared reduction.
- **Key symbols:** `__sincosl`.
- **Dependencies:** `__kernel_sinl`, `__kernel_cosl`, `__ieee754_rem_pio2l`, errno for `Inf`.
- **Integration/risk:** Single reduction improves coherence/perf; quadrant dispatch correctness is central.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_sinl.c`
- **Purpose:** Public `sinl`.
- **Key symbols:** `__sinl`.
- **Dependencies:** fast kernel path + `__ieee754_rem_pio2l`; errno on infinity.
- **Risk/study note:** Same reduction/quadrant correctness concerns as cosine/tangent wrappers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_tanhl.c`
- **Purpose:** Public `tanhl` with stable expm1-based regions.
- **Key symbols:** `__tanhl`, constants `one`, `two`, `tiny`.
- **Dependencies:** `__expm1l`, underflow helper.
- **Risk/study note:** Tiny/large branch behavior tuned for inexact and saturation to ±1.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_tanl.c`
- **Purpose:** Public `tanl`.
- **Key symbols:** `__tanl`, calls `__kernel_tanl` + `__ieee754_rem_pio2l`.
- **Dependencies:** errno on infinity domain, reduction helper.
- **Risk/study note:** Odd/even quadrant mapping into `iy=±1` reciprocal mode is key.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_totalorderl.c`
- **Purpose:** IEEE total ordering over all `long double` values.
- **Key symbols:** `__totalorderl`; sign-bit normalization and bitwise compare.
- **Dependencies:** format policy headers, symbol version/compat glue.
- **Integration/risk:** NaN ordering and architecture variant handling are subtle but standards-critical.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_totalordermagl.c`
- **Purpose:** Total ordering by magnitude (`totalordermag`).
- **Key symbols:** `__totalordermagl`.
- **Dependencies:** similar to `s_totalorderl.c` but strips sign first.
- **Risk/study note:** Must preserve NaN ordering conventions while ignoring sign.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_ufromfpl.c`
- **Purpose:** C23 unsigned `ufromfp` wrapper.
- **Key symbols:** `UNSIGNED 1`, `FUNC __ufromfpl`.
- **Dependencies:** shared `s_fromfpl_main.c`.
- **Risk/study note:** Unsigned overflow/domain boundaries are key externally visible semantics.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/s_ufromfpxl.c`
- **Purpose:** C23 unsigned `ufromfpx` (inexact-aware) wrapper.
- **Key symbols:** `INEXACT 1`, `FUNC __ufromfpxl`.
- **Dependencies:** shared conversion core + versioned aliasing.
- **Risk/study note:** Same conversion kernel, different contract flags.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-96/strtold_l.c`
- **Purpose:** Instantiates locale-aware `strtold_l` by parameterizing generic `strtod_l.c`.
- **Key symbols/config:** `FLOAT long double`, `MPN2FLOAT __mpn_construct_long_double`, aliasing to `strtof64x_l` when applicable.
- **Dependencies:** heavy reuse of generic parser machinery and mpn conversion helpers.
- **Integration/risk:** Macro-driven inclusion style means ldbl-specific conversion correctness depends on both generic parser and ldbl mpn converters.

