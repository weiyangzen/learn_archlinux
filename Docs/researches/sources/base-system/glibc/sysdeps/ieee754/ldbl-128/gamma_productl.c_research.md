# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128/gamma_productl.c

Source group: `group-002739-734bfe342672`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/Makeconfig`
- **Purpose:** Enables alias-generation behavior for `_Float128`/`_Float64x` in this sysdeps variant.
- **Key symbols/config:** `float128-alias-fcts = yes`, `float64x-alias-fcts = yes`.
- **Dependencies:** Consumed by higher-level glibc make logic.
- **Integration role:** Ensures symbol alias machinery is active early for ldbl-128 builds.
- **Risks:** If omitted/mis-set, alias symbols may be missing or inconsistent.
- **Study notes:** This is pure build configuration; no runtime logic.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/Makefile`
- **Purpose:** Build-time controls for ldbl-128 math/stdio behavior.
- **Key symbols/config:** `long-double-fcts = yes`; extensive per-file `CFLAGS-... += -fno-builtin-*`; `fmt-xscanf-real-convs += ldouble`.
- **Dependencies:** GNU make subdir selection (`math`, `stdio-common`), compiler builtin handling.
- **Integration role:** Prevents compiler builtin substitution for f64x/f128 symbols; enables long-double scanf conversions.
- **Risks:** Wrong flag coverage can cause recursive/self-call optimizations or ABI/semantic mismatches.
- **Study notes:** The long `-fno-builtin` list is defensive for correctness under aggressive optimization.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_acoshl.c`
- **Purpose:** `_Float128` IEEE acosh core.
- **Key symbols/config:** `__ieee754_acoshl`; constants `one`, `ln2`; bit tests via `GET_LDOUBLE_WORDS64`; alias `libm_alias_finite`.
- **Dependencies:** `__ieee754_logl`, `__log1pl`, `sqrtl`, `math_private.h`.
- **Integration role:** Backend for public `acoshl` in ldbl-128 sysdeps.
- **Risks:** Threshold constants (`x<1`, huge-x branch) are precision-critical.
- **Study notes:** Piecewise formulas reduce cancellation in ranges `(1,2]`, `(2, huge)`, and very large x.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_acosl.c`
- **Purpose:** `_Float128` IEEE acos core with high-accuracy piecewise approximations.
- **Key symbols/config:** `__ieee754_acosl`; large polynomial coefficient sets (`P/Q`, `rS/sS`, `pS/qS`), constants `pio2_hi/lo`.
- **Dependencies:** `sqrtl`, bit-layout union `ieee854_long_double_shape_type`.
- **Integration role:** Public `acosl` implementation path via alias.
- **Risks:** Many regime boundaries (`0.4375`, `0.5`, `0.625`, `|x|=1`) must be exact.
- **Study notes:** Includes extended-precision sqrt correction to improve accuracy near `|x| -> 1`.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_asinl.c`
- **Purpose:** `_Float128` IEEE asin core.
- **Key symbols/config:** `__ieee754_asinl`; shared-like rational sets (`pS/qS`, `rS/sS`), constants `pio2_hi/lo`, `pio4_hi`.
- **Dependencies:** `sqrtl`, `math-underflow.h`, `math-barriers.h`, bit unions/macros.
- **Integration role:** Public `asinl` backend.
- **Risks:** Tiny-argument underflow/inexact signaling paths are subtle.
- **Study notes:** Uses multiple formulas by range and sign, with careful correction terms for high x.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_atan2l.c`
- **Purpose:** `_Float128` IEEE atan2 core with full special-case matrix.
- **Key symbols/config:** `__ieee754_atan2l`; constants `pi_o_4`, `pi_o_2`, `pi`, `pi_lo`, `tiny`; sign quadrant code `m`.
- **Dependencies:** `__atanl`, `fabsl`, word-extract macros.
- **Integration role:** Public `atan2l` behavior-defining implementation.
- **Risks:** NaN/Inf/zero quadrant handling is branch-dense and easy to regress.
- **Study notes:** Includes overflow-safe ratio logic using exponent difference heuristic.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_atanhl.c`
- **Purpose:** `_Float128` IEEE atanh core.
- **Key symbols/config:** `__ieee754_atanhl`; constants `one`, `huge`, `zero`; branch on `|x|` and sign.
- **Dependencies:** `__log1pl`, underflow helper macros.
- **Integration role:** Public `atanhl` backend.
- **Risks:** Domain handling (`|x|>=1`) and tiny-path exception semantics.
- **Study notes:** Uses two algebraically equivalent `log1p` forms for better conditioning.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_coshl.c`
- **Purpose:** `_Float128` IEEE cosh core.
- **Key symbols/config:** `__ieee754_coshl`; constants `half`, `huge`, `ovf_thresh`; absolute-value and range-based method.
- **Dependencies:** `__expm1l`, `__ieee754_expl`.
- **Integration role:** Public `coshl` backend.
- **Risks:** Overflow threshold and intermediate scaling are correctness-critical.
- **Study notes:** Multiple range formulas minimize cancellation and avoid premature overflow.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_exp10l.c`
- **Purpose:** `_Float128` IEEE base-10 exponential.
- **Key symbols/config:** `__ieee754_exp10l`; split constants `log10_high/log10_low`; bounds via `LDBL_*_10_EXP`.
- **Dependencies:** `__ieee754_expl`, `isfinite`, `fabsl`.
- **Integration role:** Public `exp10l` backend.
- **Risks:** Bound checks and argument split masking (`u.parts64.lsw`) are precision sensitive.
- **Study notes:** Computes `exp(arg*ln(10))` as product of two exponentials to reduce error.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_expl.c`
- **Purpose:** Core `_Float128` exponential implementation.
- **Key symbols/config:** `__ieee754_expl`; large constant table `C[]`; table include `t_expl.h`; polynomial `P1..P6`.
- **Dependencies:** fenv controls (`feholdexcept`, `fesetround`), `math-underflow.h`, table data.
- **Integration role:** Central primitive used by many transcendental functions.
- **Risks:** Table index math, rounding-mode assumptions, extreme-exponent scaling.
- **Study notes:** Ziv-style decomposition (`n`, `arg1`, `arg2`, residual) with high/low-part arithmetic.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_fmodl.c`
- **Purpose:** Exact-style `_Float128` fmod via shift/subtract on significands.
- **Key symbols/config:** `__ieee754_fmodl`; `Zero[]` signed zeros; explicit normalization/subnormal handling.
- **Dependencies:** ldbl word macros, bit-level exponent extraction.
- **Integration role:** Public `fmodl` backend and helper for remainder-like functions.
- **Risks:** Manual normalization loops and edge cases (subnormals, signed zero).
- **Study notes:** Integer-like reduction of aligned mantissas; then rebuild floating result.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_gammal_r.c`
- **Purpose:** ISO C gamma with sign output (`signgamp`) for `_Float128`.
- **Key symbols/config:** `__ieee754_gammal_r`; helper `gammal_positive`; Stirling coefficients `gamma_coeff`.
- **Dependencies:** `__ieee754_lgammal_r`, `__gamma_productl`, `__ieee754_powl`, `__ieee754_expl`, `__scalbnl`, fenv helpers.
- **Integration role:** Public `gammal_r` backend, coordinating regimes and reflection.
- **Risks:** Overflow/underflow/singularity handling, sign logic near poles.
- **Study notes:** Uses exp(lgamma) for moderate x, product adjustments, and Stirling for large x.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_hypotl.c`
- **Purpose:** `_Float128` hypot implementation based on Borges algorithm variant.
- **Key symbols/config:** `kernel(ax,ay)` refinement; constants `SCALE`, `LARGE_VAL`, `TINY_VAL`, `EPS`.
- **Dependencies:** `sqrtl`, `isfinite/isinf/issignaling`, underflow helpers.
- **Integration role:** Public `hypotl` backend with robust scaling.
- **Risks:** Scaling boundaries and signaling-NaN behavior.
- **Study notes:** Explicitly addresses spurious underflow and rounding-mode corner cases.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_ilogbl.c`
- **Purpose:** `_Float128` ilogb exponent extraction.
- **Key symbols/config:** `__ieee754_ilogbl`; returns `FP_ILOGB0`, `FP_ILOGBNAN`, or `INT_MAX` for inf.
- **Dependencies:** `limits.h`, `math_private.h` bit macros.
- **Integration role:** Utility used directly/publicly for exponent classification.
- **Risks:** Subnormal normalization loops must match format assumptions.
- **Study notes:** Straight bit-level logic; minimal arithmetic.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_j0l.c`
- **Purpose:** `_Float128` Bessel J0 and Y0 implementations in one unit.
- **Key symbols/config:** `__ieee754_j0l`, `__ieee754_y0l`; many segmented rational coefficient tables; helpers `neval`, `deval`.
- **Dependencies:** `__sincosl`, `__cosl`, `__ieee754_logl`, `sqrtl`, `fabsl`.
- **Integration role:** Base order Bessel primitives used directly and by higher-order recurrences.
- **Risks:** Many interval partitions (`x<=2`, multiple `1/x` bins) and coefficient-set selection.
- **Study notes:** Small-x rational expansions; large-x asymptotic sinusoid form with phase transforms.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_j1l.c`
- **Purpose:** `_Float128` Bessel J1 and Y1 implementations.
- **Key symbols/config:** `__ieee754_j1l`, `__ieee754_y1l`; extensive segmented coefficient tables; `neval/deval`.
- **Dependencies:** `__sincosl`, `__cosl`, `__ieee754_logl`, errno/fenv helpers.
- **Integration role:** Order-1 Bessel primitives and recurrence anchors.
- **Risks:** Small-x underflow/ERANGE behavior and asymptotic branch stability.
- **Study notes:** Mirrors j0/y0 structure but with order-1 asymptotic phase and singular behavior near 0 for y1.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_jnl.c`
- **Purpose:** General-order `_Float128` Bessel Jn/Yn.
- **Key symbols/config:** `__ieee754_jnl`, `__ieee754_ynl`; forward/backward recurrence, continued fraction seed.
- **Dependencies:** `__ieee754_j0l/j1l/y0l/y1l`, `__sincosl`, `__ieee754_logl`, errno/fenv, underflow helpers.
- **Integration role:** Implements arbitrary integer order APIs `jnl`/`ynl`.
- **Risks:** Recurrence stability, scaling in backward recurrence, sign rules for negative `n`/`x`.
- **Study notes:** Switches strategy by relation between `n` and `x`; includes large-x asymptotic shortcuts.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_lgammal_r.c`
- **Purpose:** `_Float128` log-gamma with sign output.
- **Key symbols/config:** `__ieee754_lgammal_r`; many piecewise rational coefficient blocks (`RN*`,`RD*`,`RASY`), constants around minimizer `x0`.
- **Dependencies:** `__sinl`, `__logl`, floor/finite checks, helper `__lgamma_negl`.
- **Integration role:** Core lgamma used directly and by `gammal_r`.
- **Risks:** Dense piecewise region logic and reflection for negative x.
- **Study notes:** Heavy segmented approximation on `(0,13.5)`, asymptotic expansion for large x.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_log10l.c`
- **Purpose:** `_Float128` base-10 logarithm.
- **Key symbols/config:** `__ieee754_log10l`; polynomial sets `P/Q`, `R/S`; split constants `L102A/B`, `L10EA/B`.
- **Dependencies:** `__frexpl`, bit macros, `fabsl`.
- **Integration role:** Public `log10l` backend.
- **Risks:** Branch between `log1p`-like and transformed formula; constant-split precision.
- **Study notes:** Cephes-derived piecewise approach with exponent/mantissa decomposition.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_log2l.c`
- **Purpose:** `_Float128` base-2 logarithm.
- **Key symbols/config:** `__ieee754_log2l`; shared coefficient sets with log10 path; constant `LOG2EA`.
- **Dependencies:** `__frexpl`, bit macros.
- **Integration role:** Public `log2l` backend.
- **Risks:** Same regime-split sensitivity as `log10l`.
- **Study notes:** Computes natural-log-like core then rescales to base-2.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_logl.c`
- **Purpose:** `_Float128` natural logarithm with lookup-table acceleration.
- **Key symbols/config:** `__ieee754_logl`; `logtbl[92]`, split `ln2a/ln2b`, polynomial coeffs `l3..l15`.
- **Dependencies:** `__frexpl`, bit-field manipulation, alias macros.
- **Integration role:** Fundamental primitive consumed by many other functions.
- **Risks:** Table indexing from mantissa bits; cancellation around 1.0 special path.
- **Study notes:** Uses `log(t)+log(u/t)` decomposition with fine table spacing.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_powl.c`
- **Purpose:** `_Float128` power function core (`x**y`).
- **Key symbols/config:** `__ieee754_powl`; many constants for split-log/split-exp; integer-parity detection for negative base.
- **Dependencies:** `sqrtl`, `floorl`, `fabsl`, `__scalbnl`, `math-barriers.h`, bit unions.
- **Integration role:** Public `powl` backend and dependency for gamma code paths.
- **Risks:** Complex special-case matrix and overflow/underflow prediction logic.
- **Study notes:** Computes `y*log2(x)` in high/low parts, then reconstructs with exp approximation and scaling.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_rem_pio2l.c`
- **Purpose:** `_Float128` argument reduction by multiples of `pi/2`.
- **Key symbols/config:** `__ieee754_rem_pio2l`; huge `two_over_pi[]` table; constants `PI_2_1`, `PI_2_1t`.
- **Dependencies:** `__kernel_rem_pio2`, bit extraction macros.
- **Integration role:** Core reducer used by trig frontends for large arguments.
- **Risks:** High-precision reduction correctness and limb packing for very large x.
- **Study notes:** Fast small-range branches, general multiword reduction for huge magnitudes.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_remainderl.c`
- **Purpose:** `_Float128` IEEE remainder implementation.
- **Key symbols/config:** `__ieee754_remainderl`; uses `__ieee754_fmodl` and tie-to-even adjustment.
- **Dependencies:** `fabsl`, word macros, `__ieee754_fmodl`.
- **Integration role:** Public `remainderl` backend.
- **Risks:** Halfway-case logic and sign-preserving zero handling.
- **Study notes:** Reduces to `fmod` over `2p`, then adjusts into IEEE remainder interval.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/e_sinhl.c`
- **Purpose:** `_Float128` IEEE sinh core.
- **Key symbols/config:** `__ieee754_sinhl`; constants `shuge`, `ovf_thresh`; sign handled via `h=±0.5`.
- **Dependencies:** `__expm1l`, `__ieee754_expl`, underflow helpers.
- **Integration role:** Public `sinhl` backend.
- **Risks:** Tiny-input signaling and high-range overflow transitions.
- **Study notes:** Piecewise formulas chosen to avoid cancellation for small/moderate magnitudes.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/float128-abi.h`
- **Purpose:** Declares symbol-version baseline for `_Float128` ABI.
- **Key symbols/config:** `FLOAT128_VERSION GLIBC_2.27`, `_M` macro variant.
- **Dependencies:** Used by versioning/link scripts/macros in glibc build.
- **Integration role:** Keeps `_Float128` symbol exposure ABI-stable across releases.
- **Risks:** Incorrect version macro breaks compatibility.
- **Study notes:** Pure ABI metadata header.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/gamma_productl.c`
- **Purpose:** Computes product chain with first-order error estimate for gamma helpers.
- **Key symbols/config:** `__gamma_productl(x, x_eps, n, eps)`; uses split multiplication accumulation.
- **Dependencies:** `mul_splitl.h`, fenv rounding control.
- **Integration role:** Supporting primitive for `gammal_r` large/adjusted ranges.
- **Risks:** Assumes small `x_eps/x`; neglects higher-order terms by design.
- **Study notes:** Tracks both perturbation and multiplication roundoff (`lo/ret`) contributions.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/ieee754.h`
- **Purpose:** Bitfield unions for IEEE float/double/quad formats.
- **Key symbols/config:** `union ieee754_float/double/long_double`, `*_BIAS` macros, endian-conditional layouts.
- **Dependencies:** `bits/endian.h`, `features.h`.
- **Integration role:** Shared low-level representation access across libm/stdlib internals.
- **Risks:** Bitfield layout assumptions are ABI/compiler sensitive.
- **Study notes:** Also exposes `ieee_nan` views for signaling/quiet NaN inspection.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/k_cosl.c`
- **Purpose:** Kernel cosine on reduced interval `[-pi/4, pi/4]`.
- **Key symbols/config:** `__kernel_cosl`; small-angle and table-assisted branches; coefficient sets `COS*`, `SCOS*`, `SSIN*`.
- **Dependencies:** external `__sincosl_table`, `math_private` word macros.
- **Integration role:** Used by higher-level `cosl` after argument reduction.
- **Risks:** Table index derivation and high/low-part recombination precision.
- **Study notes:** Uses `h+l` decomposition to keep polynomial degree moderate.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/k_sincosl.c`
- **Purpose:** Combined kernel sine+cosine on reduced interval.
- **Key symbols/config:** `__kernel_sincosl`; shared polynomial/table strategy; outputs both via pointers.
- **Dependencies:** `__sincosl_table`, underflow helpers, bit macros.
- **Integration role:** Performance path for `sincosl` and internal trig composition.
- **Risks:** Coupled computation increases sensitivity to sign/index bugs.
- **Study notes:** Single decomposition computes both outputs coherently.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/k_sinl.c`
- **Purpose:** Kernel sine on reduced interval.
- **Key symbols/config:** `__kernel_sinl`; polynomial sets `SIN*`, `SSIN*`, `SCOS*`; table-assisted path.
- **Dependencies:** external `__sincosl_table`, underflow helpers.
- **Integration role:** Used by `sinl` after `rem_pio2`.
- **Risks:** Accurate tail handling (`y`, `iy`) is critical near reduction boundaries.
- **Study notes:** Same `h+l` idea as other kernels to reduce approximation error.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/k_tanl.c`
- **Purpose:** Kernel tangent (and cotangent via `iy`) on reduced interval.
- **Key symbols/config:** `__kernel_tanl`; rational approximation `T*/U*`; constants `pio4hi/lo`, `TH`.
- **Dependencies:** `math-underflow.h`, bit unions/macros.
- **Integration role:** Backend for `tanl` around reduced arguments.
- **Risks:** Reciprocal path (`-1/tan`) has cancellation/ulp sensitivity.
- **Study notes:** For near `pi/4`, transforms via `tan(pi/4-y)` for stability.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/ldbl2mpn.c`
- **Purpose:** Converts `_Float128` significand/exponent into GMP limb representation.
- **Key symbols/config:** `__mpn_extract_long_double`; handles normalized/denormal/zero cases; sets sign/exponent.
- **Dependencies:** GMP internals (`gmp.h`, `gmp-impl.h`), `ieee754.h`, `stdbit.h`.
- **Integration role:** Bridge between binary128 floating representation and multiprecision integer routines.
- **Risks:** Limb-size conditional code paths and denormal shifting logic are easy to break.
- **Study notes:** Assumes IEEE854 quad layout; packs mantissa differently for 32-bit vs 64-bit limbs.

