# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/gamma_productl.c

Source group: `group-002744-5e5a5a31ddec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/Makefile`
- **Purpose:** Build wiring for IBM 128-bit `long double` (`-mlong-double-128`) in this sysdeps slice.
- **Important symbols/config:** `long-double-fcts = yes`, `sysdep-CFLAGS += -mlong-double-128`, `ldbl-128ibm-routines`, `ldbl-tests`, per-subdir test additions, per-target `CFLAGS += $(type-ldouble-CFLAGS)`.
- **Dependencies/integration:** Hooks math/stdlib/stdio-common test matrices and long-double variant object generation across libm call sets (`libm-calls`, `calls`, narrow-fns).
- **Risks/study notes:** Build correctness depends on exhaustive routine lists and suffix substitution; missing entries silently skip specialized flags or tests.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_acoshl.c`
- **Purpose:** `__ieee754_acoshl` implementation via region-based formulas around `acosh(x)=log(x+sqrt(x*x-1))`.
- **Important symbols/config:** Thresholds on high-word (`x<1`, `x>=2**56`, `x==1`, `x>2`), constants `one`, `ln2`, alias `libm_alias_finite`.
- **Dependencies/integration:** Uses `ldbl_unpack`, word extraction macros, `__ieee754_logl`, `sqrtl`, `__log1pl`.
- **Risks/study notes:** Branch cut/NaN signaling and magic-bit thresholds are format-specific; any change to IBM-extended unpack semantics is high risk.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_acosl.c`
- **Purpose:** High-accuracy `acosl` with piecewise rational approximations and transformed asin/sqrt forms.
- **Important symbols/config:** Large coefficient sets (`P*`, `Q*`, `rS*`, `sS*`, `pS*`, `qS*`), constants for split `pi/2`, region splits at `0.4375`, `0.5`, `0.625`.
- **Dependencies/integration:** Relies on `sqrtl`, `ldbl_unpack` refinement for extended-precision sqrt correction, `isnan`, `__builtin_fabsl`.
- **Risks/study notes:** Numerically delicate cancellation handling near `|x|≈1`; coefficient integrity and interval guards are critical for ulp behavior.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_asinl.c`
- **Purpose:** `asinl` via low-range rational form and high-range `pi/2 - 2*asin(sqrt((1-x)/2))`.
- **Important symbols/config:** Same `pS/qS` and `rS/sS` families, tiny-input path with underflow/inexact forcing (`math_check_force_underflow`, `math_force_eval`).
- **Dependencies/integration:** Uses `ldbl_high`, `sqrtl`, `__log1pl`-style support indirectly not here, finite alias macro.
- **Risks/study notes:** Correct exception semantics (tiny/inexact/underflow) are intentional; do not “simplify” these paths without conformance checks.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_atan2l.c`
- **Purpose:** Quadrant-aware `atan2l` with full IEEE special-case matrix.
- **Important symbols/config:** Constants `pi_o_4`, `pi_o_2`, `pi`, `pi_lo`, sign encoding `m = 2*sign(x)+sign(y)`, ratio exponent heuristic `k=(iy-ix)>>52`.
- **Dependencies/integration:** Uses unpack/high-word operations and `__atanl`; handles INF/NaN/zero explicitly.
- **Risks/study notes:** Very branch-heavy; small sign/bit mistakes can flip quadrant outputs and break standards corner cases.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_atanhl.c`
- **Purpose:** `atanhl` with split formulas for `|x|<0.5` vs `>=0.5`, including domain checks.
- **Important symbols/config:** `one`, `huge`, tiny threshold `2**-56`, NaN/±1 handling returns NaN/Inf per spec.
- **Dependencies/integration:** Uses `__log1pl`, `fabsl`, `math_check_force_underflow`.
- **Risks/study notes:** Domain boundary and signed-zero behavior are easy regression points; tests around `|x|≈1` matter.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_coshl.c`
- **Purpose:** `coshl` with magnitude-stratified formulas to avoid overflow/cancellation.
- **Important symbols/config:** Ranges by high-word (`0.5*ln2`, `40`, `log(max)`, overflow threshold), constants `one`, `half`, `huge`.
- **Dependencies/integration:** Uses `__expm1l`, `__ieee754_expl`, alias macro.
- **Risks/study notes:** Threshold constants encode format assumptions; mistakes produce premature overflow/underflow or poor relative error.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_exp10l.c`
- **Purpose:** Implements `10^x` as split-exponentials using high/low decomposition of IBM long double.
- **Important symbols/config:** `log10_high`, `log10_low`, bounds via `LDBL_*_10_EXP`, tiny fast-path `|arg|<2^-109`.
- **Dependencies/integration:** Uses `union ibm_extended_long_double`, `__ieee754_expl`, `M_LN10l`.
- **Risks/study notes:** Accuracy depends on split constants and decomposition correctness; boundary constants determine overflow/underflow signaling behavior.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_expl.c`
- **Purpose:** Core `expl` engine using Ziv-style reduction/table method with near-correct rounding strategy.
- **Important symbols/config:** Constant table `C[]` (`himark/lomark`, `M_1_LN2`, `M_LN2_0/1`, polynomial `P1..P6`), table include `t_expl.h`, `unsafe` scaling path.
- **Dependencies/integration:** Uses fenv rounding control (`SET_RESTORE_ROUND`), table lookups, exponent field manipulation via IBM union.
- **Risks/study notes:** Very sensitive to rounding mode and table integrity; low-part scaling/subnormal handling is subtle and high-risk for rare ulp failures.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_fmodl.c`
- **Purpose:** Exact-ish `fmodl` via mantissa extraction plus shift/subtract fixed-point loop.
- **Important symbols/config:** Sign-preserving zero table `Zero[]`, helpers `ldbl_extract_mantissa`/`ldbl_insert_mantissa`, subnormal normalization loops.
- **Dependencies/integration:** Relies on IEEE/IBM bit layout and `IEEE754_DOUBLE_BIAS`; called by remainder-family routines.
- **Risks/study notes:** Comparison logic for unequal-sign low parts is nontrivial; easy place for off-by-one ulp/sign-zero bugs.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_gammal_r.c`
- **Purpose:** ISO C `gammal_r` with sign output, using `lgamma`, products, Stirling expansion, and reflection.
- **Important symbols/config:** `gamma_coeff[]` Bernoulli-derived terms, helper `gammal_positive`, overflow/underflow cutoffs (`x>=172`, `x<=-191`).
- **Dependencies/integration:** Calls `__ieee754_lgammal_r`, `__gamma_productl`, `__ieee754_expl/logl/powl/exp2l`, `__scalbnl`, sin/cos.
- **Risks/study notes:** Reflection formula sign/near-pole behavior is fragile; exp2 scaling and underflow forcing preserve standards semantics.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_hypotl.c`
- **Purpose:** Computes `sqrt(x^2+y^2)` with <1 ulp target via compensated algebra and scaling.
- **Important symbols/config:** Large/small scaling (`±600`, `±1022`), branch on `w=a-b`, special Inf/NaN/sNaN handling.
- **Dependencies/integration:** Uses `ldbl_unpack`, `sqrtl`, underflow helper.
- **Risks/study notes:** Accuracy depends on decomposition identities and scale constants; edge cases include very disparate magnitudes and signaling NaNs.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_ilogbl.c`
- **Purpose:** Returns unbiased exponent classification for long double (`ilogbl`).
- **Important symbols/config:** Handles `FP_ILOGB0`, `FP_ILOGBNAN`, `INT_MAX` for inf; adjusts exponent if high part is power-of-two and low part opposite-sign.
- **Dependencies/integration:** Uses `ldbl_unpack`, `EXTRACT_WORDS64`, and C macros from math headers.
- **Risks/study notes:** IBM double-double quirks around low-part sign materially affect exponent; this is a portability-sensitive file.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_j0l.c`
- **Purpose:** `j0l` and `y0l` Bessel functions with small-argument rational approximations and large-argument asymptotics.
- **Important symbols/config:** Many coefficient tables segmented by `1/x` intervals; utility evaluators `neval`/`deval`; constants `ONEOSQPI`, `TWOOPI`.
- **Dependencies/integration:** Uses `__sincosl`, `__cosl`, `sqrtl`, `__ieee754_logl`, and `__ieee754_j0l` in `y0l`.
- **Risks/study notes:** Table interval dispatch must stay exact; huge coefficient blocks are maintenance-heavy and accidental edits are dangerous.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_j1l.c`
- **Purpose:** `j1l` and `y1l` implementations mirroring `j0l/y0l` style with dedicated approximants.
- **Important symbols/config:** Distinct `J0_2N/J0_2D` (for j1 polynomial form) and large asymptotic P/Q tables; errno hooks for range errors.
- **Dependencies/integration:** Uses `fenv_private`, underflow checks, `__set_errno`, plus `__ieee754_logl` and `__ieee754_j1l` in `y1l`.
- **Risks/study notes:** Error/errno signaling and tiny-argument behavior are standards-visible; verify both numeric and errno outcomes in tests.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_jnl.c`
- **Purpose:** General-order `jnl`/`ynl` using forward recursion, backward recurrence, and asymptotic shortcuts.
- **Important symbols/config:** Sign/parity logic for negative orders, continued-fraction depth criterion (`q1 < 1e17`), overflow-scaling during recurrence.
- **Dependencies/integration:** Calls `__ieee754_j0l/j1l/y0l/y1l`, `__sincosl`, `__ieee754_logl`, errno and underflow helpers.
- **Risks/study notes:** Numerical stability pivots on branch choice (`n<=x` vs `n>x`) and scaling; recurrence overflow protection is subtle.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_lgammal_r.c`
- **Purpose:** `lgammal_r` with sign tracking, piecewise rational approximations for many subintervals, and asymptotic expansion.
- **Important symbols/config:** Extensive coefficient families (`RN*`, `RD*`, `RASY`), constants for anchor points (`lgam* a/b`, `x0a/x0b`, `y0a/y0b`).
- **Dependencies/integration:** Uses `__lgamma_negl`, reflection formula via `sinl`, recursive call on positive side.
- **Risks/study notes:** Huge piecewise map is high cognitive load; interval boundary mistakes or coefficient drift can introduce localized spikes.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_log10l.c`
- **Purpose:** Base-10 log using Cephes-style split (near-1 `log1p` form vs transformed `z` form).
- **Important symbols/config:** Polynomial sets `P/Q` and `R/S`, constants `L102A/B` and `L10EA/B` for compensated combination.
- **Dependencies/integration:** Uses `__frexpl`, bit-domain checks for zero/negative/inf/nan.
- **Risks/study notes:** Final compensated summation order is deliberate for precision; do not reorder casually.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_log2l.c`
- **Purpose:** Base-2 log, parallel structure to `log10l` but with log2 scaling constants.
- **Important symbols/config:** Same `P/Q`, `R/S`; constant `LOG2EA`; near-1 and transformed branches.
- **Dependencies/integration:** Uses `__frexpl` and IEEE domain checks.
- **Risks/study notes:** Shared approximation structure suggests cross-file consistency checks with `log10l` after refactors.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_logl.c`
- **Purpose:** Natural log with lookup-table reduction (`logtbl`) and high-order local polynomial on tiny residual.
- **Important symbols/config:** `logtbl[92]`, split `ln2a/ln2b`, epsilon guard `ldbl_epsilon`, near-1 direct path.
- **Dependencies/integration:** Uses `ldbl_high`, scaling/subnormal handling (`__scalbnl`), shared by many libm routines.
- **Risks/study notes:** Table index computation and extended-format exponent handling are critical; this is a central dependency hotspot.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_powl.c`
- **Purpose:** `powl` via `y*log2(x)` decomposition then reconstructed exponential, with exhaustive special-case logic.
- **Important symbols/config:** Region constants (`bp`, `dp_h/l`, `LN/LD`, `PN/PD`, `lg2_h/l`, thresholds), integer-parity detection for negative bases.
- **Dependencies/integration:** Uses `ldbl_unpack/high`, `sqrtl`, `floorl`, `__scalbnl`, underflow checks, alias macro.
- **Risks/study notes:** Extremely complex corner-case matrix (NaN/Inf/±0/odd integer exponents); regression risk is high without broad conformance tests.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_rem_pio2l.c`
- **Purpose:** Argument reduction to `y[0]+y[1] = x - n*pi/2` for trig kernels.
- **Important symbols/config:** Massive `two_over_pi[]` table, split constants `PI_2_1`/`PI_2_1t`, dispatch between small and large argument paths.
- **Dependencies/integration:** Calls `__kernel_rem_pio2`; uses IBM mantissa extraction helpers to feed 24-bit chunks.
- **Risks/study notes:** Core correctness dependency for trig functions; bit-splitting and table integrity are non-negotiable.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_remainderl.c`
- **Purpose:** IEEE remainder (`x - nearestint(x/p)*p`) built atop `fmodl` and tie-to-even adjustments.
- **Important symbols/config:** Sign/abs normalization, half-`p` comparisons, exact-zero return preservation.
- **Dependencies/integration:** Uses `__ieee754_fmodl`; packed-word logic for edge comparisons.
- **Risks/study notes:** Tie handling and signed zero are easy to break; verify with half-integer quotient tests.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_sinhl.c`
- **Purpose:** `sinhl` piecewise implementation for small/moderate/large magnitudes with overflow-safe formulas.
- **Important symbols/config:** Uses sign factor `h=±0.5`, thresholds at `40`, `log(max)`, overflow limit.
- **Dependencies/integration:** Uses `__expm1l`, `__ieee754_expl`, underflow forcing.
- **Risks/study notes:** Small-x exactness and overflow-threshold behavior are standards-sensitive.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/e_sqrtl.c`
- **Purpose:** Accurate `sqrtl` for IBM double-double long double using refined iteration and scaling.
- **Important symbols/config:** Custom union `mynumber`, constants `t512/tm256/two54/twom54`, Newton refinement after double seed.
- **Dependencies/integration:** Calls `__ieee754_sqrt` (double) and recursively handles subnormal-like scaling.
- **Risks/study notes:** Bit-level exponent/mantissa manipulations are format-specific; negative input NaN-generation path intentionally uses invalid operation.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/gamma_productl.c`
- **Purpose:** Helper to compute product terms and first-order relative error estimate for gamma routines.
- **Important symbols/config:** Returns `R` with `*eps` approximating accumulated `x_eps/(x+i)` terms.
- **Dependencies/integration:** Used by `e_gammal_r.c` in interval shifts.
- **Risks/study notes:** Comment explicitly notes missing multiplication error estimates (`FIXME`), so error accounting is partial by design.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/ieee754.h`
- **Purpose:** Bitfield unions for IEEE float/double/quad and IBM extended long double representations.
- **Important symbols/config:** `union ieee754_float/double`, optional `ieee854_long_double`, `union ibm_extended_long_double`, endian-dependent layouts.
- **Dependencies/integration:** Foundational header for all low-level extraction/insertion logic in this directory.
- **Risks/study notes:** Any ABI/layout mismatch breaks math core; this is architecture/compiler-ABI sensitive.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/k_cosl.c`
- **Purpose:** Kernel cosine on reduced interval, combining small-angle polynomial and table-assisted decomposition.
- **Important symbols/config:** Coeff sets `SCOS*`, `COS*`, `SSIN*`; table `__sincosl_table`; index quantization from exponent bits.
- **Dependencies/integration:** Consumed by top-level trig after `rem_pio2`; relies on `ldbl_high/unpack` style bit ops.
- **Risks/study notes:** Table index arithmetic is intricate; tiny off-by-one errors can cause large local error spikes.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/k_sincosl.c`
- **Purpose:** Combined kernel sine/cosine computation for efficiency and shared reduction path.
- **Important symbols/config:** Same polynomial families as `k_sinl/k_cosl`; outputs via pointers `sinx/cosx`; `iy` controls tail usage.
- **Dependencies/integration:** Uses `__sincosl_table`; likely backend for public `sincosl`.
- **Risks/study notes:** Dual-output consistency is critical (phase relationship); verify against standalone kernel outputs.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/k_sinl.c`
- **Purpose:** Kernel sine on reduced interval with polynomial or table-assisted split `x=h+l`.
- **Important symbols/config:** `SIN*` and `SSIN*`, `SCOS*`, shared `__sincosl_table`, optional correction path with `iy`.
- **Dependencies/integration:** Pairs with `e_rem_pio2l` and top-level `sinl`.
- **Risks/study notes:** Underflow forcing for tiny inputs and sign restoration paths are subtle standards details.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/k_tanl.c`
- **Purpose:** Kernel tangent / cotangent (`iy` switch) on reduced interval.
- **Important symbols/config:** Rational approximation coefficients `T*`,`U*`, transform near `pi/4` via `pio4hi/pio4lo`, reciprocal-correction branch for `iy != 1`.
- **Dependencies/integration:** Used after argument reduction in `tanl`; uses `ldbl_high` and underflow helpers.
- **Risks/study notes:** Reciprocal branch for `-1/tan` is numerically sensitive; boundary near `0.67433` and `pi/4` is key test region.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/ldbl2mpn.c`
- **Purpose:** Converts IBM extended long double into GMP limb representation for multiprecision workflows.
- **Important symbols/config:** `__mpn_extract_long_double`, `EXTRA_INTERNAL_PRECISION`, handling sign-different hi/lo parts, denormal normalization.
- **Dependencies/integration:** Uses GMP internals (`gmp.h`, `gmp-impl.h`) and `ieee754.h`; likely used by strtod/printf-style numeric conversions.
- **Risks/study notes:** Limb packing and denormal handling are architecture-width dependent (`32/64` limb branches); any bit-shift bug corrupts decimal conversion correctness.

