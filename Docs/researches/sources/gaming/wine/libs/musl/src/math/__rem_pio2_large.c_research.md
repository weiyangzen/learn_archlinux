# Research: sources/gaming/wine/libs/musl/src/math/__rem_pio2_large.c

Source group: `group-020179-3038ad1286ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/musl/src/math/__cos.c`
- **Purpose/role:** Double-precision cosine kernel on reduced range `[-pi/4, pi/4]`; used by top-level trig (`cos`, `sin` via quadrant logic).
- **Key symbols/deps:** Coefficients `C1..C6`, compensated formula `w + (((1-w)-hz) + (z*r-x*y))`; depends on `libm.h`, `double_t`.
- **Risks/study notes:** Accuracy relies on caller-supplied reduced argument and tail `y`; sensitive to excess-precision behavior and exact rearrangement.

### FILE: `sources/gaming/wine/libs/musl/src/math/__cosdf.c`
- **Purpose/role:** Fast float-oriented cosine kernel using `double` math for a reduced argument.
- **Key symbols/deps:** Polynomial `C0..C4`, tiny-argument shortcut; depends on `libm.h`.
- **Risks/study notes:** Valid only for small reduced `x`; callers must do argument reduction correctly.

### FILE: `sources/gaming/wine/libs/musl/src/math/__expo2.c`
- **Purpose/role:** Overflow-safe helper computing approximately `exp(x)/2` for large `x` (double).
- **Key symbols/deps:** Constants `k=2043`, `kln2`; constructs scaling via `INSERT_WORDS`; depends on `exp`.
- **Risks/study notes:** Designed for directed-rounding correctness and overflow-path handling; wrong `k`/`kln2` tuning would break edge behavior.

### FILE: `sources/gaming/wine/libs/musl/src/math/__expo2f.c`
- **Purpose/role:** Float analogue of `__expo2` for large-argument `expf`-family overflow paths.
- **Key symbols/deps:** `k=235`, `kln2`, `SET_FLOAT_WORD`, `expf`.
- **Risks/study notes:** Same rounding/overflow sensitivity as double version; tightly coupled to float exponent limits.

### FILE: `sources/gaming/wine/libs/musl/src/math/__fpclassify.c`
- **Purpose/role:** Bit-level classification helper (`_dclass`) for `double` into `FP_*` classes.
- **Key symbols/deps:** Exponent/mantissa tests via union punning; depends on `<math.h>`, `<stdint.h>`.
- **Risks/study notes:** Assumes IEEE-754 layout; non-IEEE targets would not match.

### FILE: `sources/gaming/wine/libs/musl/src/math/__fpclassifyf.c`
- **Purpose/role:** Float classifier (`_fdclass`) returning `FP_SUBNORMAL/FP_ZERO/FP_NAN/...`.
- **Key symbols/deps:** 8-bit exponent decode and mantissa checks.
- **Risks/study notes:** Same IEEE layout dependence.

### FILE: `sources/gaming/wine/libs/musl/src/math/__math_divzero.c`
- **Purpose/role:** Canonical helper to raise divide-by-zero and return signed infinity (double).
- **Key symbols/deps:** `fp_barrier(sign ? -1 : 1) / 0.0`; depends on `libm.h`.
- **Risks/study notes:** Relies on barrier to preserve exception behavior under optimization.

### FILE: `sources/gaming/wine/libs/musl/src/math/__math_divzerof.c`
- **Purpose/role:** Float variant of divide-by-zero signaling helper.
- **Key symbols/deps:** `fp_barrierf(...)/0.0f`.
- **Risks/study notes:** Same optimizer/exception sensitivity.

### FILE: `sources/gaming/wine/libs/musl/src/math/__math_invalid.c`
- **Purpose/role:** Canonical invalid-operation generator (NaN) for domain errors in double paths.
- **Key symbols/deps:** `(x-x)/(x-x)` pattern.
- **Risks/study notes:** Exception semantics depend on IEEE invalid flag behavior.

### FILE: `sources/gaming/wine/libs/musl/src/math/__math_invalidf.c`
- **Purpose/role:** Float invalid-operation helper for NaN/domain signaling.
- **Key symbols/deps:** `(x-x)/(x-x)` with `float`.
- **Risks/study notes:** Same as double version.

### FILE: `sources/gaming/wine/libs/musl/src/math/__rem_pio2.c`
- **Purpose/role:** Core double argument reduction `x -> y0+y1`, returns quadrant multiple `n`.
- **Key symbols/deps:** Multi-path reduction (small/medium/large), constants `invpio2`, `pio2_*`; calls `__rem_pio2_large`.
- **Risks/study notes:** Critical correctness hotspot for all trig; cancellation near multiples of `pi/2` and rounding-mode branches are delicate.

### FILE: `sources/gaming/wine/libs/musl/src/math/__rem_pio2_large.c`
- **Purpose/role:** High-precision reduction engine for very large arguments using 24-bit chunk arithmetic.
- **Key symbols/deps:** Huge `ipio2[]` table, `PIo2[]`, recomputation loop, `prec` modes.
- **Risks/study notes:** Table integrity and chunk arithmetic are mission-critical; off-by-one in carry/recompute logic causes global trig drift.

### FILE: `sources/gaming/wine/libs/musl/src/math/__rem_pio2f.c`
- **Purpose/role:** Float front-end reduction to `[-pi/4,pi/4]`, uses double internals for accuracy.
- **Key symbols/deps:** Medium fast path via `fp_barrier`+`toint`; large path delegates to `__rem_pio2_large`.
- **Risks/study notes:** Directed-rounding corrections near `±pi/4` boundaries are easy regression points.

### FILE: `sources/gaming/wine/libs/musl/src/math/__sin.c`
- **Purpose/role:** Double sine kernel on reduced range.
- **Key symbols/deps:** Coefficients `S1..S6`, optional tail correction via `iy`.
- **Risks/study notes:** Caller must preserve `-0` semantics externally; accuracy hinges on reduced argument quality.

### FILE: `sources/gaming/wine/libs/musl/src/math/__sindf.c`
- **Purpose/role:** Float-optimized sine kernel with double intermediates.
- **Key symbols/deps:** `S1..S4`, tiny-range shortcut and split polynomial evaluation.
- **Risks/study notes:** Valid only for reduced arguments; performance-oriented split may obscure numerical reasoning.

### FILE: `sources/gaming/wine/libs/musl/src/math/__tan.c`
- **Purpose/role:** Double tangent kernel for reduced range; also computes `-1/tan` when requested.
- **Key symbols/deps:** `T[13]` coefficients, big-argument transform near `pi/4`, reciprocal refinement path.
- **Risks/study notes:** Reciprocal branch precision and `pi/4` transition are sensitive; `odd` flag misuse would flip semantics.

### FILE: `sources/gaming/wine/libs/musl/src/math/__tandf.c`
- **Purpose/role:** Float tangent kernel using double math and parallelized polynomial split.
- **Key symbols/deps:** `T[]` constants, returns `odd ? -1/r : r`.
- **Risks/study notes:** Accuracy budget assumes reduced input and specific split structure.

### FILE: `sources/gaming/wine/libs/musl/src/math/acos.c`
- **Purpose/role:** Double `acos` with piecewise formulas (`|x|<0.5`, `x>0.5`, `x<-0.5`).
- **Key symbols/deps:** Rational helper `R(z)` shared with `asin`, constants `pio2_hi/lo`, `math_error`.
- **Risks/study notes:** Domain/error handling and cancellation compensation near `|x|≈1` are key.

### FILE: `sources/gaming/wine/libs/musl/src/math/acosf.c`
- **Purpose/role:** Float `acosf` counterpart.
- **Key symbols/deps:** Float coefficients `pS*/qS*`, bit-masked `df` truncation for correction term.
- **Risks/study notes:** Uses `M_PI`/`M_PI_2`; precision around endpoints and domain errors is critical.

### FILE: `sources/gaming/wine/libs/musl/src/math/acosh.c`
- **Purpose/role:** Double inverse hyperbolic cosine with region-specific stable formulas.
- **Key symbols/deps:** Uses `log1p`, `sqrt`, `log`; `FLT_EVAL_METHOD` may remap `sqrt` to `sqrtl`.
- **Risks/study notes:** Domain `x<1` delegated to called functions; comments note up to ~2 ulp near `[1,1.125]`.

### FILE: `sources/gaming/wine/libs/musl/src/math/acoshf.c`
- **Purpose/role:** Float `acoshf` with branch formulas mirroring double version.
- **Key symbols/deps:** Bit-threshold branches, `log1pf/logf/sqrtf`.
- **Risks/study notes:** Domain invalid handling implicit through called ops; boundary constants must match float range assumptions.

### FILE: `sources/gaming/wine/libs/musl/src/math/asin.c`
- **Purpose/role:** Double `asin` with rational approximation and transform for `|x|>=0.5`.
- **Key symbols/deps:** Same `R(z)` coefficient set as `acos`; `math_error` on domain violation.
- **Risks/study notes:** Underflow/inexact conditioning for tiny inputs and sign handling at `|x|=1` are subtle.

### FILE: `sources/gaming/wine/libs/musl/src/math/asinf.c`
- **Purpose/role:** Float `asinf` implementation with analogous piecewise strategy.
- **Key symbols/deps:** Float rational coefficients; bit-hack truncation `*(unsigned int*)&f`.
- **Risks/study notes:** Strict-aliasing-sensitive idiom (`reinterpret via pointer`) may be compiler-fragile outside expected settings.

### FILE: `sources/gaming/wine/libs/musl/src/math/asinh.c`
- **Purpose/role:** Double `asinh` with magnitude-dependent stable formulas.
- **Key symbols/deps:** Branches on exponent field; uses `log`, `log1p`, `sqrt`, `FORCE_EVAL`.
- **Risks/study notes:** Tiny-input path intentionally raises inexact; approximation error note in mid range.

### FILE: `sources/gaming/wine/libs/musl/src/math/asinhf.c`
- **Purpose/role:** Float `asinhf` equivalent.
- **Key symbols/deps:** Similar branch thresholds in float exponent space.
- **Risks/study notes:** Same inexact/underflow signaling considerations.

### FILE: `sources/gaming/wine/libs/musl/src/math/atan.c`
- **Purpose/role:** Double `atan` via interval reduction plus polynomial.
- **Key symbols/deps:** `atanhi/atanlo`, `aT[]`, subnormal underflow forcing.
- **Risks/study notes:** Range partition constants and sign restoration are critical for low-ulp behavior.

### FILE: `sources/gaming/wine/libs/musl/src/math/atan2.c`
- **Purpose/role:** Double `atan2` with full IEEE quadrant/special-case matrix.
- **Key symbols/deps:** Uses `atan`, `pi`, `pi_lo`, bit-sign encoding `m`.
- **Risks/study notes:** Signed zero and infinity branch correctness drives standards conformance.

### FILE: `sources/gaming/wine/libs/musl/src/math/atan2f.c`
- **Purpose/role:** Float `atan2f` counterpart.
- **Key symbols/deps:** Float `pi/pi_lo`, `atanf`, bitwise quadrants.
- **Risks/study notes:** Same special-case matrix; threshold `0x1p26` for ratio overflow path.

### FILE: `sources/gaming/wine/libs/musl/src/math/atanf.c`
- **Purpose/role:** Float `atanf` with piecewise argument reduction and compact polynomial.
- **Key symbols/deps:** `atanhi/atanlo`, `aT[]`, `FORCE_EVAL` for tiny/subnormal cases.
- **Risks/study notes:** Lower-order polynomial means tighter dependence on reduction quality.

### FILE: `sources/gaming/wine/libs/musl/src/math/atanh.c`
- **Purpose/role:** Double `atanh` using `log1p` formulations to avoid cancellation.
- **Key symbols/deps:** Magnitude branches, `fp_barrier`, underflow signaling, `errno=ERANGE` for infinities.
- **Risks/study notes:** Domain `|x|>=1` behavior flows through log path; tiny branch deliberately triggers floating exceptions.

### FILE: `sources/gaming/wine/libs/musl/src/math/atanhf.c`
- **Purpose/role:** Float `atanhf` analogue.
- **Key symbols/deps:** Float thresholds and same `log1pf` strategy.
- **Risks/study notes:** Same domain/errno considerations.

### FILE: `sources/gaming/wine/libs/musl/src/math/cbrt.c`
- **Purpose/role:** Double cube root via bit-level seed, polynomial refinement, Newton step.
- **Key symbols/deps:** Bias constants `B1/B2`, polynomial `P0..P4`, bit rounding to 23 bits before final Newton.
- **Risks/study notes:** Highly tuned for ulp bounds and monotonicity; bit manipulations depend on IEEE layout.

### FILE: `sources/gaming/wine/libs/musl/src/math/cbrtf.c`
- **Purpose/role:** Float `cbrtf` using double intermediates and two Newton iterations.
- **Key symbols/deps:** Seed biases `B1/B2`, scaling for subnormals.
- **Risks/study notes:** Accuracy/exception behavior relies on double intermediate and rounding mode assumptions.

### FILE: `sources/gaming/wine/libs/musl/src/math/ceil.c`
- **Purpose/role:** Double `ceil` by clearing fractional mantissa bits.
- **Key symbols/deps:** Exponent-based mask logic on IEEE bits.
- **Risks/study notes:** Handles signed zero explicitly; straightforward but architecture-layout dependent.

### FILE: `sources/gaming/wine/libs/musl/src/math/ceilf.c`
- **Purpose/role:** Float `ceilf` bit-mask implementation with exception forcing.
- **Key symbols/deps:** `FORCE_EVAL` for inexact behavior.
- **Risks/study notes:** Correct IEEE exception signaling depends on those forced eval operations.

### FILE: `sources/gaming/wine/libs/musl/src/math/copysign.c`
- **Purpose/role:** Double sign-copy primitive.
- **Key symbols/deps:** Mask magnitude then OR sign bit.
- **Risks/study notes:** Minimal risk; pure bit op on IEEE representation.

### FILE: `sources/gaming/wine/libs/musl/src/math/copysignf.c`
- **Purpose/role:** Float sign-copy primitive.
- **Key symbols/deps:** `0x7fffffff` and `0x80000000` masks.
- **Risks/study notes:** Same as double variant.

### FILE: `sources/gaming/wine/libs/musl/src/math/cos.c`
- **Purpose/role:** Public double `cos`; dispatches to kernel/reduction pipeline.
- **Key symbols/deps:** Calls `__cos`, `__sin`, `__rem_pio2`; handles inf/NaN via `math_error`.
- **Risks/study notes:** Tiny-argument inexact raising and quadrant switch correctness are key integration points.

### FILE: `sources/gaming/wine/libs/musl/src/math/cosf.c`
- **Purpose/role:** Public float `cosf` with fast paths for small multiples of `pi/2`.
- **Key symbols/deps:** Uses `__cosdf`, `__sindf`, constants `c1pio2..c4pio2`, fallback `__rem_pio2f`.
- **Risks/study notes:** Fast-path thresholds are precision-sensitive; wrong bounds cause discontinuities.

### FILE: `sources/gaming/wine/libs/musl/src/math/cosh.c`
- **Purpose/role:** Double hyperbolic cosine with stable small/medium/overflow branches.
- **Key symbols/deps:** `expm1`, `exp`, and overflow helper `__expo2`.
- **Risks/study notes:** NaN payload manipulation on overflow path and very large-`x` branch behavior deserve careful tests.

### FILE: `sources/gaming/wine/libs/musl/src/math/coshf.c`
- **Purpose/role:** Float `coshf` analogue.
- **Key symbols/deps:** `expm1f`, `expf`, `__expo2f`.
- **Risks/study notes:** Similar threshold/overflow sensitivities.

### FILE: `sources/gaming/wine/libs/musl/src/math/erf.c`
- **Purpose/role:** Double `erf`/`erfc` implementation with multiple rational/asymptotic regions.
- **Key symbols/deps:** Large coefficient sets (`pp/qq`, `pa/qa`, `ra/sa`, `rb/sb`), helper `erfc1/erfc2`.
- **Risks/study notes:** Region boundary continuity and exponential split (`z` truncation) are major numerical stability points.

### FILE: `sources/gaming/wine/libs/musl/src/math/erff.c`
- **Purpose/role:** Float `erff`/`erfcf` with regionwise approximations.
- **Key symbols/deps:** Float coefficient tables mirroring double structure.
- **Risks/study notes:** Error around transition points (`0.84375`, `1.25`, `28`) and underflow handling are key test areas.

### FILE: `sources/gaming/wine/libs/musl/src/math/exp.c`
- **Purpose/role:** Core double `exp` (Arm algorithm): table+polynomial with specialcase handler.
- **Key symbols/deps:** `exp_data.h` tables (`T`, `InvLn2N`, coefficients), `specialcase`, `math_error`.
- **Risks/study notes:** Overflow/subnormal rounding paths are intricate; correctness depends on table integrity and FMA assumptions.

### FILE: `sources/gaming/wine/libs/musl/src/math/exp2.c`
- **Purpose/role:** Double `exp2` built on similar table/polynomial machinery.
- **Key symbols/deps:** `__exp_data.exp2_*` constants, dedicated `specialcase`.
- **Risks/study notes:** Boundary behavior for extreme negative exponents (`-1075`) and errno signaling is delicate.

### FILE: `sources/gaming/wine/libs/musl/src/math/exp2f.c`
- **Purpose/role:** Float `exp2f` (table + cubic polynomial in double intermediates).
- **Key symbols/deps:** `exp2f_data.h` (`T`, `C`, `SHIFT`).
- **Risks/study notes:** Documented wrong-count/ULP profile; table scaling and integer `k` extraction are key.

### FILE: `sources/gaming/wine/libs/musl/src/math/exp2f_data.c`
- **Purpose/role:** Shared constants/tables for `expf`, `exp2f`, `powf` pathways.
- **Key symbols/deps:** `__exp2f_data` struct fields: `tab`, `shift_scaled`, `poly`, `invln2_scaled`.
- **Risks/study notes:** Data-only but high blast radius: any corruption impacts several transcendental functions.

### FILE: `sources/gaming/wine/libs/musl/src/math/exp2f_data.h`
- **Purpose/role:** Declares shared float exp2 dataset and table-size macros.
- **Key symbols/deps:** `EXP2F_TABLE_BITS`, `EXP2F_POLY_ORDER`, hidden extern `__exp2f_data`.
- **Risks/study notes:** ABI/layout stability matters for all users of this shared table.

### FILE: `sources/gaming/wine/libs/musl/src/math/exp_data.c`
- **Purpose/role:** Shared data for double `exp`/`exp2`/`pow`.
- **Key symbols/deps:** `__exp_data` includes reduction constants, polynomial coeffs, and large lookup table.
- **Risks/study notes:** Central numeric asset; incorrect constants silently degrade many functions.

### FILE: `sources/gaming/wine/libs/musl/src/math/exp_data.h`
- **Purpose/role:** Interface for `__exp_data` and compile-time algorithm settings.
- **Key symbols/deps:** `EXP_TABLE_BITS`, `EXP_POLY_ORDER`, struct definition.
- **Risks/study notes:** Macro mismatches with data source would break table indexing/polynomial logic.

### FILE: `sources/gaming/wine/libs/musl/src/math/expf.c`
- **Purpose/role:** Float `expf` using shared `exp2f` table machinery with ln2 scaling.
- **Key symbols/deps:** `InvLn2N`, `poly_scaled`, `math_error` overflow/underflow signaling.
- **Risks/study notes:** Extreme bound checks are hand-tuned constants; must track if algorithm constants change.

### FILE: `sources/gaming/wine/libs/musl/src/math/expm1.c`
- **Purpose/role:** Double `expm1` high-accuracy implementation with compensated reduction.
- **Key symbols/deps:** `ln2_hi/lo`, `invln2`, polynomial `Q1..Q5`, many `k`-specific reconstruction paths.
- **Risks/study notes:** Very branchy; special k-cases are easy to regress and crucial near cancellation regions.

### FILE: `sources/gaming/wine/libs/musl/src/math/expm1f.c`
- **Purpose/role:** Float `expm1f` counterpart.
- **Key symbols/deps:** Reduced polynomial (`Q1/Q2`), similar reduction/reconstruction logic.
- **Risks/study notes:** Domain/extreme handling and rounding around `k={-1,1}` branches are important.

### FILE: `sources/gaming/wine/libs/musl/src/math/fabs.c`
- **Purpose/role:** Double absolute-value by clearing sign bit.
- **Key symbols/deps:** Union bit mask.
- **Risks/study notes:** Minimal; IEEE-layout dependent.

### FILE: `sources/gaming/wine/libs/musl/src/math/fabsf.c`
- **Purpose/role:** Float absolute-value primitive.
- **Key symbols/deps:** `0x7fffffff` mask.
- **Risks/study notes:** Minimal.

### FILE: `sources/gaming/wine/libs/musl/src/math/fdim.c`
- **Purpose/role:** Double positive-difference (`max(x-y,0)`) with NaN propagation.
- **Key symbols/deps:** `isnan` checks, simple comparison.
- **Risks/study notes:** Straightforward; behavior aligns with C99 expectations.

### FILE: `sources/gaming/wine/libs/musl/src/math/fdimf.c`
- **Purpose/role:** Float `fdimf` version.
- **Key symbols/deps:** Same logic.
- **Risks/study notes:** Minimal.

### FILE: `sources/gaming/wine/libs/musl/src/math/floor.c`
- **Purpose/role:** Double floor via exponent/mantissa masking.
- **Key symbols/deps:** Bit-level mask and sign branch.
- **Risks/study notes:** Straightforward but IEEE specific; subtle signed-zero behavior handled.

### FILE: `sources/gaming/wine/libs/musl/src/math/floorf.c`
- **Purpose/role:** Float floor with forced inexact signaling.
- **Key symbols/deps:** `FORCE_EVAL`.
- **Risks/study notes:** Exception-raising behavior tied to compiler optimization barriers.

### FILE: `sources/gaming/wine/libs/musl/src/math/fma.c`
- **Purpose/role:** Software double `fma` emulation (single-rounding intent) using integerized arithmetic.
- **Key symbols/deps:** `normalize`, 64-bit multiply helper `mul`, extensive exponent alignment/rounding logic.
- **Risks/study notes:** Complex and high-risk: corner-case NaN/inf/underflow behavior, rounding correctness, and portability assumptions.

### FILE: `sources/gaming/wine/libs/musl/src/math/fmaf.c`
- **Purpose/role:** Float `fmaf` leveraging double precision, with halfway-case correction for tie-to-even.
- **Key symbols/deps:** `fegetround`, `fetestexcept`, bit inspection of double result.
- **Risks/study notes:** Rounding-mode dependent path; underflow exception nuances explicitly noted in comments.

### FILE: `sources/gaming/wine/libs/musl/src/math/fmax.c`
- **Purpose/role:** Double max with NaN handling and signed-zero tie rules.
- **Key symbols/deps:** `isnan`, `signbit`.
- **Risks/study notes:** Simple but standards-sensitive around `+0/-0`.

### FILE: `sources/gaming/wine/libs/musl/src/math/fmaxf.c`
- **Purpose/role:** Float `fmaxf` version.
- **Key symbols/deps:** Same.
- **Risks/study notes:** Same signed-zero semantics.

### FILE: `sources/gaming/wine/libs/musl/src/math/fmin.c`
- **Purpose/role:** Double min with NaN and signed-zero handling.
- **Key symbols/deps:** `isnan`, `signbit`.
- **Risks/study notes:** Straightforward.

### FILE: `sources/gaming/wine/libs/musl/src/math/fminf.c`
- **Purpose/role:** Float `fminf`.
- **Key symbols/deps:** Same pattern.
- **Risks/study notes:** Straightforward.

### FILE: `sources/gaming/wine/libs/musl/src/math/fmod.c`
- **Purpose/role:** Double remainder `x mod y` via normalized integer-mantissa subtraction loop.
- **Key symbols/deps:** Bit-level normalization, `math_error` for invalid `(inf,0,nan)` cases.
- **Risks/study notes:** Loop correctness and subnormal normalization are delicate; performance comment references compiler mis-optimization.

### FILE: `sources/gaming/wine/libs/musl/src/math/fmodf.c`
- **Purpose/role:** Float `fmodf` with analogous shift-subtract algorithm.
- **Key symbols/deps:** Float exponent/mantissa handling.
- **Risks/study notes:** Same normalization and edge-case sensitivity.

### FILE: `sources/gaming/wine/libs/musl/src/math/frexp.c`
- **Purpose/role:** Split double into normalized fraction and exponent.
- **Key symbols/deps:** Recursive rescale for subnormals (`*0x1p64`), bit rewrite.
- **Risks/study notes:** Recursive style is concise but depends on correct rescale constants.

### FILE: `sources/gaming/wine/libs/musl/src/math/frexpf.c`
- **Purpose/role:** Float `frexpf`.
- **Key symbols/deps:** Similar exponent extraction and normalization.
- **Risks/study notes:** Same subnormal handling pattern.

### FILE: `sources/gaming/wine/libs/musl/src/math/hypot.c`
- **Purpose/role:** Double hypotenuse with robust scaling and compensated squaring.
- **Key symbols/deps:** `sq()` split using `SPLIT`, magnitude ordering, scaling by powers of two.
- **Risks/study notes:** Carefully avoids overflow/underflow; precision depends on split strategy and `FLT_EVAL_METHOD`.

### FILE: `sources/gaming/wine/libs/musl/src/math/hypotf.c`
- **Purpose/role:** Float `_hypotf` using scaling and double intermediate sum of squares.
- **Key symbols/deps:** Exponent-difference fast path, `sqrtf`.
- **Risks/study notes:** Thresholds (`25<<23`, scaling ±90) control stability/performance tradeoff.

### FILE: `sources/gaming/wine/libs/musl/src/math/ilogb.c`
- **Purpose/role:** Integer exponent extraction for double, including subnormal walkdown.
- **Key symbols/deps:** Returns `FP_ILOGB0`, `FP_ILOGBNAN`, `INT_MAX` per special cases.
- **Risks/study notes:** Assumes IEEE bit layout; loop over shifted subnormal significand.

### FILE: `sources/gaming/wine/libs/musl/src/math/ilogbf.c`
- **Purpose/role:** Float `ilogbf`.
- **Key symbols/deps:** Same pattern with 8-bit exponent.
- **Risks/study notes:** Same.

### FILE: `sources/gaming/wine/libs/musl/src/math/j0.c`
- **Purpose/role:** Bessel `j0`/`y0` double implementation with small-x rational forms and large-x asymptotics.
- **Key symbols/deps:** Shared `common()`, `pzero/qzero` rational approximants, many coefficient blocks by interval.
- **Risks/study notes:** Many piecewise polynomials/asymptotic branches; continuity near zero crossings and large-x cancellation are key risks.

### FILE: `sources/gaming/wine/libs/musl/src/math/j1.c`
- **Purpose/role:** Bessel `j1`/`y1` with analogous structure to `j0.c`.
- **Key symbols/deps:** `common()`, `pone/qone` helpers, interval-specific coefficient tables.
- **Risks/study notes:** Similar complexity and sensitivity at region boundaries/zeros.

### FILE: `sources/gaming/wine/libs/musl/src/math/jn.c`
- **Purpose/role:** General-order Bessel `jn`/`yn` using forward/backward recurrences and continued fractions.
- **Key symbols/deps:** Calls `j0/j1/y0/y1`; sign/order handling; asymptotic shortcuts.
- **Risks/study notes:** Recurrence stability and scaling logic are numerically fragile, especially for large `n` vs `x`.

### FILE: `sources/gaming/wine/libs/musl/src/math/ldexp.c`
- **Purpose/role:** Thin wrapper `ldexp(x,n) -> scalbn(x,n)`.
- **Key symbols/deps:** Delegates entirely to `scalbn`.
- **Risks/study notes:** Minimal; behavior inherited from `scalbn`.

### FILE: `sources/gaming/wine/libs/musl/src/math/lgamma.c`
- **Purpose/role:** Public `lgamma` wrapper using global sign storage.
- **Key symbols/deps:** Calls `__lgamma_r(x, &__signgam)`.
- **Risks/study notes:** Thread-safety concerns are in global `__signgam` semantics, not this wrapper logic.

### FILE: `sources/gaming/wine/libs/musl/src/math/lgamma_r.c`
- **Purpose/role:** Reentrant double `lgamma_r` with sign output.
- **Key symbols/deps:** Many coefficient sets for multiple intervals; reflection via `sin_pi`; sets `errno` on poles.
- **Risks/study notes:** High-complexity special-case math; negative-integer poles and reflection sign correctness are critical.

### FILE: `sources/gaming/wine/libs/musl/src/math/lgammaf.c`
- **Purpose/role:** Public float `lgammaf` wrapper.
- **Key symbols/deps:** Calls `__lgammaf_r(x, &__signgam)`.
- **Risks/study notes:** Same global-sign caveat as double wrapper.

### FILE: `sources/gaming/wine/libs/musl/src/math/lgammaf_r.c`
- **Purpose/role:** Reentrant float `lgammaf_r`.
- **Key symbols/deps:** Float-tuned coefficient sets; `sin_pi` helper using `__sindf/__cosdf`.
- **Risks/study notes:** Same reflection/pole sensitivity; reduced precision amplifies boundary sensitivity.

### FILE: `sources/gaming/wine/libs/musl/src/math/log.c`
- **Purpose/role:** Core double natural log (Arm table-driven algorithm).
- **Key symbols/deps:** `log_data.h` tables/polynomials, near-1 special path, subnormal normalization.
- **Risks/study notes:** Accuracy relies on precomputed `tab/tab2`; branch around `x≈1` is essential for ulp targets.

### FILE: `sources/gaming/wine/libs/musl/src/math/log10.c`
- **Purpose/role:** Double `log10` built on reduced-log polynomial strategy.
- **Key symbols/deps:** `ivln10*`, `log10_2*`, `Lg1..Lg7`, compensated hi/lo accumulation.
- **Risks/study notes:** Multiple split constants needed to avoid cancellation; endpoint and subnormal handling important.

### FILE: `sources/gaming/wine/libs/musl/src/math/log10f.c`
- **Purpose/role:** Float `log10f` analogue.
- **Key symbols/deps:** Float `ivln10*`, `log10_2*`, compact `Lg` polynomial.
- **Risks/study notes:** Lower precision means stronger dependence on reduction and constants.

### FILE: `sources/gaming/wine/libs/musl/src/math/log1p.c`
- **Purpose/role:** Double `log1p` for high accuracy near zero with correction term `c/u`.
- **Key symbols/deps:** `ln2_hi/lo`, `Lg1..Lg7`, region logic for `x<=-1`, tiny-x shortcuts.
- **Risks/study notes:** Domain handling (`x<-1`, `x=-1`) and cancellation compensation are core correctness points.

### FILE: `sources/gaming/wine/libs/musl/src/math/log1pf.c`
- **Purpose/role:** Float `log1pf` version.
- **Key symbols/deps:** Float `ln2_hi/lo` and `Lg1..Lg4`.
- **Risks/study notes:** Same domain/correction sensitivities with tighter float margins.

### FILE: `sources/gaming/wine/libs/musl/src/math/log2.c`
- **Purpose/role:** Core double `log2` (Arm table-driven) with special near-1 path.
- **Key symbols/deps:** `log2_data.h` tables/polynomials, `InvLn2hi/lo`.
- **Risks/study notes:** Accuracy and speed depend on FMA availability and dual-path polynomial setup.

### FILE: `sources/gaming/wine/libs/musl/src/math/log2_data.c`
- **Purpose/role:** Constant tables/coefs for `log2`.
- **Key symbols/deps:** `__log2_data` with `tab`, optional `tab2`, `poly`, `poly1`.
- **Risks/study notes:** Data corruption impacts `log2` numerics globally; comments document selection criteria.

### FILE: `sources/gaming/wine/libs/musl/src/math/log2_data.h`
- **Purpose/role:** Declaration/config for `log2` data object.
- **Key symbols/deps:** `LOG2_TABLE_BITS`, polynomial orders, struct layout.
- **Risks/study notes:** Macro/layout consistency with `.c` file is mandatory.

### FILE: `sources/gaming/wine/libs/musl/src/math/log2f.c`
- **Purpose/role:** Float `log2f` (table-driven, double intermediates).
- **Key symbols/deps:** `log2f_data.h` table/poly and subnormal normalization logic.
- **Risks/study notes:** Domain/zero handling uses `__math_divzerof/__math_invalidf`; accuracy tied to table granularity.

### FILE: `sources/gaming/wine/libs/musl/src/math/log2f_data.c`
- **Purpose/role:** Runtime constants for `log2f`.
- **Key symbols/deps:** `__log2f_data.tab` and polynomial coefficients.
- **Risks/study notes:** Shared numeric dependency for `log2f`; table/coefficient drift changes ulp profile.

### FILE: `sources/gaming/wine/libs/musl/src/math/log2f_data.h`
- **Purpose/role:** Interface for `log2f` dataset.
- **Key symbols/deps:** `LOG2F_TABLE_BITS`, `LOG2F_POLY_ORDER`.
- **Risks/study notes:** Structural mismatch would break callers at compile/runtime.

### FILE: `sources/gaming/wine/libs/musl/src/math/log_data.c`
- **Purpose/role:** Constant tables/coefs for double `log`.
- **Key symbols/deps:** `__log_data` fields (`ln2hi/lo`, `poly`, `poly1`, `tab`, optional `tab2`).
- **Risks/study notes:** Central numeric source for `log`; comments explain strict table-generation constraints.

### FILE: `sources/gaming/wine/libs/musl/src/math/log_data.h`
- **Purpose/role:** Header contract for `log` data tables and polynomial order macros.
- **Key symbols/deps:** `LOG_TABLE_BITS`, `LOG_POLY_ORDER`, struct definition.
- **Risks/study notes:** Compile-time macro coordination with data producer is crucial.

### FILE: `sources/gaming/wine/libs/musl/src/math/logb.c`
- **Purpose/role:** Double `logb` wrapper over `ilogb` with special-case handling.
- **Key symbols/deps:** `isfinite`, `math_error(_SING)` for zero.
- **Risks/study notes:** Uses floating expression `x*x` to preserve NaN/inf behavior.

### FILE: `sources/gaming/wine/libs/musl/src/math/logbf.c`
- **Purpose/role:** Float `logbf`.
- **Key symbols/deps:** `ilogbf`, sets `errno=ERANGE` at zero.
- **Risks/study notes:** Slightly different error-signaling style than double path.

### FILE: `sources/gaming/wine/libs/musl/src/math/logf.c`
- **Purpose/role:** Float natural log (table-driven Arm algorithm).
- **Key symbols/deps:** `logf_data.h` table/poly and `Ln2`.
- **Risks/study notes:** Domain/subnormal handling and table indexing are primary regression points.

### FILE: `sources/gaming/wine/libs/musl/src/math/logf_data.c`
- **Purpose/role:** Constants for `logf`.
- **Key symbols/deps:** `__logf_data.tab`, `ln2`, polynomial.
- **Risks/study notes:** Shared dependency for `logf` accuracy/perf.

### FILE: `sources/gaming/wine/libs/musl/src/math/logf_data.h`
- **Purpose/role:** Header for `logf` data structure and macros.
- **Key symbols/deps:** `LOGF_TABLE_BITS`, `LOGF_POLY_ORDER`.
- **Risks/study notes:** ABI/layout consistency required.

### FILE: `sources/gaming/wine/libs/musl/src/math/modf.c`
- **Purpose/role:** Split double into integer and fractional parts.
- **Key symbols/deps:** Exponent-driven masking and signed-zero-preserving behavior.
- **Risks/study notes:** NaN passthrough and exact-integer detection are correctly special-cased.

### FILE: `sources/gaming/wine/libs/musl/src/math/modff.c`
- **Purpose/role:** Float `modff`.
- **Key symbols/deps:** Same masking pattern for 23-bit mantissa.
- **Risks/study notes:** Similar edge-case profile.

### FILE: `sources/gaming/wine/libs/musl/src/math/nan.c`
- **Purpose/role:** Returns quiet `NAN` constant; ignores payload string.
- **Key symbols/deps:** `<math.h>` `NAN`.
- **Risks/study notes:** No payload parsing means lower feature completeness vs strtod-style NaN payloads.

### FILE: `sources/gaming/wine/libs/musl/src/math/nanf.c`
- **Purpose/role:** Float `nanf` stub returning `NAN`.
- **Key symbols/deps:** `<math.h>`.
- **Risks/study notes:** Same payload limitation.

### FILE: `sources/gaming/wine/libs/musl/src/math/nextafter.c`
- **Purpose/role:** Next representable double toward target with overflow/underflow signaling.
- **Key symbols/deps:** Bit increment/decrement logic, `FORCE_EVAL`, `errno=ERANGE`.
- **Risks/study notes:** Signed-zero and NaN behavior must remain exact; exception forcing is optimization-sensitive.

### FILE: `sources/gaming/wine/libs/musl/src/math/nextafterf.c`
- **Purpose/role:** Float `nextafterf`.
- **Key symbols/deps:** Same algorithm with float bit fields.
- **Risks/study notes:** Same concerns.

### FILE: `sources/gaming/wine/libs/musl/src/math/nexttoward.c`
- **Purpose/role:** `nexttoward` implementation (or alias to `nextafter` when `long double==double`).
- **Key symbols/deps:** Compile-time `LDBL_*` conditional; otherwise manual step logic.
- **Risks/study notes:** Dual implementation paths can diverge behavior across platforms.

### FILE: `sources/gaming/wine/libs/musl/src/math/nexttowardf.c`
- **Purpose/role:** Float step toward double target.
- **Key symbols/deps:** Bit-step logic + `FORCE_EVAL`/`errno`.
- **Risks/study notes:** Mixed-precision comparison (`float` vs `double`) is intentional and should be preserved.

### FILE: `sources/gaming/wine/libs/musl/src/math/pow.c`
- **Purpose/role:** Core double `pow` using high-precision `log_inline` + `exp_inline` with extensive special-case handling.
- **Key symbols/deps:** Depends on `pow_data.h` log tables plus `exp_data.h`; helpers `checkint`, `zeroinfnan`, `specialcase`.
- **Risks/study notes:** One of the highest-risk files: negative-base integer checks, overflow/underflow edge behavior, and sign-bias handling must stay exact for IEEE/errno semantics.

