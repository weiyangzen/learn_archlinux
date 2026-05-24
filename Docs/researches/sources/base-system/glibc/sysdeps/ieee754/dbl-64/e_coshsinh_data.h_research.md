# Research: sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_coshsinh_data.h

Source group: `group-002728-b539f94c4bab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/branred.c`
- **Purpose:** Implements `__branred`, a high-accuracy range reducer for trig paths: `x = n*(pi/2) + (a+aa)`, with `|a+aa| < pi/4`, returning `n mod 4`.
- **Important symbols/config:** Uses double-splitting (`split`), table chunks of `2/pi` (`toverp`), and constants (`tm600`, `t576`, `tm24`, `hp0/hp1`, `mp1/mp2`) from `branred.h`; heavy use of compensated summation.
- **Dependencies:** `endian.h`, `mydefs.h`, `branred.h`, `math_private.h`, `fabs`.
- **Integration role:** Core argument reduction primitive used by IBM AML trig implementations to preserve quadrant and remainder precision.
- **Risks:** Endianness/bit-layout assumptions (`mynumber`, `HIGH_HALF`), magic exponent math (`(k-450)/24`), and delicate cancellation paths can break on non-IEEE behavior.
- **Study notes:** Trace in two phases (`x1`, `x2`), then merge (`sum1/sum2`, `b1/b2`) and final multiply by split `pi/2` constants.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/branred.h`
- **Purpose:** Defines constants/tables for `branred` argument reduction.
- **Important symbols/config:** Endian-specific `mynumber` constants (`t576`, `tm600`, `big`, `hp0`, etc.), `toverp[75]` (base-24 digits of `2/pi`), `split = CN`.
- **Dependencies:** `dla.h` for `CN`, `mynumber` type from surrounding math headers.
- **Integration role:** Data contract for `branred.c`; correctness depends on exact bit patterns.
- **Risks:** Wrong endianness macro selection (`BIG_ENDI`/`LITTLE_ENDI`) corrupts constants silently.
- **Study notes:** Verify `toverp` indexing logic matches `k+i` window in reducer.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/dbl2mpn.c`
- **Purpose:** Converts IEEE-754 `double` to GMP-like limb representation (`__mpn_extract_double`) for high-precision decimal/binary conversion workflows.
- **Important symbols/config:** Handles normalized vs denormal vs zero; sets sign/exponent out-params; conditional logic for `BITS_PER_MP_LIMB` 32 vs 64.
- **Dependencies:** `gmp.h`, `gmp-impl.h`, `ieee754.h`, `float.h`, `stdbit.h`.
- **Integration role:** Bridge between binary64 and multi-precision integer code in libc internals.
- **Risks:** Relies on bitfield layout (`union ieee754_double`) and exact leading-zero normalization math.
- **Study notes:** Denormal branch is key: explicit left-shift normalization and exponent correction.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/ddcoremath.h`
- **Purpose:** Inline double-double arithmetic toolkit used by correctly-rounded CORE-MATH-derived functions.
- **Important symbols/config:** `fasttwosum`, `twosum`, `muldd*`, `adddd`, polynomial evaluators (`polydd*`, `polyd`); assumes IEEE round-to-nearest and FMA quality.
- **Dependencies:** `fabs`, `fma`, glibc branch hints (`__glibc_likely`).
- **Integration role:** Shared numerical kernel for `acosh`, `atanh`, `gamma`, etc.
- **Risks:** Preconditions (e.g., magnitude ordering for FastTwoSum variants) are subtle; swapping variants changes rounding behavior.
- **Study notes:** Track which routines are “fast” vs safer (`sumdd` vs `fastsum`, `muldd_acc` vs `muldd2`).

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/dla.h`
- **Purpose:** Macro-based double-length arithmetic (Dekker/Veltkamp style) for legacy IBM AML code.
- **Important symbols/config:** `CN` splitter; exact-ish ops macros `EADD/ESUB/EMULV/MUL12`, double-double ops `ADD2/SUB2/MUL2/DIV2` and slower accurate forms `ADD2A/SUB2A`.
- **Dependencies:** `math.h`; optional `__FP_FAST_FMA` for `DLA_FMS`.
- **Integration role:** Foundational numeric macros for several classic libm routines.
- **Risks:** Macro side effects/order-of-evaluation; assumes IEEE rounding behavior and caller-provided temp vars.
- **Study notes:** Prefer reading expanded algebra for each macro when debugging error bounds.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_acos.c`
- **Purpose:** Stub redirect; actual implementation lives in `e_asin.c`.
- **Important symbols/config:** Comment-only file.
- **Dependencies:** None in this file.
- **Integration role:** Keeps source layout/compatibility while sharing implementation unit.
- **Risks:** Easy to miss if searching by filename only.
- **Study notes:** Review `__ieee754_acos` inside `e_asin.c`.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_acosh.c`
- **Purpose:** Correctly-rounded `acosh` (binary64), CORE-MATH derived with fast path + refine/database fallback.
- **Important symbols/config:** `as_acosh_one`, `as_acosh_refine`, `as_acosh_database`; piecewise regions by bit thresholds; table-driven log reconstruction (`B`, `r1/r2`, `l1/l2`, `c`).
- **Dependencies:** `math_config.h`, `s_asincosh_data.h`, `ddcoremath.h`, `libm-alias-finite.h`.
- **Integration role:** Modern high-accuracy replacement path for `acosh`.
- **Risks:** Very branch-sensitive thresholds; correctness depends on conservative `eps` bounds and database hits for hard-to-round cases.
- **Study notes:** Follow three layers: coarse approx, interval check (`lb==ub`), then refine path.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_asin.c`
- **Purpose:** IBM AML implementations of `__ieee754_asin` and `__ieee754_acos`, table/polynomial segmented approximations.
- **Important symbols/config:** Region dispatch by high-word masks; tables `asncs`, `inroot`, `powtwo`; constants `hp0/hp1`; manual sqrt refinement near `|x|≈1`.
- **Dependencies:** `asincos.tbl`, `root.tbl`, `powtwo.tbl`, `mydefs.h`, `math_private.h`.
- **Integration role:** Legacy high-performance trig inverse kernels with sub-ULP targets (~0.5 ULP claimed).
- **Risks:** Dense magic indexing and bit manipulations; difficult to maintain or retune.
- **Study notes:** Map each interval to table stride and polynomial degree before modifying.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_atan2.c`
- **Purpose:** IBM AML `atan2` with careful special-case handling and quadrant-correct approximations.
- **Important symbols/config:** `signArctan2`, exact arithmetic macros (`EMULV`, `EADD`, `ESUB`), region splits by ratio and sign quadrants, constants from `atnat2.h`/`uatan.tbl`.
- **Dependencies:** `dla.h`, `mydefs.h`, `uatan.tbl`, `atnat2.h`, fenv headers.
- **Integration role:** Main `__ieee754_atan2` used by libm alias layer.
- **Risks:** Explicit round-mode forcing and underflow forcing logic; many special-case branches for NaN/Inf/zero signs.
- **Study notes:** Read by four geometric cases (x>0/ x<0, |y|<|x| etc.) to understand formula switches.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_atanh.c`
- **Purpose:** Correctly-rounded `atanh` (binary64), CORE-MATH style with near-zero special approximation and refine/database fallback.
- **Important symbols/config:** `as_atanh_zero`, `as_atanh_refine`, `as_atanh_database`; special underflow helper `__math_check_uflow_zero_lt`; table-driven log transform for general region.
- **Dependencies:** `math_config.h`, `s_atanh_data.h`, `ddcoremath.h`.
- **Integration role:** High-accuracy `__ieee754_atanh` with finite alias.
- **Risks:** Tiny-argument thresholds and sign-propagation are delicate; fallback database is correctness-critical for tie cases.
- **Study notes:** Compare small-|x| polynomial branch vs `(1+x)/(1-x)` log-based branch.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_cosh.c`
- **Purpose:** Correctly-rounded `cosh` for binary64 with staged approximations and accurate fallback.
- **Important symbols/config:** `kernel` split by |x| ranges, helper `as_exp_accurate`, `as_cosh_zero`, database correction; shared tables `T0/T1`, `CH/CL/DB`.
- **Dependencies:** `ddcoremath.h`, `e_cosh_data.h`, `e_coshsinh_data.h`, `math_config.h`, alias/versioning headers.
- **Integration role:** Public `cosh`/`__ieee754_cosh` implementation with ABI symbol management.
- **Risks:** Large-|x| overflow boundaries and double-double reconstruction around hard-to-round points.
- **Study notes:** Understand three magnitude regimes: tiny polynomial, mid exp(+/-x), large exp(x)-dominant.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_cosh_data.c`
- **Purpose:** Data tables for `cosh` polynomial coeffs and exceptional database corrections.
- **Important symbols/config:** `__cosh_data_ch`, `__cosh_data_cl`, `__cosh_data_db[21][3]`.
- **Dependencies:** `e_cosh_data.h`.
- **Integration role:** Isolates constants from algorithm source for reuse and clarity.
- **Risks:** Any coefficient drift breaks error proofs.
- **Study notes:** `db` triples are exact-input correction entries `(x, main, tweak)`.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_cosh_data.h`
- **Purpose:** Extern declarations/macros exposing cosh data arrays.
- **Important symbols/config:** `CH`, `CL`, `DB` macros map to hidden symbols.
- **Dependencies:** glibc `attribute_hidden` conventions.
- **Integration role:** Header contract for `e_cosh.c`.
- **Risks:** Minimal; mostly linkage consistency.
- **Study notes:** Keep macro aliases synchronized with data symbol names.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_coshsinh_data.c`
- **Purpose:** Shared exp-table fragments used by `cosh`/`sinh` implementations.
- **Important symbols/config:** `__sinhcosh_t0[][2]`, `__sinhcosh_t1[][2]` storing high/low split values.
- **Dependencies:** None beyond compilation unit includes.
- **Integration role:** Enables accurate reconstruction of exponentials with split constants.
- **Risks:** Large static tables are error-prone to regenerate manually.
- **Study notes:** Pairs look like `(low_correction, high_value)` for tabulated `2^(k/N)` pieces.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_coshsinh_data.h`
- **Purpose:** Declarations/macros for shared sinh/cosh tables.
- **Important symbols/config:** `T0`, `T1` macro aliases.
- **Dependencies:** hidden visibility convention.
- **Integration role:** Included by `e_cosh.c` (and likely `e_sinh.c` in adjacent sources).
- **Risks:** Low.
- **Study notes:** Check table dimensions before vectorization/refactors.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_exp.c`
- **Purpose:** Main double `exp` implementation using table-based reduction and polynomial correction.
- **Important symbols/config:** `N=1<<EXP_TABLE_BITS`, shared `__exp_data` constants, `specialcase` for overflow/underflow and subnormal rounding.
- **Dependencies:** `math_config.h`, barriers/narrow-eval helpers, alias/versioning macros.
- **Integration role:** Core `exp` entry used broadly by libm and other functions.
- **Risks:** Subnormal handling and non-nearest rounding correctness depend on `specialcase` path.
- **Study notes:** Key equation: `exp(x)=2^(k/N)*exp(r)` with table `T[idx]` + polynomial.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_exp10.c`
- **Purpose:** Double `10^x` implementation, structurally parallel to `exp/exp2`.
- **Important symbols/config:** bounds (`OFlowBound`, `UFlowBound`), reduction with `invlog10_2N`, shared table `__exp_data.tab`, dedicated `exp10_poly`.
- **Dependencies:** `math_config.h`, barriers/narrow-eval, alias headers.
- **Integration role:** Implements `exp10`/`__ieee754_exp10`.
- **Risks:** Boundary constants and special-case scaling are easy to mis-tune.
- **Study notes:** Reduction is in base-2 domain, then reconstructed as `(1+y)*2^(k/N)`.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_exp2.c`
- **Purpose:** Double `2^x` implementation using same architecture as `exp`.
- **Important symbols/config:** `Shift`, `exp2_poly`, shared table `T`, `specialcase` for extremal exponents.
- **Dependencies:** `math_config.h`, barriers/narrow-eval, alias/versioning.
- **Integration role:** Implements `exp2` and alias wiring.
- **Risks:** Handling around `x≈-1075` and overflow edges in non-default rounding.
- **Study notes:** Simplified reduction (`x = k/N + r`) avoids ln2 multiplications.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_exp_data.c`
- **Purpose:** Central constant blob (`__exp_data`) shared by `exp`, `exp2`, `exp10`, and `pow`.
- **Important symbols/config:** inverse logs, split `-ln2/N` hi/lo, rounding shift, polynomial coeff arrays, large lookup `tab`.
- **Dependencies:** `math_config.h` layout/struct definitions.
- **Integration role:** Single source of numeric parameters for multiple transcendental kernels.
- **Risks:** Compile-time config (`EXP_TABLE_BITS`, poly orders) must stay consistent with consuming code assumptions.
- **Study notes:** Table entries are packed as tail/high-bit-pattern pairs.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_fmod.c`
- **Purpose:** Modern bitwise/modular `fmod` with optimized exponent-difference reduction.
- **Important symbols/config:** fast path when exponents close, wide-step modular reduction, helpers like `get_mantissa`, `make_double`, `stdc_leading_zeros`.
- **Dependencies:** `math_config.h`, alias/versioning headers.
- **Integration role:** Implements `fmod`/`__ieee754_fmod` with explicit NaN/EDOM behavior.
- **Risks:** Subnormal and denormalized divisor paths are complex; integer arithmetic invariants are critical.
- **Study notes:** Algorithm works in integer mantissa/exponent space, not via repeated floating operations.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_gamma_r.c`
- **Purpose:** Correctly-rounded `gamma_r` (`tgamma` core with sign output), CORE-MATH derived and highly piecewise.
- **Important symbols/config:** Large helper set (`as_logd`, `as_expd`, `as_sinpid`, `as_lgamma_asym`, `as_tgamma_accurate`, database); extensive polynomial/table constants.
- **Dependencies:** `math_config.h`, `ddcoremath.h`, `array_length.h`.
- **Integration role:** High-precision gamma implementation handling poles, reflection, asymptotics, and overflow/underflow edge cases.
- **Risks:** Very high complexity; tiny bound mis-estimates or table errors can break correct rounding.
- **Study notes:** Separate mentally into regimes: near 0, negative reflection, moderate, large asymptotic, integer exact cases.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_hypot.c`
- **Purpose:** Binary64 `hypot` with scaling and Borges-inspired correction; FMA-aware kernel.
- **Important symbols/config:** thresholds `LARGE_VAL`, `TINY_VAL`, `SCALE`, `EPS`; `kernel` chooses FMA formula or correction formula.
- **Dependencies:** `math_private.h`, underflow helpers, alias/versioning.
- **Integration role:** Public `hypot` implementation with robust special-case and errno behavior.
- **Risks:** Underflow/overflow scaling and rounding-mode interactions near tiny/huge boundaries.
- **Study notes:** Primary strategy is safe scaling + stable squared-sum computation.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_ilogb.c`
- **Purpose:** Stub indicating implementation is in `w_ilogb.c`.
- **Important symbols/config:** Comment-only indirection.
- **Dependencies:** None in-file.
- **Integration role:** Source organization pointer.
- **Risks:** Low; only discoverability.
- **Study notes:** Inspect wrapper file for real behavior.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_j0.c`
- **Purpose:** `j0` and `y0` Bessel functions (Sun-derived), with small-argument rational approximations and large-argument asymptotics.
- **Important symbols/config:** main funcs `__ieee754_j0`, `__ieee754_y0`; helpers `pzero`, `qzero`; many interval-specific coefficient sets.
- **Dependencies:** `math_private.h`, `math-barriers.h`, trig/log helpers.
- **Integration role:** Legacy special-function core for order-0 Bessel.
- **Risks:** Many polynomial tables and branch thresholds; cancellation handling around `sin/cos` combinations is delicate.
- **Study notes:** For large x, formulas are expressed via `sin(x)±cos(x)` with `cos(2x)` fallback to reduce cancellation.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_j1.c`
- **Purpose:** `j1` and `y1` Bessel functions (Sun-derived), analogous structure to `e_j0.c`.
- **Important symbols/config:** `__ieee754_j1`, `__ieee754_y1`, asymptotic helpers `pone`, `qone` with interval-specific tables.
- **Dependencies:** `math_private.h`, underflow/narrow-eval/errno handling.
- **Integration role:** Order-1 Bessel kernel used directly and by higher-order recursion.
- **Risks:** Tiny-x underflow/errno behavior and asymptotic branch precision.
- **Study notes:** Compare coefficient families (`pr*`,`ps*`,`qr*`,`qs*`) by reciprocal-interval ranges.

## FILE: `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_jn.c`
- **Purpose:** General-order Bessel `jn/yn` using base `j0/j1/y0/y1` plus forward/backward recurrences.
- **Important symbols/config:** sign/parity transforms for negative `n`/`x`; continued-fraction setup for backward recurrence when `n>x`; large-x trigonometric asymptotics.
- **Dependencies:** `__ieee754_j0/j1/y0/y1`, `math_private.h`, fenv/underflow helpers.
- **Integration role:** Extends order-0/1 kernels to arbitrary integer order.
- **Risks:** Recurrence scaling/overflow control and loss of significance in extreme regimes.
- **Study notes:** Understand selection logic: forward recursion when `n<=x`, backward continued fraction when `n>x`.

