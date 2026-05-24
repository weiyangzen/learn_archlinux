# Research: sources/gaming/wine/libs/musl/src/math/remainderf.c

Source group: `group-020180-defabdfac189`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/musl/src/math/pow_data.c`
- **Purpose:** Defines precomputed constants for the double-precision `pow` log stage (`log(x)` decomposition + polynomial correction).
- **Important symbols/config:** `N = 1 << POW_LOG_TABLE_BITS`; global `__pow_log_data` with `ln2hi/ln2lo`, scaled `poly[]`, and `tab[]` entries `{invc,pad,logc,logctail}`; embedded algorithm notes explain interval splitting and exactness goals.
- **Dependencies:** `pow_data.h`.
- **Integration role:** Consumed by `pow` implementation to make `log` approximation fast and low-error before exponentiation.
- **Risks:** Table correctness is critical; repeated entries in `tab[]` are intentional-looking but fragile during manual edits; tiny `logc/logctail` split assumptions must match consuming code.
- **Study notes:** Read with the corresponding `pow` implementation to see how `k*ln2hi + logc` is arranged to minimize rounding/cancellation near `x≈1`.

## `sources/gaming/wine/libs/musl/src/math/pow_data.h`
- **Purpose:** Public internal layout for double `pow` log data tables.
- **Important symbols/config:** `POW_LOG_TABLE_BITS=7`, `POW_LOG_POLY_ORDER=8`; `struct pow_log_data` with `poly[order-1]` and `tab[128]`.
- **Dependencies:** `<features.h>` for `hidden` visibility.
- **Integration role:** ABI contract between data definition and math kernels.
- **Risks:** Any macro/order change must be synchronized with data generation and evaluator indexing.

## `sources/gaming/wine/libs/musl/src/math/powf.c`
- **Purpose:** Single-precision `powf` implementation using `log2_inline` + `exp2_inline` with special-case handling.
- **Important symbols/config:** `POWF_LOG2_TABLE_BITS`, `POWF_SCALE_BITS`, `SIGN_BIAS`, helpers `checkint`, `zeroinfnan`; overflow/underflow thresholds on `y*log2(x)`.
- **Dependencies:** `libm.h`, `exp2f_data.h`, `powf_data.h`, `math.h`, `stdint.h`.
- **Integration role:** Core float power path in musl/Wine libm.
- **Risks:** Bit-level domain logic for negative bases and integer exponents is easy to regress; exception behavior depends on barriers (`fp_barrierf`) and exact threshold constants.
- **Study notes:** Trace flow as: classify inputs → normalize subnormals/negative handling → `log2_inline` → multiply by `y` → range gate → `exp2_inline`.

## `sources/gaming/wine/libs/musl/src/math/powf_data.c`
- **Purpose:** Defines lookup/polynomial constants for `powf` logarithm approximation.
- **Important symbols/config:** `__powf_log2_data.tab[16]` (`invc`,`logc`) and `poly[5]`, scaled by `POWF_SCALE`.
- **Dependencies:** `powf_data.h`.
- **Integration role:** Feeds `powf.c` `log2_inline` polynomial and interval centering.
- **Risks:** Numeric constants are tightly coupled to approximation error targets; accidental formatting/precision loss breaks ulp guarantees.

## `sources/gaming/wine/libs/musl/src/math/powf_data.h`
- **Purpose:** Declares `powf` table/polynomial data schema and scaling macros.
- **Important symbols/config:** `POWF_LOG2_TABLE_BITS=4`, `POWF_LOG2_POLY_ORDER=5`, `POWF_SCALE_BITS=EXP2F_TABLE_BITS`, `POWF_SCALE`.
- **Dependencies:** `libm.h`, `exp2f_data.h`.
- **Integration role:** Shared constants/interface for `powf.c` and data file.
- **Risks:** Scale-bit mismatch with exp2 tables would silently corrupt results.

## `sources/gaming/wine/libs/musl/src/math/remainder.c`
- **Purpose:** Thin double wrapper around `remquo`.
- **Important symbols/config:** Calls `remquo(x,y,&q)` and drops quotient bits.
- **Dependencies:** `math.h`, `libm.h`.
- **Integration role:** Exposes C `remainder` and aliases `drem`.
- **Risks:** Behavior entirely inherited from `remquo`; bugs there propagate here.

## `sources/gaming/wine/libs/musl/src/math/remainderf.c`
- **Purpose:** Float wrapper around `remquof`.
- **Important symbols/config:** Calls `remquof(x,y,&q)`; `weak_alias(remainderf,dremf)`.
- **Dependencies:** `math.h`, `libm.h`.
- **Integration role:** Float C API entrypoint with legacy alias.
- **Risks:** Same as `remquof`; wrapper itself is low-risk.

## `sources/gaming/wine/libs/musl/src/math/remquo.c`
- **Purpose:** Implements IEEE-style remainder plus quotient-sign bits for double.
- **Important symbols/config:** Manual exponent/significand normalization, shift-subtract modulus loop, tie-to-even adjustment with `q%2`, `errno=EDOM` on invalid domain.
- **Dependencies:** `math.h`, `stdint.h`, `libm.h`.
- **Integration role:** Backend for `remainder` and public `remquo`.
- **Risks:** Bit arithmetic and normalization loops are subtle; quotient-width masking (`q &= 0x7fffffff`) and sign folding can break portability if modified carelessly.

## `sources/gaming/wine/libs/musl/src/math/remquof.c`
- **Purpose:** Float variant of `remquo` algorithm.
- **Important symbols/config:** Same structure as double version, with 23-bit mantissa/exponent constants and 32-bit operations.
- **Dependencies:** `math.h`, `stdint.h`, `libm.h`.
- **Integration role:** Backend for `remainderf`/`remquof`.
- **Risks:** Same class as double version; especially tie handling and denormal normalization paths.

## `sources/gaming/wine/libs/musl/src/math/rint.c`
- **Purpose:** Rounds to current FP rounding mode for double (`rint`), with multiple implementation paths.
- **Important symbols/config:** GCC builtin path, SSE toint trick path, and generic fallback using `ceil/floor` + barriers to preserve exception semantics.
- **Dependencies:** `<float.h>`, `math.h`, `stdint.h`, `libm.h`.
- **Integration role:** Precision-sensitive rounding primitive used by callers expecting fenv behavior.
- **Risks:** Different code paths across compilers/targets can diverge in corner-case exceptions/sign of zero.

## `sources/gaming/wine/libs/musl/src/math/rintf.c`
- **Purpose:** Float `rintf` respecting active rounding mode.
- **Important symbols/config:** `EPS` from `FLT_EVAL_METHOD`; `toint = 1/EPS`; barrier-based add/sub trick.
- **Dependencies:** `<float.h>`, `math.h`, `stdint.h`, `libm.h`.
- **Integration role:** Lightweight float rounding primitive.
- **Risks:** Assumes correct `FLT_EVAL_METHOD`; extended-precision environments are sensitive.

## `sources/gaming/wine/libs/musl/src/math/round.c`
- **Purpose:** Double `round` (half away from zero), independent of current rounding mode.
- **Important symbols/config:** Bit-mask on mantissa based on exponent; adds half-ulp at target bit then truncates.
- **Dependencies:** `libm.h`.
- **Integration role:** Standard C rounding API.
- **Risks:** Pure bit-manip path is efficient but easy to break if exponent constants/masks are changed.

## `sources/gaming/wine/libs/musl/src/math/roundf.c`
- **Purpose:** Float `roundf` with half-away-from-zero semantics and exception raising.
- **Important symbols/config:** `toint` trick with `fp_barrierf`; pre-negate for sign handling; explicit small-value path with `FORCE_EVAL`.
- **Dependencies:** `libm.h` and `FLT_EVAL_METHOD` macros.
- **Integration role:** Float rounding API.
- **Risks:** Sensitive to evaluation precision and barrier placement for correct exceptions/`-0`.

## `sources/gaming/wine/libs/musl/src/math/scalbn.c`
- **Purpose:** Scale double by power of two (`x * 2^n`) with overflow/underflow-safe staging.
- **Important symbols/config:** Clamps/stages large positive and negative `n`; uses synthetic exponent via union.
- **Dependencies:** `math.h`, `stdint.h`, `libm.h`.
- **Integration role:** Core exponent-scaling utility for many libm routines.
- **Risks:** Subnormal double-rounding avoidance logic (`-53` adjustment) is subtle and must stay intact.

## `sources/gaming/wine/libs/musl/src/math/scalbnf.c`
- **Purpose:** Float `scalbnf` counterpart.
- **Important symbols/config:** Similar staged scaling using float limits (`127/-126`) and `0x1p24f` trick.
- **Dependencies:** `math.h`, `stdint.h`, `libm.h`.
- **Integration role:** Float exponent-scaling helper/API.
- **Risks:** Same as double version, with tighter float limits.

## `sources/gaming/wine/libs/musl/src/math/signgam.c`
- **Purpose:** Defines global `__signgam` and weak alias `signgam`.
- **Important symbols/config:** `int __signgam = 0; weak_alias(__signgam, signgam);`.
- **Dependencies:** `math.h`, `libm.h`.
- **Integration role:** Shared sign channel for gamma-family APIs.
- **Risks:** Global mutable state; thread-safety depends on higher-level API design.

## `sources/gaming/wine/libs/musl/src/math/sin.c`
- **Purpose:** Double `sin` with fast small-argument path and general argument reduction.
- **Important symbols/config:** Thresholds around `pi/4`, tiny-input inexact/underflow forcing, `__rem_pio2`, kernels `__sin/__cos`.
- **Dependencies:** `libm.h` kernel/reduction functions.
- **Integration role:** Primary double trigonometric entrypoint.
- **Risks:** Correctness depends on argument reduction quality; infinity handling triggers domain error path.

## `sources/gaming/wine/libs/musl/src/math/sincos.c`
- **Purpose:** Computes double `sin` and `cos` together to share reduction work.
- **Important symbols/config:** Same quadrant logic as `sin/cos`, with one `__rem_pio2` then remapping by `n&3`.
- **Dependencies:** `_GNU_SOURCE`, `libm.h`.
- **Integration role:** Performance-oriented combined trig API.
- **Risks:** Output pointer contract (`sin`, `cos`) assumed valid; quadrant remap mistakes would corrupt both outputs.

## `sources/gaming/wine/libs/musl/src/math/sincosf.c`
- **Purpose:** Float combined `sincosf` with medium-range fast paths before full reduction.
- **Important symbols/config:** Precomputed `k*pi/2` doubles (`s1pio2..s4pio2`), range buckets up to `9*pi/4`, then `__rem_pio2f`.
- **Dependencies:** `_GNU_SOURCE`, `libm.h`.
- **Integration role:** Fast float dual-output trig for common ranges.
- **Risks:** Sign/`-0` handling around shifted arguments is delicate (explicit comment notes this).

## `sources/gaming/wine/libs/musl/src/math/sinf.c`
- **Purpose:** Float `sinf` optimized with multiple range-specialized branches.
- **Important symbols/config:** Same `s1pio2..s4pio2` constants; direct `__sindf/__cosdf` kernels for small/medium ranges; fallback reduction.
- **Dependencies:** `libm.h`.
- **Integration role:** Main float sine API.
- **Risks:** Branch-dependent formulas must preserve signed zero and error behavior; inf handling returns domain error.

## `sources/gaming/wine/libs/musl/src/math/sinh.c`
- **Purpose:** Double hyperbolic sine using `expm1`/`__expo2` piecewise formulas.
- **Important symbols/config:** Splits by magnitude (`log(DBL_MAX)` threshold); sign extracted from bits; small-x returns x or compensated formula.
- **Dependencies:** `libm.h` (`expm1`, `__expo2`).
- **Integration role:** Hyperbolic function API with overflow-aware numerics.
- **Risks:** Branch thresholds govern overflow/underflow behavior; NaN payload handling uses bit tweak path.

## `sources/gaming/wine/libs/musl/src/math/sinhf.c`
- **Purpose:** Float `sinhf` equivalent of `sinh`.
- **Important symbols/config:** Uses float thresholds (`0x42b17217`), `expm1f`, `__expo2f`.
- **Dependencies:** `libm.h`.
- **Integration role:** Float hyperbolic sine.
- **Risks:** Similar to double version; NaN construction via mantissa bit-set is implementation-specific but intentional.

## `sources/gaming/wine/libs/musl/src/math/sqrt.c`
- **Purpose:** Double `sqrt` via reciprocal-sqrt table seed + Goldschmidt iterations + exact rounding fixup.
- **Important symbols/config:** `__rsqrt_tab[128]`, helpers `mul32/mul64`, optional `FENV_SUPPORT` adjustment for rounding-mode/inexact.
- **Dependencies:** `libm.h`, `sqrt_data.h`, `math.h`, `stdint.h`.
- **Integration role:** High-performance, correctly-rounded sqrt core.
- **Risks:** Very sensitive fixed-point math; tiny correction logic (`d0/d1/d2`, `tiny`) is hard to modify safely; relies on strict integer widths.

## `sources/gaming/wine/libs/musl/src/math/sqrt_data.c`
- **Purpose:** Defines 128-entry reciprocal-sqrt seed table.
- **Important symbols/config:** `const uint16_t __rsqrt_tab[128]`.
- **Dependencies:** `sqrt_data.h`.
- **Integration role:** Seed source for `sqrt`/`sqrtf` iterations.
- **Risks:** Any value drift directly impacts convergence/error bounds.

## `sources/gaming/wine/libs/musl/src/math/sqrt_data.h`
- **Purpose:** Declares rsqrt lookup table and its intended index mapping/error envelope.
- **Important symbols/config:** Comment documents indexing for `[1,2)`/`[2,4)` and relative-error target.
- **Dependencies:** `<features.h>`, `<stdint.h>`.
- **Integration role:** Shared contract for sqrt implementations.
- **Risks:** Commented bounds are part of algorithm assumptions; changing table size/indexing requires coordinated code changes.

## `sources/gaming/wine/libs/musl/src/math/sqrtf.c`
- **Purpose:** Float `sqrtf` using the same table-driven Goldschmidt strategy as double.
- **Important symbols/config:** `mul32`, index `(ix>>17)%128`, two iterations, nearest-rounding correction and `FENV_SUPPORT`.
- **Dependencies:** `libm.h`, `sqrt_data.h`, `math.h`, `stdint.h`.
- **Integration role:** Main float sqrt path with deterministic rounding behavior.
- **Risks:** Subnormal normalization and correction arithmetic are fragile; exception behavior depends on final tiny-add step.

## `sources/gaming/wine/libs/musl/src/math/tan.c`
- **Purpose:** Double tangent with small-argument shortcut and `pi/2` reduction.
- **Important symbols/config:** Uses `__tan(x, y, odd)` after `__rem_pio2`; tiny-input force-eval path.
- **Dependencies:** `libm.h`.
- **Integration role:** Core double tangent API.
- **Risks:** Correctness around odd quadrants depends on reduction parity; inf path raises domain error.

## `sources/gaming/wine/libs/musl/src/math/tanf.c`
- **Purpose:** Float tangent with range-bucket fast reductions and fallback general reduction.
- **Important symbols/config:** `t1pio2..t4pio2`, medium-range direct transforms into `__tandf(...,odd)`.
- **Dependencies:** `libm.h`.
- **Integration role:** Performance-tuned float tangent API.
- **Risks:** Transition boundaries between range buckets can be numerically sensitive.

## `sources/gaming/wine/libs/musl/src/math/tanh.c`
- **Purpose:** Double hyperbolic tangent using piecewise `expm1`-based stable forms.
- **Important symbols/config:** Magnitude thresholds for `log(3)/2`, `log(5/3)/2`, and saturation (`|x|>20`); sign restored at end.
- **Dependencies:** `libm.h`.
- **Integration role:** Stable `tanh` implementation with controlled overflow/underflow signaling.
- **Risks:** NaN handling done by bit-manip payload path; branch constants encode accuracy/exception tradeoffs.

## `sources/gaming/wine/libs/musl/src/math/tanhf.c`
- **Purpose:** Float `tanhf` variant of same piecewise strategy.
- **Important symbols/config:** Float thresholds (`0x3f0c9f54`, `0x3e82c578`, `0x41200000`), `expm1f`.
- **Dependencies:** `libm.h`.
- **Integration role:** Float hyperbolic tangent API.
- **Risks:** Saturation and subnormal paths depend on precise thresholds for expected ulp/exception behavior.

## `sources/gaming/wine/libs/musl/src/math/tgamma.c`
- **Purpose:** Double gamma function via Lanczos approximation + reflection formula.
- **Important symbols/config:** `sinpi`, `Snum/Sden`, `fact[]`, `gmhalf`; explicit special-case/overflow-underflow handling with `errno` updates.
- **Dependencies:** `libm.h` (`pow`, `exp`, kernels), standard FP ops.
- **Integration role:** Core `tgamma` implementation (also backing float wrapper).
- **Risks:** Numerically complex; poles at non-positive integers, sign management for reflection, and large-|x| overflow/underflow branches are easy regression points.
- **Study notes:** The compensation around `y = absx + gmhalf` (`dy`) is key for precision; inspect with test vectors near poles and large arguments.

## `sources/gaming/wine/libs/musl/src/math/tgammaf.c`
- **Purpose:** Float `tgammaf` wrapper delegating to double `tgamma`.
- **Important symbols/config:** `return tgamma(x);`.
- **Dependencies:** `<math.h>`.
- **Integration role:** API completeness with minimal code.
- **Risks:** Float result behavior (rounding/errno) inherits double implementation characteristics.

## `sources/gaming/wine/libs/musl/src/math/trunc.c`
- **Purpose:** Double truncation toward zero via bit masking.
- **Important symbols/config:** Exponent-derived mask, `FORCE_EVAL` to preserve exceptions, keeps sign bit (including `-0`).
- **Dependencies:** `libm.h`.
- **Integration role:** Standard `trunc` primitive.
- **Risks:** Exponent offset math (`+12`) and mask shifts are compact but non-obvious.

## `sources/gaming/wine/libs/musl/src/math/truncf.c`
- **Purpose:** Float truncation toward zero.
- **Important symbols/config:** Same bit-mask pattern as double version with float constants (`+9` offset).
- **Dependencies:** `libm.h`.
- **Integration role:** Standard `truncf` primitive.
- **Risks:** Same as `trunc.c`; small edits can break exception behavior or signed-zero preservation.

