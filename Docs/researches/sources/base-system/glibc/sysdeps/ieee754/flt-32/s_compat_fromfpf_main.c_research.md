# Research: sources/base-system/glibc/sysdeps/ieee754/flt-32/s_compat_fromfpf_main.c

Source group: `group-002736-235702fdc37a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/Makefile`
- **Purpose:** Build-system hook for float scanf conversion support in `stdio-common`.
- **Key symbols/config:** `fmt-xscanf-real-convs += float` guarded by `ifeq ($(subdir),stdio-common)`.
- **Dependencies:** glibc subdir build variables.
- **Integration role:** Ensures binary32 conversion path is compiled into formatted input logic.
- **Risks/study notes:** Tiny but easy to miss in feature audits; impacts scanf float parsing coverage.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_acosf.c`
- **Purpose:** Correctly-rounded `acosf` for binary32 (CORE-MATH-derived).
- **Key symbols/config:** `__acosf`, `as_special`, `poly12`, coefficient tables `C0/C1`, special-case bit patterns, alias/version macros.
- **Dependencies:** `math_config.h`, `s_asincosf_data.h`, `__math_invalidf`, `math_opt_barrier`, libm alias/version infra.
- **Integration role:** Primary float `acosf` backend with finite aliasing and SVID compatibility export.
- **Risks/study notes:** Many boundary-sensitive branches and hardcoded exceptional inputs; correctness depends on exact constants and rounding behavior.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_acoshf.c`
- **Purpose:** Correctly-rounded `acoshf`.
- **Key symbols/config:** `__acoshf`, `as_special`, near-1 polynomial branch, table-driven log path via `IX/LIX/C/CP`.
- **Dependencies:** `s_asincoshf_data.h`, `math_config.h`, sqrt and bit reinterpret helpers.
- **Integration role:** Float inverse hyperbolic cosine implementation plus symbol versioning/aliases.
- **Risks/study notes:** Multiple precision paths with “accurate path” trigger masks; easy regression area near branch thresholds and `x≈1`.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_asinf.c`
- **Purpose:** Correctly-rounded `asinf`.
- **Key symbols/config:** `__asinf`, `as_special`, `poly12`, fast polynomial + fallback accurate path, special hardcoded edge inputs.
- **Dependencies:** `s_asincosf_data.h`, `math_config.h`, libm alias/version macros.
- **Integration role:** Main float arcsine backend.
- **Risks/study notes:** Uses ub/lb float equality tests to decide if fast path is safe; fragile to compiler/FP changes.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_atan2f.c`
- **Purpose:** Correctly-rounded `atan2f`.
- **Key symbols/config:** double-double helpers (`muldd`, `polydd`), tiny-ratio routine `cr_atan2f_tiny`, multiple special-case maps (`off`, `offl`, sign tables), high-degree correction polynomial.
- **Dependencies:** `math_config.h`, FMA/sqrt, libm alias/version.
- **Integration role:** High-accuracy two-argument arctangent backend.
- **Risks/study notes:** Very branch-heavy and numerically delicate; handles NaN/Inf/zero quadrants explicitly; regression testing around boundaries is essential.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_atanhf.c`
- **Purpose:** Correctly-rounded `atanhf`.
- **Key symbols/config:** `as_special` for domain endpoints, table-driven log-difference approach (`tr`, `tl`, `ln2n`), fast/accurate dual paths.
- **Dependencies:** `math_config.h`, libm alias/version.
- **Integration role:** Float inverse hyperbolic tangent backend.
- **Risks/study notes:** Uses integer-leading-zero tricks and bit-level binning; sensitive near `|x|→1` and subnormal thresholds.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_coshf.c`
- **Purpose:** Correctly-rounded `coshf`.
- **Key symbols/config:** piecewise handling (tiny/mid/large), exp-like table method with `TB`, low/high polynomial sets `C/CH`.
- **Dependencies:** `e_sincoshf_data.h`, `math_config.h`, overflow helpers.
- **Integration role:** Float hyperbolic cosine backend.
- **Risks/study notes:** Overflow and nan/inf behavior centralized here; accurate-path fallback relies on split constants (`iln2h/iln2l`).

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_exp10f.c`
- **Purpose:** `10^x` float implementation with documented error analysis.
- **Key symbols/config:** shared exp2 tables (`__exp2f_data`), `InvLn10N`, polynomial `poly_scaled`, overflow/underflow thresholds.
- **Dependencies:** `math_config.h`, `math-narrow-eval.h`, libm alias/version, SVID compatibility toggles.
- **Integration role:** Float `exp10f` exported with version selection logic.
- **Risks/study notes:** Not fully correctly-rounded (bounded ULP); correctness depends on thresholds and table scaling consistency.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_exp2f.c`
- **Purpose:** Fast `2^x` float.
- **Key symbols/config:** `EXP2F_TABLE_BITS=5`, cubic polynomial, SHIFT rounding trick, under/overflow checks.
- **Dependencies:** `__exp2f_data`, `math_config.h`.
- **Integration role:** Core building block for `exp2f` and reused in `expf`/`powf`-style flows.
- **Risks/study notes:** Accuracy is bounded but not exact; rounding-mode sensitivity handled via config macros.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_exp2f_data.c`
- **Purpose:** Shared constants/tables for `expf`/`exp2f`/`exp10f`/`powf`.
- **Key symbols/config:** `__exp2f_data` with `tab`, `poly`, `poly_scaled`, `shift`, `invln2_scaled`.
- **Dependencies:** `math_config.h` struct layout.
- **Integration role:** Central numeric data dependency for multiple exponential functions.
- **Risks/study notes:** Any coefficient drift impacts multiple functions simultaneously.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_expf.c`
- **Purpose:** `e^x` float via exp2-style reduction.
- **Key symbols/config:** `InvLn2N`, shared exp2 table/polynomial, threshold checks for overflow/underflow.
- **Dependencies:** `__exp2f_data`, `math-narrow-eval.h`, alias/version macros.
- **Integration role:** Primary `expf` backend.
- **Risks/study notes:** Depends on tie-to-even-ish conversion assumptions for tight error bounds.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_fmodf.c`
- **Purpose:** Float remainder `fmodf` with optimized integer-style modulus progression.
- **Key symbols/config:** exponent/mantissa decomposition macros from `math_config.h`, fast-path for close exponents, inverse-multiply reduction loop.
- **Dependencies:** `math_config.h`, `__math_edomf`.
- **Integration role:** Backend used directly and by `remainderf` implementation.
- **Risks/study notes:** Bit arithmetic is dense; denormal and zero/infinity branches are critical for standard behavior.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_gammaf_r.c`
- **Purpose:** `tgammaf` implementation (CORE-MATH-derived) with exceptions table.
- **Key symbols/config:** exceptional-case table `tb`, small-`x` reciprocal expansion, polynomial + recurrence style reconstruction.
- **Dependencies:** `math_config.h`, `math-narrow-eval.h`, alias/version macros.
- **Integration role:** Exports `tgammaf`; finite alias maps to legacy `gammaf_r` symbol behavior.
- **Risks/study notes:** Domain poles, overflow/underflow, and sign handling are complex; table entries are correctness anchors.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_hypotf.c`
- **Purpose:** Float Euclidean norm `hypotf`.
- **Key symbols/config:** uses double-precision intermediate `sqrt(x*x+y*y)` and `math_narrow_eval`.
- **Dependencies:** `math_private.h`, errno handling, alias/version macros.
- **Integration role:** Straightforward robust hypot path.
- **Risks/study notes:** Simpler than many files here; still depends on finite/signaling-NaN policy and errno-on-overflow semantics.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_ilogbf.c`
- **Purpose:** Stub note: implementation lives in wrapper `w_ilogbf.c`.
- **Integration role:** Source-map placeholder for organization.
- **Study notes:** Useful when tracing symbol origin; no algorithm here.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_j0f.c`
- **Purpose:** Float Bessel `j0f`/`y0f` (SunPro base + modern accuracy patches).
- **Key symbols/config:** huge root-neighborhood polynomial tables `Pj/Py`, asymptotic helpers `j0f_asympt`/`y0f_asympt`, near-root correction routines, rational helpers `pzerof/qzerof`.
- **Dependencies:** `reduce_aux.h`, trigonometric internals (`__sincosf`, `__cosf`, `__sinf`), fenv rounding control, math-private macros.
- **Integration role:** Provides both `j0f` and `y0f` exported symbols and helper rational approximants.
- **Risks/study notes:** Very high complexity and table sensitivity; “near zero/root” switching thresholds are tuned for ulp limits.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_j1f.c`
- **Purpose:** Float Bessel `j1f`/`y1f` (SunPro lineage with modern near-root/asymptotic fixes).
- **Key symbols/config:** extensive root tables, asymptotic formulas, near-root correction, rational helper families `ponef/qonef`.
- **Dependencies:** `reduce_aux.h`, `math-underflow.h`, fenv control, internal trig/log/bessel calls.
- **Integration role:** Exports `j1f` and `y1f`; supports recurrence-based higher-order Bessel code.
- **Risks/study notes:** Branching and coefficient volume make this a regression hotspot; tight ulp tuning depends on exact constants.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_jnf.c`
- **Purpose:** Higher-order Bessel `jnf`/`ynf`.
- **Key symbols/config:** forward recurrence for `n<=x`, backward continued-fraction path for `n>x`, sign/parity transformations, underflow/overflow errno handling.
- **Dependencies:** `__ieee754_j0f/j1f/y0f/y1f`, fenv, math narrow-eval helpers.
- **Integration role:** Completes Bessel order-n API on top of base order-0/1 functions.
- **Risks/study notes:** Numerical stability path selection is central; recurrence scaling logic prevents spurious overflow.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_lgammaf_r.c`
- **Purpose:** Correctly-rounded `lgammaf_r` with sign output.
- **Key symbols/config:** helper approximants (`as_ln`, `as_sinpi`, root polynomials), exceptional table `tb`, large-`x` Stirling-like branches.
- **Dependencies:** `math_config.h`, `math-narrow-eval.h`, alias/version macros.
- **Integration role:** Core backend; wrappers handle public errno policy.
- **Risks/study notes:** Sign logic for negative non-integers and pole handling is subtle; many narrow exception intervals use hand-tuned polynomials.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_log10f.c`
- **Purpose:** Correctly-rounded `log10f`.
- **Key symbols/config:** reciprocal/bin table `tr/tl`, hardcoded powers-of-10 detection table `st`, fast/accurate dual path.
- **Dependencies:** `math_config.h`, errno/fenv includes, alias/version macros.
- **Integration role:** High-accuracy decimal log backend.
- **Risks/study notes:** Significant bit-level special-case handling; duplicate `log10` entries in ulps file suggest test metadata maintenance concerns.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_log2f.c`
- **Purpose:** Fast `log2f` (bounded error, not strict CR).
- **Key symbols/config:** `LOG2F_TABLE_BITS=4`, table lookup (`invc/logc`), polynomial approximation.
- **Dependencies:** `__log2f_data`, `math_config.h`.
- **Integration role:** Standard float base-2 log implementation.
- **Risks/study notes:** Subnormal normalization and special-case policy are compact but critical.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_log2f_data.c`
- **Purpose:** Data tables/coefs for `log2f`.
- **Key symbols/config:** `__log2f_data.tab` + `.poly`.
- **Dependencies:** `math_config.h`.
- **Integration role:** Shared immutable numeric data block.
- **Risks/study notes:** Small constant perturbations can shift global ulp behavior.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_logf.c`
- **Purpose:** Fast natural logarithm `logf`.
- **Key symbols/config:** table/poly decomposition similarly structured to `log2f`; includes `Ln2`.
- **Dependencies:** `__logf_data`, `math_config.h`.
- **Integration role:** Main float log backend.
- **Risks/study notes:** Shared range-reduction style with `log2f`; special handling for subnormals and invalid domain.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_logf_data.c`
- **Purpose:** Constants for `logf`.
- **Key symbols/config:** `__logf_data.tab`, `.ln2`, `.poly`.
- **Dependencies:** `math_config.h`.
- **Integration role:** Data dependency for `e_logf.c`.
- **Risks/study notes:** Table consistency with compile-time `LOGF_TABLE_BITS` is required.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_powf.c`
- **Purpose:** Float `powf` via `log2(x)` + `exp2(y*log2(x))`.
- **Key symbols/config:** internal `log2_inline` and `exp2_inline`, `checkint` for negative-base exponent parity, overflow/underflow clamps.
- **Dependencies:** `__powf_log2_data`, `__exp2f_data`, `math_config.h`, math barriers.
- **Integration role:** Core power function backend.
- **Risks/study notes:** High special-case complexity (`0/inf/nan`, negative base, rounding modes); delicate error-budget coupling between log and exp approximations.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_powf_log2_data.c`
- **Purpose:** Table/polynomial constants for `powf` log2 stage.
- **Key symbols/config:** scaled `invc/logc`, polynomial terms multiplied by `POWF_SCALE`.
- **Dependencies:** `math_config.h`.
- **Integration role:** Data backing `log2_inline` inside `e_powf.c`.
- **Risks/study notes:** Must match `POWF_SCALE_BITS` configuration exactly.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_remainderf.c`
- **Purpose:** IEEE remainder for float (`remainderf` backend).
- **Key symbols/config:** uses `__fmodf` reduction then tie-to-even style adjustments around `p/2`.
- **Dependencies:** `math_config.h`, `__fmodf`, alias/version macros.
- **Integration role:** Distinct from `fmodf` semantics; exported as IEEE remainder.
- **Risks/study notes:** Behavior around exact half cases and signed zero is explicitly guarded.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_sincoshf_data.c`
- **Purpose:** Shared constants for `sinhf`/`coshf`.
- **Key symbols/config:** coefficient arrays `__sincoshf_c`, `__sincoshf_ch`, table `__sincoshf_tb`.
- **Dependencies:** header declarations.
- **Integration role:** Central table source for both hyperbolic functions.
- **Risks/study notes:** Data-only but correctness-critical.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_sincoshf_data.h`
- **Purpose:** Public internal declarations/macros for sinh/cosh shared data.
- **Key symbols/config:** `C`, `CH`, `TB` macro aliases to hidden symbols.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Keeps call-sites concise and consistent.
- **Risks/study notes:** Macro naming overlaps are intentional but require include discipline.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_sinhf.c`
- **Purpose:** Correctly-rounded `sinhf`.
- **Key symbols/config:** piecewise small/medium/large handling, exp-table method with `TB`, fast vs accurate polynomial path.
- **Dependencies:** `e_sincoshf_data.h`, `math_config.h`, `math-narrow-eval.h`.
- **Integration role:** Float hyperbolic sine backend.
- **Risks/study notes:** Includes exact exceptional argument entry for rounding; overflow path delegated to `__math_oflowf`.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/e_sqrtf.c`
- **Purpose:** `sqrtf` with builtin path or generic bit-by-bit fallback.
- **Key symbols/config:** `USE_SQRTF_BUILTIN`, manual normalization and restoring-round logic fallback.
- **Dependencies:** `math-use-builtins.h`, `math_config.h`, alias/version macros.
- **Integration role:** Fundamental square root backend.
- **Risks/study notes:** Fallback is classic and robust but intricate; invalid handling for negative values explicit.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/k_tanf.c`
- **Purpose:** Placeholder (“Not needed.”).
- **Integration role:** Signals no separate kernel tan implementation required in this layout.
- **Study notes:** Useful for code archaeology.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/libm-test-ulps`
- **Purpose:** ULP baseline expectations for float functions/tests in this directory.
- **Key symbols/config:** many listed functions show `float: 0` max error target.
- **Dependencies:** glibc test harness consumes this metadata.
- **Integration role:** Regression guardrail for accuracy.
- **Risks/study notes:** Contains duplicate sections (e.g., `log10`, `tan`) indicating possible maintenance duplication, though harmless for many parsers.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/math_config.h`
- **Purpose:** Central float-math configuration/utilities.
- **Key symbols/config:** policy macros (`WANT_ROUNDING`, `WANT_ERRNO`, `WANT_ERRNO_UFLOW`), bit reinterpret helpers, exponent/mantissa macros, shared data-struct declarations (`__exp2f_data`, `__logf_data`, etc.), rounding helpers (`roundeven_finite`).
- **Dependencies:** `math_private.h`, `nan-high-order-bit.h`, `<stdbit.h>`.
- **Integration role:** Common contract for nearly every file in this group.
- **Risks/study notes:** Global behavior hinges on this header; changing macros affects broad numerical/errno semantics.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/math_errf.c`
- **Purpose:** Centralized float math error/errno helpers.
- **Key symbols/config:** `__math_oflowf`, `__math_uflowf`, `__math_divzerof`, `__math_invalidf`, `__math_edomf`, `__math_erangef`.
- **Dependencies:** `math_config.h`, optional `<errno.h>`.
- **Integration role:** Shared special-case endpoint behavior across libm float functions.
- **Risks/study notes:** NOINLINE used to preserve fenv semantics; behavior toggles with `WANT_ERRNO*` macros.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/mpn2flt.c`
- **Purpose:** Convert multiprecision integer + exponent into IEEE754 float.
- **Key symbols/config:** `__mpn_construct_float`, direct `union ieee754_float` field writes.
- **Dependencies:** GMP internals (`gmp.h`, `gmp-impl.h`), `<ieee754.h>`, `<float.h>`.
- **Integration role:** Support utility used by high-precision conversion paths.
- **Risks/study notes:** Assumes `BITS_PER_MP_LIMB > FLT_MANT_DIG`; guarded by compile-time error otherwise.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/reduce_aux.h`
- **Purpose:** Shared argument-reduction helper for Bessel asymptotic routines.
- **Key symbols/config:** `reduce_aux(float x, int *n, double alpha)` producing `h + n*pi/2`.
- **Dependencies:** `reduce_large` from `s_sincosf.h`, math-private bit helpers.
- **Integration role:** Keeps j0/j1/y0/y1 asymptotic code consistent.
- **Risks/study notes:** Sign and quadrant bookkeeping is subtle; mistakes would flip oscillatory phase.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_acospif.c`
- **Purpose:** Correctly-rounded `acospif` (angle in half-revolutions).
- **Key symbols/config:** piecewise handling by exponent/bin index; uses `CH` data table; special `x=±1` and domain errors.
- **Dependencies:** `s_asincospif_data.h`, `math_config.h`.
- **Integration role:** Float `acospi`-family API support.
- **Risks/study notes:** Contains underflow-avoidance FMA path for tiny arguments.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_asincosf_data.c`
- **Purpose:** Shared polynomial coefficients for `asinf`/`acosf`.
- **Key symbols/config:** arrays `__asincosf_c0`, `__asincosf_c1`.
- **Dependencies:** `s_asincosf_data.h`.
- **Integration role:** Data-only accuracy substrate.
- **Risks/study notes:** Must stay synchronized with polynomial evaluation strategy in callers.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_asincosf_data.h`
- **Purpose:** Declaration/macro mapping for `asinf`/`acosf` coefficient arrays.
- **Key symbols/config:** `C0`, `C1` aliases.
- **Integration role:** Shared include glue.
- **Risks/study notes:** Minimal, but macro names are globally short.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_asincoshf_data.c`
- **Purpose:** Shared lookup/polynomial data for `asinhf`/`acoshf`.
- **Key symbols/config:** large arrays `IX`, `LIX`, and coefficient sets `C`, `CP`.
- **Dependencies:** `s_asincoshf_data.h`.
- **Integration role:** Enables table-driven log approximations in inverse hyperbolic functions.
- **Risks/study notes:** Large table integrity is crucial; binning math in users assumes exact lengths/indexing.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_asincoshf_data.h`
- **Purpose:** Declarations/macros for `asinhf`/`acoshf` shared data.
- **Key symbols/config:** `IX`, `LIX`, `C`, `CP`.
- **Integration role:** Common include layer.
- **Risks/study notes:** None beyond table contract stability.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_asincospif_data.c`
- **Purpose:** Shared coefficient blocks for `asinpif`/`acospif`.
- **Key symbols/config:** 2D coefficient table `__asincospif_ch[][8]`.
- **Dependencies:** `s_asincospif_data.h`.
- **Integration role:** Data support for half-revolution inverse trig functions.
- **Risks/study notes:** Indexed by exponent/mantissa-derived bins; table ordering is semantically important.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_asincospif_data.h`
- **Purpose:** Declaration for `__asincospif_ch`.
- **Integration role:** Exposes hidden table to pi-scaled inverse trig implementations.
- **Risks/study notes:** Minimal.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_asinhf.c`
- **Purpose:** Correctly-rounded `asinhf`.
- **Key symbols/config:** tiny-argument polynomial/Taylor branches; larger arguments use same `IX/LIX/C/CP` machinery as `acoshf`.
- **Dependencies:** `s_asincoshf_data.h`, `math_config.h`.
- **Integration role:** Float inverse hyperbolic sine API backend.
- **Risks/study notes:** Accurate-path trigger by bitmask near rounding boundaries.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_asinpif.c`
- **Purpose:** Correctly-rounded `asinpif` (half-revolution output).
- **Key symbols/config:** exponent-bin selection into `CH`, tiny and near-1 branches, errno on tiny underflow condition.
- **Dependencies:** `s_asincospif_data.h`, `math_config.h`.
- **Integration role:** Pi-scaled inverse sine backend.
- **Risks/study notes:** Contains single-value FMA-sensitive path comment; tight rounding tuning.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_atan2pif.c`
- **Purpose:** Correctly-rounded `atan2pif`.
- **Key symbols/config:** double-double helpers, quadrant offsets in half-turn units (`off`), fallback high-precision polynomial correction.
- **Dependencies:** `math_config.h`, errno for tiny outputs, libm alias.
- **Integration role:** Pi-scaled two-argument arctangent backend.
- **Risks/study notes:** Shares complexity profile with `e_atan2f`; boundary handling around equal magnitudes and near-zero is explicit.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_atanf.c`
- **Purpose:** Correctly-rounded `atanf`.
- **Key symbols/config:** reciprocal transform for `|x|>=1`, rational approximation coefficients (`cn/cd`), split `pi/2` recomposition.
- **Dependencies:** `math_config.h`.
- **Integration role:** Main float arctangent backend.
- **Risks/study notes:** Special threshold constants and split constants chosen to avoid known rounding failures.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_atanpif.c`
- **Purpose:** Correctly-rounded `atanpif`.
- **Key symbols/config:** large/small argument shortcuts, special hardcoded inputs, rational approximation and `0.5 - atan(1/x)/pi` transform.
- **Dependencies:** `math_config.h`, errno handling.
- **Integration role:** Pi-scaled arctangent backend.
- **Risks/study notes:** Very large-`x` path includes explicit underflow-avoidance comment.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_cbrtf.c`
- **Purpose:** Correctly-rounded `cbrtf`.
- **Key symbols/config:** exponent decomposition by modulo-3 scaling table `escale`, polynomial seed, one-step correction and tie handling.
- **Dependencies:** `math_config.h`, fenv.
- **Integration role:** Float cubic root backend.
- **Risks/study notes:** Final tie/ulp adjustment via bit checks is delicate.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_ceilf.c`
- **Purpose:** `ceilf` implementation (builtin or generic bit-masking fallback).
- **Key symbols/config:** `USE_CEILF_BUILTIN`; manual exponent/mantissa truncation logic.
- **Dependencies:** `math_private.h`.
- **Integration role:** Standard rounding-up primitive.
- **Risks/study notes:** Legacy-style implementation; special handling for inf/NaN preserved.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_compat_fromfpf.c`
- **Purpose:** Pre-C23 compatibility wrapper for `fromfpf`.
- **Key symbols/config:** macro-instantiated `s_compat_fromfpf_main.c` with `UNSIGNED=0`, `INEXACT=0`; compat symbol wiring macros.
- **Dependencies:** SHLIB compatibility framework.
- **Integration role:** Backward ABI support for old symbol versions.
- **Risks/study notes:** Mostly linkage machinery; correctness inherited from shared main file.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_compat_fromfpf_main.c`
- **Purpose:** Shared implementation for compat `fromfp*`/`ufromfp*` conversion functions.
- **Key symbols/config:** width clamping, exponent/mantissa extraction, half-bit/more-bits rounding metadata, `fromfp_round_and_return`.
- **Dependencies:** `compat_fromfp.h`, `math_private.h`, SHLIB guards.
- **Integration role:** Template body reused by four wrapper variants.
- **Risks/study notes:** Macro-driven build can obscure behavior; rounding/overflow semantics are centralized here.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_compat_fromfpxf.c`
- **Purpose:** Compat wrapper variant for `fromfpxf` (`INEXACT=1`).
- **Dependencies/integration:** Same pattern as `s_compat_fromfpf.c`.
- **Risks/study notes:** ABI wiring file, low algorithmic risk.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_compat_ufromfpf.c`
- **Purpose:** Compat wrapper for unsigned `ufromfpf` (`UNSIGNED=1`, `INEXACT=0`).
- **Integration role:** Old ABI support.
- **Risks/study notes:** Same template-driven caveats.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_compat_ufromfpxf.c`
- **Purpose:** Compat wrapper for unsigned inexact `ufromfpxf`.
- **Integration role:** Legacy symbol bridge.
- **Risks/study notes:** Linkage-focused file.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_copysignf.c`
- **Purpose:** `copysignf` wrapper using builtin.
- **Key symbols/config:** `__copysignf`, aliased to public symbol.
- **Dependencies:** minimal (`math.h`).
- **Integration role:** Fundamental sign-manipulation primitive.
- **Risks/study notes:** Low-risk, intentionally simple.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_cosf.c`
- **Purpose:** Fast `cosf` implementation with shared sin/cos reduction infrastructure.
- **Key symbols/config:** `sinf_poly`, `reduce_fast`, `reduce_large`, table `__sincosf_table`, branch on `abstop12`.
- **Dependencies:** `s_sincosf.h`, `math_config.h`.
- **Integration role:** Primary cosine backend in float trig family.
- **Risks/study notes:** Accuracy depends on range reduction correctness; separate paths for small/medium/large arguments.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_cospif.c`
- **Purpose:** Correctly-rounded `cospif` (cosine with half-revolution argument scale).
- **Key symbols/config:** table `S` and polynomial coefficients `SN/CN` from `s_sincospif_data.h`; bin logic by exponent/mantissa.
- **Dependencies:** `s_sincospif_data.h`, `math_config.h`.
- **Integration role:** Pi-scaled cosine backend.
- **Risks/study notes:** Very small-argument underflow handling explicitly split; index arithmetic must remain exact.

