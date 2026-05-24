# Research: sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_compat_fromfp_main.c

Source group: `group-002729-28955edeed70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_lgamma_r.c`
- **Purpose:** Correctly-rounded `lgamma`/`lgamma_r` for binary64, including sign handling for `Gamma(x)` via `signgamp`.
- **Key symbols/config:** `__ieee754_lgamma_r`, `as_lgamma_accurate`, `as_lgamma_database`, `as_logd(_accurate)`, `as_sinpipid(_accurate)`, `as_lgamma_asym_accurate`; dense piecewise coefficient tables and hard-case databases.
- **Dependencies:** `ddcoremath.h` (double-double helpers), `math_config.h`, `array_length.h`, `stdbit.h`, libm alias/error helpers.
- **Integration role:** Core high-accuracy path for `lgamma` in dbl-64; falls back to expensive refinement when interval/error test is inconclusive.
- **Risks:** Very branch/table heavy; tiny threshold changes can break correct-rounding near poles/roots/negative reflection points.
- **Study notes:** Track control flow by magnitude regions first (`|x|<0.5`, medium, asymptotic, negative reflection), then inspect “rounding test then refine/database” pattern.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_log.c`
- **Purpose:** Main double `log(x)` implementation (table + polynomial, near-1 special path).
- **Key symbols/config:** `__log`, macros `LOG_TABLE_BITS`, `T/T2`, `A/B`, `Ln2hi/Ln2lo`, `OFF`.
- **Dependencies:** `math_config.h` (shared tables/types and helpers), libm alias/versioning, `math-svid-compat.h`.
- **Integration role:** Canonical natural-log kernel used directly and by other functions.
- **Risks:** Non-FMA path has different rounding envelope; near-1 path and subnormal handling are delicate.
- **Study notes:** Understand decomposition `x=2^k z`, lookup `c`, then `log1p`-style residual polynomial.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_log10.c`
- **Purpose:** `log10(x)` via exponent extraction + `__ieee754_log(x)` scaling.
- **Key symbols/config:** `two54`, `ivln10`, `log10_2hi`, `log10_2lo`, integer-bit extraction macros.
- **Dependencies:** `math_private.h`, `__ieee754_log` from `e_log.c`, aliasing helpers.
- **Integration role:** Thin wrapper preserving historical Sun algorithm behavior and special-case semantics.
- **Risks:** Precision split constants are critical for exact `log10(10^n)` behavior.
- **Study notes:** Most logic is exceptional-case plumbing plus normalized recomposition formula.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_log2.c`
- **Purpose:** Main double `log2(x)` implementation, parallel to `e_log.c`.
- **Key symbols/config:** `__log2`, `LOG2_TABLE_BITS`, `InvLn2hi/InvLn2lo`, `A/B`, `OFF`.
- **Dependencies:** `math_config.h` (`__log2_data`), libm alias/versioning.
- **Integration role:** Base-2 log primitive used directly and as reusable structure for related kernels.
- **Risks:** Table-indexing and split-multiply compensation differ between FMA/non-FMA paths.
- **Study notes:** Compare line-by-line with `e_log.c`; only scaling basis and polynomial tuning differ.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_log2_data.c`
- **Purpose:** Coefficients/tables backing `e_log2.c`.
- **Key symbols/config:** `__log2_data` (`invln2hi/lo`, `poly`, `poly1`, `tab`, optional `tab2`).
- **Dependencies:** `math_config.h` for struct layout and feature macros.
- **Integration role:** Data-only module enabling small fast runtime kernel in `e_log2.c`.
- **Risks:** Any mismatch with compile-time `LOG2_TABLE_BITS`/poly-order macros breaks ABI/accuracy.
- **Study notes:** Comments document table-construction constraints; they explain why constants look “odd”.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_log_data.c`
- **Purpose:** Coefficients/tables for `e_log.c`.
- **Key symbols/config:** `__log_data` (`ln2hi/lo`, `poly`, `poly1`, `tab`, optional `tab2`).
- **Dependencies:** `math_config.h`.
- **Integration role:** Shared immutable data for fast log kernel.
- **Risks:** Precision assumptions depend on exact rounded constants and table-generation invariants.
- **Study notes:** Read algorithm comment first; it defines the constraints used by runtime evaluation.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_pow.c`
- **Purpose:** Double `pow(x,y)` via `log_inline` + `exp_inline` with robust special-case handling.
- **Key symbols/config:** `__pow`, `log_inline`, `exp_inline`, `specialcase`, `checkint`, `SIGN_BIAS`.
- **Dependencies:** `math_config.h` (`__pow_log_data`, `__exp_data`, error helpers), math barrier/narrow-eval utilities.
- **Integration role:** Central power function; combines two high-accuracy kernels with overflow/underflow-safe glue.
- **Risks:** Many corner cases (`x<0`, huge/small `y`, subnormals, NaN/Inf) and sign rules; easy regression surface.
- **Study notes:** Follow top-level special-case block before core math; then trace `ehi/elo` precision split.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_pow_log_data.c`
- **Purpose:** Log-side tables/polynomial data used by `pow`.
- **Key symbols/config:** `__pow_log_data` (`ln2hi/lo`, scaled polynomial, `tab{invc,logc,logctail}`).
- **Dependencies:** `math_config.h`.
- **Integration role:** Supplies precise `log(x)` decomposition tuned for pow’s accuracy budget.
- **Risks:** Table duplicates and interval assumptions are intentional; accidental “cleanup” can hurt exactness.
- **Study notes:** Pay attention to comment on chosen interval around 1 and exact representability of `z/c-1`.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_remainder.c`
- **Purpose:** IEEE `remainder(x,y)` (ties-to-even quotient convention).
- **Key symbols/config:** `__remainder`, fast path using `__fmod(x,2y)`, large-`y`/non-finite handling.
- **Dependencies:** `math_config.h`, alias/versioning, `__math_invalid`.
- **Integration role:** Lightweight remainder primitive with correct sign-of-zero behavior.
- **Risks:** Boundary comparisons around `x+x` vs `y` are rounding-sensitive.
- **Study notes:** Distinguish this from `fmod`: quotient rounding rule differs.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_sinh.c`
- **Purpose:** Correctly-rounded binary64 `sinh`, imported from CORE-MATH with proof reference.
- **Key symbols/config:** `__sinh`, `as_exp_accurate`, `as_sinh_zero`, `as_sinh_database`, table-driven exp decomposition (`T0/T1` from included data headers).
- **Dependencies:** `ddcoremath.h`, `e_sinh_data.h`, `e_coshsinh_data.h`, `math_config.h`, alias/versioning.
- **Integration role:** High-assurance hyperbolic sine path with quick bounds test then exact refinement/database.
- **Risks:** Hard-to-round detection (`ml/eh-el`) and many thresholds; fragile if constants/conditions shift.
- **Study notes:** Study by regions: tiny, medium, large, near-overflow; then refinement fallback logic.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_sinh_data.c`
- **Purpose:** Data tables for `sinh` (polynomial coefficients and hard-case database).
- **Key symbols/config:** `__sinh_data_ch`, `__sinh_data_db`.
- **Dependencies:** `e_sinh_data.h`.
- **Integration role:** Isolates large constants from compute code.
- **Risks:** Database entries are correctness-critical for tie cases.
- **Study notes:** `db` triples are input, main value, correction tail.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_sinh_data.h`
- **Purpose:** Public internal declarations/macros for sinh data.
- **Key symbols/config:** `CH`, `DB` aliases.
- **Dependencies:** None beyond standard include guards.
- **Integration role:** Shared contract between `e_sinh.c` and data object.
- **Risks:** Minimal; mostly ABI/visibility consistency.
- **Study notes:** Confirms symbol names and hidden visibility.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_sqrt.c`
- **Purpose:** Correctly rounded `sqrt` (IBM AML path) unless `USE_SQRT_BUILTIN`.
- **Key symbols/config:** `__ieee754_sqrt`, Newton refinements, table `inroot`, rounding-mode adjustment logic.
- **Dependencies:** `root.tbl`, `mydefs.h`, fenv/math barrier helpers, aliasing.
- **Integration role:** Fundamental sqrt kernel with explicit handling of non-nearest rounding.
- **Risks:** Depends on temporary round-to-nearest section and post-adjustment; FENV regressions are possible.
- **Study notes:** Understand two phases: high-accuracy core in nearest mode, then directed-round correction via `x/ret`.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_tanh_data.c`
- **Purpose:** Data for tanh implementation (not shown here).
- **Key symbols/config:** `__tanh_data_ch`, `__tanh_data_cl`, `__tanh_data_db`.
- **Dependencies:** `e_tanh_data.h`.
- **Integration role:** Supplies polynomial and hard-case constants for tanh kernel.
- **Risks:** Hard-case DB entries are likely used for correct-rounding tie fixes.
- **Study notes:** Similar data shape to `sinh` support files.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/e_tanh_data.h`
- **Purpose:** Header exposing tanh internal data symbols/macros.
- **Key symbols/config:** `CH`, `CL`, `DB`.
- **Dependencies:** Include guards only.
- **Integration role:** Internal interface for tanh implementation/data split.
- **Risks:** Low.
- **Study notes:** Confirms intended data grouping (high/low coeffs + database).

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/k_rem_pio2.c`
- **Purpose:** Kernel argument reduction modulo `pi/2` (`__kernel_rem_pio2`) for trig functions.
- **Key symbols/config:** `init_jk`, `PIo2[]`, fixed-point chunk arithmetic (`iq`, `q`, `fq`) and recomputation loop.
- **Dependencies:** `math_private.h`, `math-narrow-eval.h`, external `ipio2` tables from callers.
- **Integration role:** Critical shared reduction backend for high-precision trig across wide magnitudes.
- **Risks:** Complex carry/chop/recompute logic; subtle off-by-one/precision issues.
- **Study notes:** Start from variable glossary comment; it maps each array/index to mathematical meaning.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/k_tan.c`
- **Purpose:** Placeholder (“Not needed anymore.”).
- **Key symbols/config:** None.
- **Dependencies:** None.
- **Integration role:** Historical stub.
- **Risks:** None functionally.
- **Study notes:** Signals old split-kernel layout was retired.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/libm-test-ulps`
- **Purpose:** Expected maximal ULPs for test harness.
- **Key symbols/config:** Entries for functions and rounding modes (`double: 0` here for listed functions).
- **Dependencies:** Consumed by libm tests.
- **Integration role:** Guards numerical regression expectations.
- **Risks:** Stale expectations can hide regressions or cause false failures.
- **Study notes:** This file reflects policy/targets, not implementation.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/math_config.h`
- **Purpose:** Central dbl-64 math configuration, helpers, data-structure declarations.
- **Key symbols/config:** `WANT_ROUNDING/WANT_ERRNO`, bit masks, `asuint64/asdouble`, `roundeven_finite`, table-size/order macros, externs `__exp_data/__log_data/__log2_data/__pow_log_data`, error-helper prototypes.
- **Dependencies:** `math_private.h`, `stdbit.h`, runtime error handlers.
- **Integration role:** Shared backbone for most dbl-64 kernels.
- **Risks:** Macro changes ripple widely; table-order mismatches can silently break accuracy.
- **Study notes:** This is the first file to read for conventions and shared assumptions.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/math_err.c`
- **Purpose:** Centralized libm error/errno/exception helpers.
- **Key symbols/config:** `__math_oflow`, `__math_uflow`, `__math_divzero`, `__math_invalid`, check helpers, conditional `with_errno`.
- **Dependencies:** `math_config.h`, `math-barriers.h`, optional `<errno.h>`.
- **Integration role:** Uniform special-case signaling across kernels.
- **Risks:** Behavior depends on `WANT_ERRNO` and underflow policy macros.
- **Study notes:** Distinguish “construct value + raise exception” helpers from “post-check result” helpers.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/mpn2dbl.c`
- **Purpose:** Build IEEE double from GMP limb mantissa + exponent + sign.
- **Key symbols/config:** `__mpn_construct_double`, direct writes into `union ieee754_double`.
- **Dependencies:** GMP internals (`gmp.h`, `gmp-impl.h`), `<ieee754.h>`, `<float.h>`.
- **Integration role:** Bridge for multi-precision conversion routines.
- **Risks:** Assumes limb-size variants (32/64) and IEEE layout.
- **Study notes:** Straight mapping logic; key concern is portability of bitfield layout assumptions.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/mydefs.h`
- **Purpose:** Legacy IBM AML helper typedefs/macros.
- **Key symbols/config:** `int4`, `mynumber` union, `max/min`.
- **Dependencies:** Used by older AML kernels like `s_atan.c`, `e_sqrt.c`.
- **Integration role:** Compatibility shim for historical code style.
- **Risks:** Macro `max/min` can conflict if reused carelessly.
- **Study notes:** Small but pervasive in legacy files.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/powtwo.tbl`
- **Purpose:** Powers-of-two lookup table for legacy power routines.
- **Key symbols/config:** `powtwo[]` up to `2^27`.
- **Dependencies:** Included directly by old AML code paths.
- **Integration role:** Avoids recomputation/constants spread.
- **Risks:** Minimal.
- **Study notes:** Static compile-time constants only.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/root.tbl`
- **Purpose:** Initial reciprocal-sqrt seed table for `e_sqrt.c`.
- **Key symbols/config:** `inroot[128]`.
- **Dependencies:** Included by sqrt implementation.
- **Integration role:** Supplies high-quality starting point for refinement.
- **Risks:** Seed quality affects convergence/error margins.
- **Study notes:** Table targets mantissa buckets after exponent normalization.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_asincosh_data.c`
- **Purpose:** Shared data for `asinh`/`acosh` style log computations.
- **Key symbols/config:** `__asincosh_B`, `r1/r2`, `l1/l2`, `c`.
- **Dependencies:** `s_asincosh_data.h`.
- **Integration role:** Reusable split-log tables for correctly-rounded inverse hyperbolic functions.
- **Risks:** Precision partitioning is subtle; constants are tightly coupled to algorithms.
- **Study notes:** Mirrors `as_logd`-style decomposition seen in lgamma/asinh code.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_asincosh_data.h`
- **Purpose:** Declarations/macros for shared asinh/acosh data.
- **Key symbols/config:** struct `__asincosh_B_t`, aliases `B/r1/r2/l1/l2/c`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Internal API for data consumers.
- **Risks:** Low.
- **Study notes:** Naming maps directly to formulas in consuming code.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_asinh.c`
- **Purpose:** Correctly-rounded binary64 `asinh`.
- **Key symbols/config:** `__asinh`, tiny-input polynomial path, split log-based main path, `as_asinh_refine`, hard-case database fallback.
- **Dependencies:** `math_config.h`, `s_asincosh_data.h`, `ddcoremath.h`, alias helpers.
- **Integration role:** Modern CORE-MATH-derived inverse hyperbolic sine implementation.
- **Risks:** Many region thresholds and refinement triggers; sensitivity near hard-to-round inputs.
- **Study notes:** Two-stage design: fast approximation + bound test, then refine/database when needed.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_atan.c`
- **Purpose:** `atan` from IBM AML with piecewise approximations/table assists.
- **Key symbols/config:** `__atan`, helper `__signArctan`, constants/thresholds from `atnat.h`/`uatan.tbl`, explicit FE_TONEAREST guard.
- **Dependencies:** `mydefs.h`, AML tables, `fenv_private.h`.
- **Integration role:** Legacy but still active arctangent kernel.
- **Risks:** Table-index arithmetic and multiple approximation regimes; relies on nearest rounding for guarantees.
- **Study notes:** Region split by constants `A/B/C/D/E`; each region has a different approximation strategy.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_atanh_data.c`
- **Purpose:** Internal constants/tables for `atanh` implementation.
- **Key symbols/config:** polynomial coefficients `__atanh_ch/cl`, log tables (`B`, `r1/r2`, `l1/l2`), refinement tables (`t1..t4`, `LL`, `ch2`).
- **Dependencies:** `s_atanh_data.h`.
- **Integration role:** Data backend for correctly-rounded atanh similar in style to asinh/lgamma helpers.
- **Risks:** Extremely precision-sensitive constants.
- **Study notes:** Distinct sets likely map to fast path vs refine path.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_atanh_data.h`
- **Purpose:** Header exposing atanh internal data symbols/macros.
- **Key symbols/config:** aliases `CH/CL/B/R1/R2/L1/L2/T1..T4/LL/CH2`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Internal contract between atanh code and data object.
- **Risks:** Low.
- **Study notes:** Useful index when tracing atanh implementation.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_cbrt.c`
- **Purpose:** Double `cbrt` using range reduction + polynomial seed + Newton-style correction.
- **Key symbols/config:** `__cbrt`, `factor[]`, constants `CBRT2`, `SQR_CBRT2`.
- **Dependencies:** standard math + alias helper.
- **Integration role:** Standalone cubic-root routine with finite/zero/NaN handling via `frexp`.
- **Risks:** Accuracy depends on empirical polynomial and correction step.
- **Study notes:** Simpler than other kernels; mostly classic reduction-and-refine pattern.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_ceil.c`
- **Purpose:** Bit-level `ceil` fallback when builtin is not used.
- **Key symbols/config:** `__ceil`, exponent extraction with `EXTRACT_WORDS64`/`INSERT_WORDS64`.
- **Dependencies:** `math_private.h`, aliasing.
- **Integration role:** Basic rounding primitive.
- **Risks:** Edge-case handling for subunit negatives and NaN/Inf relies on exact bit logic.
- **Study notes:** Straight IEEE exponent/mantissa masking routine.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_compat_fromfp.c`
- **Purpose:** Compatibility wrapper building pre-C23 `fromfp` symbol behavior.
- **Key symbols/config:** macro-configured include of `s_compat_fromfp_main.c`, compat symbol plumbing.
- **Dependencies:** `shlib-compat`/version macros.
- **Integration role:** ABI compatibility across GLIBC versions.
- **Risks:** Mostly symbol-versioning complexity, not numeric logic.
- **Study notes:** Implementation body is in shared main file.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_compat_fromfp_main.c`
- **Purpose:** Shared core for compat `fromfp`/`fromfpx`/`ufromfp`/`ufromfpx` variants.
- **Key symbols/config:** macro-parameterized `UNSIGNED`, `INEXACT`, `FUNC`; bit-exponent extraction, rounding/domain error hooks.
- **Dependencies:** `compat_fromfp.h`, `math_private.h`, `first-versions.h`.
- **Integration role:** Single templated implementation for multiple API variants.
- **Risks:** Macro-driven compile permutations can hide variant-specific bugs.
- **Study notes:** Read with one variant mapping in mind to reduce cognitive load.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_compat_fromfpx.c`
- **Purpose:** Compat wrapper for `fromfpx` (inexact-aware signed conversion).
- **Key symbols/config:** defines `UNSIGNED=0`, `INEXACT=1`, includes main template.
- **Dependencies:** same as compat family.
- **Integration role:** Versioned symbol frontend.
- **Risks:** Symbol-compat only.
- **Study notes:** Logic lives in shared main.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_compat_ufromfp.c`
- **Purpose:** Compat wrapper for unsigned `ufromfp`.
- **Key symbols/config:** `UNSIGNED=1`, `INEXACT=0`.
- **Dependencies:** shared template machinery.
- **Integration role:** ABI-stable unsigned integer conversion.
- **Risks:** Symbol/version wiring.
- **Study notes:** Behavior inherited from `s_compat_fromfp_main.c`.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_compat_ufromfpx.c`
- **Purpose:** Compat wrapper for unsigned inexact-aware `ufromfpx`.
- **Key symbols/config:** `UNSIGNED=1`, `INEXACT=1`.
- **Dependencies:** shared template.
- **Integration role:** Completes compat quartet.
- **Risks:** Same compatibility wiring concerns.
- **Study notes:** Numeric core is shared.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_copysign.c`
- **Purpose:** `copysign` wrapper using compiler builtin.
- **Key symbols/config:** `__copysign`.
- **Dependencies:** alias helper.
- **Integration role:** Trivial sign-bit transfer primitive.
- **Risks:** Minimal.
- **Study notes:** Pure passthrough.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_cos.c`
- **Purpose:** Stub note indicating cosine implementation resides in `s_sin.c`.
- **Key symbols/config:** None here.
- **Dependencies:** N/A.
- **Integration role:** Source-layout indirection marker.
- **Risks:** None in this file.
- **Study notes:** Follow to `s_sin.c` for actual cosine kernel.

