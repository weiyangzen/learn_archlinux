# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/math-nan-payload-ldouble.h

Source group: `group-002745-4cf53919fc2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/lgamma_negl.c`
- **Purpose:** Implements `__lgamma_negl` for `-48 < x < -2` (IBM 128-bit long double), computing `log(|Gamma(x)|)` near negative zeros/poles with sign output.
- **Important symbols/configuration:** Large precomputed tables (`lgamma_zeros`, `poly_coeff`, `poly_deg`, `poly_end`, `lgamma_coeff`), helpers `lg_sinpi/lg_cospi/lg_cotpi`, forced rounding `SET_RESTORE_ROUNDL(FE_TONEAREST)`.
- **Dependencies:** `math_private.h`, `fenv_private.h`, internal libm helpers (`__log1pl`, `__ieee754_logl`, `__lgamma_productl`, trig kernels).
- **Integration role:** Core negative-argument branch used by long-double gamma/log-gamma paths for correctness near zeros and reflection regions.
- **Risks:** Heavy table/index logic (`i`, interval `j`) is fragile; accuracy relies on exact constants and rounding-mode assumptions.
- **Study notes:** Read with reflection formula and Stirling correction terms side-by-side; verify interval mapping and pole handling first.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/lgamma_productl.c`
- **Purpose:** Computes product `Π(1 + t/(x+x_eps+i)) - 1` used in lgamma adjustment steps.
- **Important symbols/configuration:** `__lgamma_productl(t, x, x_eps, n)` iterative recurrence on `ret`.
- **Dependencies:** `math_private.h`, `float.h`.
- **Integration role:** Helper for `lgamma_negl.c` when shifting arguments upward before Stirling expansion.
- **Risks:** Commented `FIXME` notes no extra precision; potential accumulated rounding error.
- **Study notes:** Check numerical sensitivity for larger `n` and tiny `x_eps/x`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/math-nan-payload-ldouble.h`
- **Purpose:** Macro to set NaN payload bits in IBM extended long double.
- **Important symbols/configuration:** `SET_NAN_PAYLOAD(flt, mant)` writes high double mantissa fields; updates only if payload nonzero.
- **Dependencies:** `union ibm_extended_long_double` layout from `ieee754.h`/math internals.
- **Integration role:** Shared NaN payload utility for ldbl-128ibm math APIs.
- **Risks:** Tightly coupled to bitfield/endianness layout.
- **Study notes:** Confirm mapping of `mant` to `mantissa0/mantissa1` in target ABI.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/math_ldbl.h`
- **Purpose:** Central bit-manipulation utilities for IBM double-double long double.
- **Important symbols/configuration:** `ldbl_extract_mantissa`, `ldbl_insert_mantissa`, `ldbl_pack/unpack`, `ldbl_canonicalize`, `ldbl_canonicalize_int`, `ldbl_nearbyint`.
- **Dependencies:** `ieee754.h`, `stdint.h`, compiler builtins (`clz`), glibc branch hints.
- **Integration role:** Foundational helper header used by many ldbl-128ibm functions for decomposition, reconstruction, canonical form.
- **Risks:** Complex normalization/borrow rules for opposite-sign low part; subtle canonical invariants.
- **Study notes:** Understand “canonical” representation and exponent-difference constraints before reading higher-level funcs.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/mpn2ldbl.c`
- **Purpose:** Converts GMP multi-precision mantissa + exponent into IBM extended `long double`.
- **Important symbols/configuration:** `__mpn_construct_long_double`, limb-size branches (`BITS_PER_MP_LIMB` 32/64), rounding carry into high part, overflow handling with `ERANGE`.
- **Dependencies:** `gmp.h`, `gmp-impl.h`, `ieee754.h`, errno/math constants.
- **Integration role:** Backend for string-to-float conversion pipeline (`strtold` path).
- **Risks:** Bit slicing differs by limb size; overflow/denormal transitions are error-prone.
- **Study notes:** Validate against boundary cases: denormals, carry into exponent max, opposite-sign low part.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/printf_fphex.c`
- **Purpose:** ldbl-128ibm specialization macro for `%a/%A` hex floating formatting.
- **Important symbols/configuration:** `PRINT_FPHEX_LONG_DOUBLE` computes normalized 112-bit-like hex mantissa (`num0/num1`) and exponent text components.
- **Dependencies:** Includes generic `stdio-common/printf_fphex.c`; relies on `union ibm_extended_long_double`.
- **Integration role:** Architecture-format hook enabling correct hex formatting for IBM long double.
- **Risks:** Many manual shifts/exponent-diff adjustments; sensitive to canonical/noncanonical low parts.
- **Study notes:** Compare with `math_ldbl.h` extraction logic—they implement related but independent transformations.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_asinhl.c`
- **Purpose:** Implements `asinhl` with piecewise formulas for tiny/medium/large magnitudes.
- **Important symbols/configuration:** Thresholds via high-word checks (`2^-56`, `2`, `2^56`), uses `__ieee754_logl`, `__log1pl`, `sqrtl`.
- **Dependencies:** `math_private.h`, `math-underflow.h`, `math_ldbl_opt.h`.
- **Integration role:** Standard libm hyperbolic inverse sine for this long-double ABI.
- **Risks:** Branch thresholds derive from high double only; must preserve signed zero/underflow behavior.
- **Study notes:** Verify transition continuity around `|x|=2` and large-argument logarithmic form.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_atanl.c`
- **Purpose:** `atanl` via table-driven argument reduction and rational approximation for small reduced `t`.
- **Important symbols/configuration:** `atantbl[84]`, polynomial coeffs `p0..p4`, `q0..q4`, saturation to `±pi/2` for huge inputs.
- **Dependencies:** `math_private.h`, `math-underflow.h`, ldbl helpers.
- **Integration role:** Primary long-double arctangent implementation.
- **Risks:** Table index rounding asymmetry intentionally avoids cancellation; easy to break if refactored.
- **Study notes:** Follow reduction identity and verify bounds `|t| <= 0.09375`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_cbrtl.c`
- **Purpose:** Cube root `cbrtl` using `frexp` decomposition, polynomial seed, exponent mod-3 correction, Newton refinement.
- **Important symbols/configuration:** Constants `CBRT2/CBRT4` and inverses; three Newton iterations.
- **Dependencies:** `math_private.h`, `math_ldbl_opt.h`.
- **Integration role:** Long-double cube-root path for IBM extended format.
- **Risks:** Accuracy depends on seed quality and canonical input behavior from `frexpl/ldexpl`.
- **Study notes:** Check sign handling and behavior for subnormals/non-finite inputs.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_ceill.c`
- **Purpose:** Implements `ceill` by splitting high/low doubles and rounding each component.
- **Important symbols/configuration:** Uses `ceil(double)` on high then low part; `ldbl_canonicalize_int` and sign-preserving zero fix.
- **Dependencies:** `math_ldbl_opt.h`, `ieee754.h`, `math_private.h`.
- **Integration role:** Correct directed rounding for IBM double-double representation.
- **Risks:** Canonicalization step is mandatory; otherwise odd-half low part can misrepresent integer results.
- **Study notes:** Compare with `floorl`/`truncl`/`roundl` family for shared pattern differences.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_compat_fromfpl.c`
- **Purpose:** Pre-C23 compatibility wrapper instantiating signed `fromfpl`.
- **Important symbols/configuration:** Defines `UNSIGNED=0`, `INEXACT=0`, includes shared main, symbol compat aliases for `GLIBC_2_25..2_43`.
- **Dependencies:** `s_compat_fromfpl_main.c`, shlib compat macros.
- **Integration role:** Preserves historical ABI symbol behavior.
- **Risks:** Macro-based alias machinery can be hard to trace and easy to mis-version.
- **Study notes:** Read together with the three sibling compat wrappers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_compat_fromfpl_main.c`
- **Purpose:** Core compat implementation for rounding long double to integer types with width/round mode controls.
- **Important symbols/configuration:** Manual extraction of high/low parts, exponent logic, `fromfp_*` helpers, `RET_TYPE` via `UNSIGNED`.
- **Dependencies:** `compat_fromfp.h`, `math_private.h`, `shlib-compat.h`, `first-versions.h`.
- **Integration role:** Shared engine for legacy `fromfpl/fromfpxl/ufromfpl/ufromfpxl`.
- **Risks:** Bit/half-bit/more-bits bookkeeping is subtle; signed-low-part subtraction path is complex.
- **Study notes:** Validate with tie cases, opposite-sign low part, and narrow widths.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_compat_fromfpxl.c`
- **Purpose:** Compat wrapper for signed inexact-reporting variant `fromfpxl`.
- **Important symbols/configuration:** `UNSIGNED=0`, `INEXACT=1`, compat alias block.
- **Dependencies:** `s_compat_fromfpl_main.c`.
- **Integration role:** ABI-preserving entry point for pre-C23 API.
- **Risks:** Same as compat alias/versioning risks.
- **Study notes:** Behavior differs from `fromfpl` only through compile-time macro flags + shared helper semantics.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_compat_ufromfpl.c`
- **Purpose:** Compat wrapper for unsigned non-inexact `ufromfpl`.
- **Important symbols/configuration:** `UNSIGNED=1`, `INEXACT=0`.
- **Dependencies:** Shared compat main.
- **Integration role:** Legacy unsigned conversion API.
- **Risks:** Width/overflow semantics differ for unsigned and can surprise callers.
- **Study notes:** Review `fromfp_max_exponent` behavior for unsigned caps.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_compat_ufromfpxl.c`
- **Purpose:** Compat wrapper for unsigned inexact variant `ufromfpxl`.
- **Important symbols/configuration:** `UNSIGNED=1`, `INEXACT=1`.
- **Dependencies:** Shared compat main.
- **Integration role:** Legacy symbol continuity.
- **Risks:** Same versioning and corner-case conversion risks.
- **Study notes:** Cross-check generated symbols with map files when debugging ABI issues.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_copysignl.c`
- **Purpose:** `copysignl` implemented via `signbit` test and negation.
- **Important symbols/configuration:** `__copysignl` plus `long_double_symbol` variant for libm/libc.
- **Dependencies:** `math.h`, `math_ldbl_opt.h`.
- **Integration role:** Fundamental sign-manipulation primitive.
- **Risks:** Relies on unary negation preserving NaN payload/sign conventions.
- **Study notes:** Very small; mainly symbol plumbing.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_cosl.c`
- **Purpose:** `cosl` with fast kernel path and `rem_pio2l` reduction for large inputs.
- **Important symbols/configuration:** thresholds near `pi/4`, switch on quadrant `n&3`, `EDOM` on infinities.
- **Dependencies:** trig kernels, `math_private.h`, ldbl opt.
- **Integration role:** Core trig function dispatching to high-accuracy kernels.
- **Risks:** Correct errno/signaling policy on Inf/NaN and reduction correctness.
- **Study notes:** Compare with `sinl`/`tanl` and `sincosl` shared reduction logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_daddl.c`
- **Purpose:** Adds two `long double` values and narrows result to `double`.
- **Important symbols/configuration:** `NARROW_ADD_TRIVIAL`.
- **Dependencies:** `math-narrow.h`.
- **Integration role:** Supports TS 18661-style narrow operations / helper entry points.
- **Risks:** Accuracy/exception behavior delegated to macro implementation.
- **Study notes:** Same pattern as `ddivl/dmull/dsubl/dsqrtl/dfmal`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_ddivl.c`
- **Purpose:** Divides `long double` values, narrows to `double`.
- **Important symbols/configuration:** `NARROW_DIV_TRIVIAL`.
- **Dependencies:** `math-narrow.h`.
- **Integration role:** Narrowing division entry point.
- **Risks:** Macro-defined exception/rounding semantics should be confirmed centrally.
- **Study notes:** Wrapper-only file.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_dfmal.c`
- **Purpose:** FMA on `long double` operands with narrowed `double` result.
- **Important symbols/configuration:** `NARROW_FMA_TRIVIAL (.., double, l)`.
- **Dependencies:** `math-narrow.h`.
- **Integration role:** Narrowing fused operation.
- **Risks:** Depends on macro guaranteeing fused semantics before narrowing.
- **Study notes:** Keep in sync with float variant `s_ffmal.c`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_dmull.c`
- **Purpose:** Multiplication with narrow-to-double result.
- **Important symbols/configuration:** `NARROW_MUL_TRIVIAL`.
- **Dependencies:** `math-narrow.h`.
- **Integration role:** Narrowing multiply.
- **Risks:** Wrapper only; macro semantics external.
- **Study notes:** Minimal.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_dsqrtl.c`
- **Purpose:** Square root with narrow-to-double result.
- **Important symbols/configuration:** `NARROW_SQRT_TRIVIAL`.
- **Dependencies:** `math-narrow.h`.
- **Integration role:** Narrowing sqrt helper.
- **Risks:** Macro-defined behavior.
- **Study notes:** Minimal wrapper.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_dsubl.c`
- **Purpose:** Subtraction with narrow-to-double result.
- **Important symbols/configuration:** `NARROW_SUB_TRIVIAL`.
- **Dependencies:** `math-narrow.h`.
- **Integration role:** Narrowing subtraction helper.
- **Risks:** External macro behavior.
- **Study notes:** Minimal wrapper.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_erfcl.c`
- **Purpose:** Placeholder indicating no standalone implementation required here.
- **Important symbols/configuration:** Comment only (`/* Not required. */`).
- **Dependencies:** None in file.
- **Integration role:** `erfc` for this target is implemented in `s_erfl.c`.
- **Risks:** None locally; potential confusion if expecting code here.
- **Study notes:** Treat as deliberate stub.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_erfl.c`
- **Purpose:** Implements both `__erfl` and `__erfcl` with many piecewise rational approximations.
- **Important symbols/configuration:** Large coefficient tables by interval; helper evaluators `neval/deval`; underflow/errno handling; `FIX_INT_FP_CONVERT_ZERO` guard.
- **Dependencies:** `math_private.h`, `math-underflow.h`, `fix-int-fp-convert-zero.h`, `__ieee754_expl`.
- **Integration role:** Primary error-function implementation for long double.
- **Risks:** Very high complexity and many interval switches; sensitive to coefficient integrity and threshold constants.
- **Study notes:** Start from interval map (`|x|` ranges) before diving into table details.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_expm1l.c`
- **Purpose:** `expm1l` with argument reduction `x = k*ln2 + r` and rational approximation for `exp(r)-1`.
- **Important symbols/configuration:** Coefficients `P*`,`Q*`, split `ln2` constants `C1/C2`, min-argument guard.
- **Dependencies:** `math_private.h`, `__expl`, `__ldexpl`.
- **Integration role:** Numerically stable exponential-minus-one primitive for long double.
- **Risks:** Range checks and reconstruction `2^k(qx+1)-1` can lose edge-case correctness if altered.
- **Study notes:** Verify NaN/Inf and extreme-negative handling first.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_fabsl.c`
- **Purpose:** Absolute value for long double, using builtin when enabled or manual bit manipulation.
- **Important symbols/configuration:** `USE_FABSL_BUILTIN` branch; manual sign folding across high/low parts.
- **Dependencies:** `math_private.h`, `math_ldbl_opt.h`.
- **Integration role:** Fundamental scalar utility with ABI-specific canonical sign behavior.
- **Risks:** Manual path must preserve canonicality when signs differ between parts.
- **Study notes:** Compare manual sign handling with classification/canonicalization rules.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_faddl.c`
- **Purpose:** Add long doubles and narrow to `float`.
- **Important symbols/configuration:** `NARROW_ADD_TRIVIAL`.
- **Dependencies:** `math-narrow.h`.
- **Integration role:** Narrowing float helper.
- **Risks:** Macro semantics external.
- **Study notes:** Mirrors double variant wrappers.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_fdivl.c`
- **Purpose:** Divide long doubles and narrow to `float`.
- **Important symbols/configuration:** `NARROW_DIV_TRIVIAL`.
- **Dependencies:** `math-narrow.h`.
- **Integration role:** Narrowing float division helper.
- **Risks:** Macro-driven behavior.
- **Study notes:** Wrapper-only.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_ffmal.c`
- **Purpose:** FMA with long-double operands, narrow to `float`.
- **Important symbols/configuration:** `NARROW_FMA_TRIVIAL (.., float, l)`.
- **Dependencies:** `math-narrow.h`.
- **Integration role:** Narrowing float fused operation.
- **Risks:** Depends on macro/fallback fused behavior.
- **Study notes:** Pair with `s_dfmal.c`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_finitel.c`
- **Purpose:** Tests finiteness of long double without branches.
- **Important symbols/configuration:** Masks high-word exponent and returns bit-test result; multiple aliases (`___finitel`, `__finitel`, `finitel`).
- **Dependencies:** `math_private.h`, ldbl opt.
- **Integration role:** Classification primitive used by public API and internals.
- **Risks:** Uses high double only; correct for this format but format-dependent.
- **Study notes:** Check symbol-version relationships when debugging link issues.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_floorl.c`
- **Purpose:** `floorl` via high/low double rounding and canonical recomposition.
- **Important symbols/configuration:** calls `floor(double)` on components, `ldbl_canonicalize_int`, sign-zero fix.
- **Dependencies:** `math_ldbl_opt.h`, `ieee754.h`, `math_private.h`.
- **Integration role:** Directed rounding function for long double.
- **Risks:** Same canonical integer edge cases as `ceill`.
- **Study notes:** Compare code path with `ceill` (mirror behavior).

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_fmal.c`
- **Purpose:** Full long-double `fmal` implementation using explicit error-splitting on IBM double-double components.
- **Important symbols/configuration:** `ext_val` type, `mul_split`, `add_split_ext`, sorted accumulation (`qsort`), forced `FE_TONEAREST`, overflow/underflow fallback logic.
- **Dependencies:** `mul_split.h`, `fenv_private.h`, `math-underflow.h`, `math-barriers.h`, `qsort`.
- **Integration role:** High-accuracy fused multiply-add core for this ABI.
- **Risks:** Complex multi-stage summation and rounding-mode interactions; sensitive to canonicalization and scale-out paths.
- **Study notes:** Follow control flow in phases: special cases, term generation, ordered summation, final pack.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_fmull.c`
- **Purpose:** Multiply long doubles and narrow to `float`.
- **Important symbols/configuration:** `NARROW_MUL_TRIVIAL`.
- **Dependencies:** `math-narrow.h`.
- **Integration role:** Narrowing float multiplication.
- **Risks:** Macro-based behavior.
- **Study notes:** Minimal wrapper.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_fpclassifyl.c`
- **Purpose:** Implements `fpclassify` for ldbl-128ibm with explicit high/low component rules.
- **Important symbols/configuration:** Classification decisions depend on high exponent and special case when high exponent at boundary `0x036...` with opposite-sign nonzero low part.
- **Dependencies:** `math_private.h`, ldbl opt.
- **Integration role:** Fundamental classification used by macros/functions.
- **Risks:** Nontrivial denormal-vs-normal distinction due to double-double representation.
- **Study notes:** The large comment table is crucial for understanding boundary encodings.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_frexpl.c`
- **Purpose:** `frexpl` decomposition into normalized fraction and exponent for IBM long double.
- **Important symbols/configuration:** Handles high/low denormals, correction for power-of-two with opposite-sign low part, adjusts low exponent relative to returned high.
- **Dependencies:** `math_private.h`, ldbl pack/unpack helpers.
- **Integration role:** Core decomposition utility for many transcendental implementations.
- **Risks:** Very subtle exponent adjustments; variable precision/canonical low-part caveats.
- **Study notes:** Validate edge cases like `2^k - tiny` and denormal low component.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_fromfpl.c`
- **Purpose:** C23 `fromfpl` wrapper instantiation (signed, no inexact report) and symbol versioning.
- **Important symbols/configuration:** `UNSIGNED=0`, `INEXACT=0`, `FUNC __fromfpl`, shared aliases for `GLIBC_2_43`.
- **Dependencies:** `s_fromfpl_main.c`.
- **Integration role:** Public C23 conversion API entry point.
- **Risks:** Alias/version macro complexity.
- **Study notes:** Logic lives in shared main file.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_fromfpl_main.c`
- **Purpose:** Shared C23 `fromfp*` engine for ldbl-128ibm (`fromfpl`, `fromfpxl`, and unsigned variants).
- **Important symbols/configuration:** `fromfp_adjust_width`, `fromfp_round`, exponent validation against width/sign, `fromfp_return`.
- **Dependencies:** `<fromfp.h>`, `math_private.h`.
- **Integration role:** Central policy layer for C23 floating->integer conversion semantics.
- **Risks:** Uses rounded value `rx`; overflow/domain checks must match standard precisely.
- **Study notes:** Compare with compat main to understand semantic differences between old/new APIs.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_fromfpxl.c`
- **Purpose:** C23 wrapper for signed inexact variant `fromfpxl`.
- **Important symbols/configuration:** `UNSIGNED=0`, `INEXACT=1`.
- **Dependencies:** `s_fromfpl_main.c`.
- **Integration role:** Public inexact-reporting conversion entry.
- **Risks:** Versioning/alias consistency.
- **Study notes:** Minimal wrapper; behavior parameterized by macros and `fromfp.h`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_fsqrtl.c`
- **Purpose:** Square root long double -> narrow float.
- **Important symbols/configuration:** `NARROW_SQRT_TRIVIAL`.
- **Dependencies:** `math-narrow.h`.
- **Integration role:** Narrowing helper.
- **Risks:** Macro semantics.
- **Study notes:** Wrapper-only.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_fsubl.c`
- **Purpose:** Subtract long doubles -> narrow float.
- **Important symbols/configuration:** `NARROW_SUB_TRIVIAL`.
- **Dependencies:** `math-narrow.h`.
- **Integration role:** Narrowing helper.
- **Risks:** Macro semantics.
- **Study notes:** Wrapper-only.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_getpayloadl.c`
- **Purpose:** Retrieves NaN payload from long double; returns `-1` if input is not NaN.
- **Important symbols/configuration:** Inspects only high double mantissa bits; `FIX_INT_FP_CONVERT_ZERO` special zero-return path.
- **Dependencies:** `math_private.h`, `fix-int-fp-convert-zero.h`.
- **Integration role:** C2x NaN payload API support.
- **Risks:** Only high-part payload is used; representation-specific.
- **Study notes:** Pair with `s_setpayloadl_main.c` for round-trip understanding.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_iscanonicall.c`
- **Purpose:** Checks whether a long double value is in canonical double-double form.
- **Important symbols/configuration:** Exponent-difference rule (`>53` or exact tie conditions), low-part subnormal handling.
- **Dependencies:** `math_private.h`, `stdint.h`.
- **Integration role:** Validity predicate for representation-invariant-sensitive functions.
- **Risks:** Canonical definition is subtle; corner cases around low-power-of-two bits.
- **Study notes:** Essential companion to `ldbl_canonicalize` and integer rounding files.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_isinfl.c`
- **Purpose:** Branchless infinity sign test (`1` for +Inf, `-1` for -Inf, `0` otherwise).
- **Important symbols/configuration:** Bit-mask arithmetic on high double.
- **Dependencies:** `math_private.h`, ldbl opt.
- **Integration role:** Low-level classification primitive.
- **Risks:** Relies on arithmetic right-shift behavior assumptions (comment notes this).
- **Study notes:** Similar style to older fdlibm bit tricks.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_isnanl.c`
- **Purpose:** Branchless NaN predicate for long double.
- **Important symbols/configuration:** High-word absolute comparison transformed via subtraction.
- **Dependencies:** `math_private.h`, ldbl opt.
- **Integration role:** NaN check helper/API symbol.
- **Risks:** Representation-specific assumption that high part determines NaN class.
- **Study notes:** Compare with `issignalingl` for quiet/signaling distinction.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_issignalingl.c`
- **Purpose:** Tests whether long double is signaling NaN.
- **Important symbols/configuration:** Toggles quiet/signaling bit (`0x0008...`) when `HIGH_ORDER_BIT_IS_SET_FOR_SNAN` is false.
- **Dependencies:** `math_private.h`, `nan-high-order-bit.h`.
- **Integration role:** IEEE signaling-NaN API support.
- **Risks:** Compile-time path for opposite NaN convention is marked untested.
- **Study notes:** For this ABI, only high double inspected.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_llrintl.c`
- **Purpose:** `llrintl` (round according to current mode to `long long`) with explicit overflow handling.
- **Important symbols/configuration:** Splits x into hi/lo integer chunks, uses `fegetround`, tie handling with low part sign, raises `FE_INVALID` on overflow.
- **Dependencies:** `fenv.h`, `math_private.h`, ldbl helpers.
- **Integration role:** Integer-conversion API honoring runtime rounding mode.
- **Risks:** Many edge branches around `LLONG_MIN/LLONG_MAX` boundaries and canonicalization.
- **Study notes:** Compare with `llroundl` (fixed halfway-away behavior) to isolate policy differences.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_llroundl.c`
- **Purpose:** `llroundl` (round half away from zero) to `long long`.
- **Important symbols/configuration:** Similar split/canonicalize path as `llrintl`, but fixed rounding rule and overflow via `__builtin_add_overflow`.
- **Dependencies:** `fenv.h`, `math_private.h`.
- **Integration role:** Standard integer rounding API.
- **Risks:** Boundary overflow and tie sign rules are delicate.
- **Study notes:** Good side-by-side diff target with `llrintl.c`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_log1pl.c`
- **Purpose:** `log1pl` with two approximation regimes: direct `log1p` polynomial near 1, transformed `z=2(x-1)/(x+1)` elsewhere.
- **Important symbols/configuration:** Large `P/Q`, `R/S` coefficient sets; split `ln2` (`C1/C2`); uses `__frexpl`.
- **Dependencies:** `math_private.h`, ldbl opt.
- **Integration role:** Critical stable primitive used by many functions (including `lgamma_negl`, `expm1`-related algorithms).
- **Risks:** Regime switching and `x<=0` handling must preserve exact special-case behavior.
- **Study notes:** Start with reduction logic (`xm1 -> x, e`) then inspect each approximation branch.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_logbl.c`
- **Purpose:** Implements IEEE `logbl` (extract unbiased exponent as long double).
- **Important symbols/configuration:** Handles zeros (`-1/fabs(x)`), NaN/Inf (`x*x`), denormal exponent correction, opposite-sign low-part adjustment.
- **Dependencies:** `math_private.h`, `fix-int-fp-convert-zero.h`.
- **Integration role:** Exponent-query utility for numeric code/tests.
- **Risks:** Exponent correction for near powers of two with signed low part is format-specific.
- **Study notes:** Compare with `frexpl`/`ilogb` logic for consistency.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_lrintl.c`
- **Purpose:** `lrintl` to `long`, honoring current rounding mode.
- **Important symbols/configuration:** Dual-path for 32-bit vs 64-bit `long`; hi/lo split and rounding-mode-specific correction; overflow invalid.
- **Dependencies:** `fenv.h`, `math_private.h`.
- **Integration role:** Standard C conversion routine.
- **Risks:** Platform-dependent `long` width logic increases complexity.
- **Study notes:** Verify behavior under each rounding mode on both ILP32 and LP64.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_lroundl.c`
- **Purpose:** `lroundl` to `long` with half-away-from-zero semantics.
- **Important symbols/configuration:** Similar structure to `lrintl`, fixed tie behavior and overflow detection.
- **Dependencies:** `fenv.h`, `math_private.h`.
- **Integration role:** Fixed-policy integer rounding API.
- **Risks:** Same platform-width and boundary complexity.
- **Study notes:** Compare with `llroundl` and `lrintl` for shared bug surfaces.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_modfl.c`
- **Purpose:** Splits long double into fractional return and integral part output.
- **Important symbols/configuration:** Bit-level exponent checks (`j0`) across high/low components; preserves sign of zero.
- **Dependencies:** `math_private.h`, ldbl pack/unpack.
- **Integration role:** Core decomposition used by callers requiring exact integer/fraction split.
- **Risks:** Boundary at bit 52/103 and NaN path require careful masking.
- **Study notes:** Good test target for signed zero and exact-integral inputs.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_nearbyintl.c`
- **Purpose:** Builds `nearbyintl` by compiling `s_rintl.c` with `USE_AS_NEARBYINTL`.
- **Important symbols/configuration:** Macro switch suppresses inexact raising path.
- **Dependencies:** Includes `s_rintl.c`.
- **Integration role:** Reuse of shared rounding engine with small policy tweak.
- **Risks:** Include-based code sharing can hide behavior differences.
- **Study notes:** Read together with `s_rintl.c` preprocessor branches.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_nextafterl.c`
- **Purpose:** `nextafterl/nexttowardl` step to adjacent representable long double toward target.
- **Important symbols/configuration:** Extensive handling for zero, overflow/underflow errno, special max magnitude constants, ULP computation adjusted for canonical double-double quirks.
- **Dependencies:** `math_private.h`, `math-barriers.h`, `float.h`.
- **Integration role:** Fundamental neighbor-step primitive.
- **Risks:** Very format-specific and complex; comments note insanity with variable precision assumptions.
- **Study notes:** Focus on ULP computation logic around powers of two and opposite-sign low part.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_nexttoward.c`
- **Purpose:** `nexttoward` for `double` toward `long double` target.
- **Important symbols/configuration:** Bit-increment/decrement on double words, underflow/overflow forcing and `ERANGE`.
- **Dependencies:** `math_private.h`, ldbl high extractor, barriers.
- **Integration role:** Cross-precision stepping API.
- **Risks:** Uses cast compare `(long double)x == y`; must align with precise semantics.
- **Study notes:** Simpler than long-double variant; mostly classic fdlibm logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_nexttowardf.c`
- **Purpose:** `nexttowardf` for `float` toward `long double`.
- **Important symbols/configuration:** Single-word increment/decrement and exception forcing.
- **Dependencies:** `math_private.h`, barriers.
- **Integration role:** Float cross-precision stepping API.
- **Risks:** Same edge semantics as `nexttoward`, but tighter float boundaries.
- **Study notes:** Straightforward fdlibm-style implementation.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_nextupl.c`
- **Purpose:** Returns least representable long double greater than `x`.
- **Important symbols/configuration:** Handles NaN, zero (`LDBL_TRUE_MIN`), max finite to `INFINITY`, and ULP adjustments like `nextafterl`.
- **Dependencies:** `math_private.h`, `float.h`, ldbl helpers.
- **Integration role:** C2x `nextup` style primitive.
- **Risks:** Same canonical/ULP complexity as `nextafterl`, with one-sided semantics.
- **Study notes:** Compare condition differences from `nextafterl(x, +inf)`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_remquol.c`
- **Purpose:** Computes IEEE remainder and quotient-significant bits (`remquo`) for long double.
- **Important symbols/configuration:** Reduces via `fmodl`, subtracts multiples of `y` (4y/2y/1y), tracks `cquo`, ensures signed zero behavior.
- **Dependencies:** `math_private.h`, `__ieee754_fmodl`.
- **Integration role:** Remainder API with quotient side-channel.
- **Risks:** Quotient-bit correctness near ties and subnormal `y` requires careful testing.
- **Study notes:** Follow sign extraction (`qs`) and reduced-domain subtraction sequence.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_rintl.c`
- **Purpose:** `rintl` core rounding-to-integer according to current mode (or nearbyint variant via macro).
- **Important symbols/configuration:** Temporarily forces `FE_TONEAREST` for canonical long-double arithmetic, then applies saved mode adjustments; canonicalize and signed-zero fixes.
- **Dependencies:** `fenv_private.h`, `math-barriers.h`, `math_ldbl_opt.h`.
- **Integration role:** Base for both `rintl` and `nearbyintl`.
- **Risks:** Rounding-mode choreography and inexact behavior are delicate.
- **Study notes:** Key file for understanding rounding semantics on IBM double-double.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_roundevenl.c`
- **Purpose:** Rounds to nearest integer with ties-to-even, independent of current rounding mode.
- **Important symbols/configuration:** Uses `__roundeven` on hi/lo doubles and tie correction when low part opposes high-part rounding.
- **Dependencies:** `math_private.h`.
- **Integration role:** C2x `roundevenl` implementation.
- **Risks:** Tie logic around noncanonical half cases must remain consistent with representation rules.
- **Study notes:** Smaller, policy-focused alternative to `rintl`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_roundl.c`
- **Purpose:** `roundl` (half away from zero) for long double using hi/lo decomposition.
- **Important symbols/configuration:** Calls `round(double)` for components; special tie correction with low-part sign; canonical integer fix.
- **Dependencies:** `math_private.h`, ldbl opt.
- **Integration role:** Standard rounding API.
- **Risks:** Halfway detection uses high/low interplay; easy regression point.
- **Study notes:** Compare with `roundevenl` and `truncl` to separate policy vs representation handling.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_scalblnl.c`
- **Purpose:** Scales long double by `2^n` where `n` is `long int`.
- **Important symbols/configuration:** Manual exponent manipulation of high/low doubles, explicit overflow/underflow returns, normalization of low part.
- **Dependencies:** `math_private.h`, ldbl helpers.
- **Integration role:** `scalblnl` API for exponent scaling.
- **Risks:** Duplicate complex logic with `scalbnl`; threshold constants (`±50000`) are heuristic bounds.
- **Study notes:** Keep synced with `s_scalbnl.c` when auditing fixes.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_scalbnl.c`
- **Purpose:** Scales long double by `2^n` where `n` is `int`.
- **Important symbols/configuration:** Same core algorithm as `scalblnl`.
- **Dependencies:** `math_private.h`.
- **Integration role:** Standard `scalbnl` API.
- **Risks:** Same as above; duplicated code increases maintenance risk.
- **Study notes:** Candidates for shared helper refactor (if ABI/perf constraints allow).

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_setpayloadl.c`
- **Purpose:** Wrapper instantiating quiet NaN payload setter.
- **Important symbols/configuration:** `SIG=0`, `FUNC __setpayloadl`, includes shared main, weak alias.
- **Dependencies:** `s_setpayloadl_main.c`.
- **Integration role:** Public `setpayloadl`.
- **Risks:** Behavior entirely delegated to shared macro body.
- **Study notes:** Read with `s_setpayloadsigl.c`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_setpayloadl_main.c`
- **Purpose:** Shared implementation for setting NaN payload (`quiet` or `signaling`) from numeric payload argument.
- **Important symbols/configuration:** Validates integer payload range (`PAYLOAD_DIG=51`), uses `SET_HIGH_BIT` from NaN convention macros, writes high-double NaN bits.
- **Dependencies:** `math_private.h`, `nan-high-order-bit.h`.
- **Integration role:** Core engine for `setpayloadl` and `setpayloadsigl`.
- **Risks:** Strict argument validity checks; any bit-width mismatch breaks conformance.
- **Study notes:** Pair with `getpayloadl` for expected encode/decode behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_setpayloadsigl.c`
- **Purpose:** Wrapper instantiating signaling NaN payload setter.
- **Important symbols/configuration:** `SIG=1`, `FUNC __setpayloadsigl`.
- **Dependencies:** shared setpayload main.
- **Integration role:** Public `setpayloadsigl`.
- **Risks:** Depends on NaN signaling-bit convention macro correctness.
- **Study notes:** Thin wrapper.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_signbitl.c`
- **Purpose:** Returns sign bit using compiler builtin.
- **Important symbols/configuration:** `___signbitl` -> `__signbitl` symbol plumbing.
- **Dependencies:** `math_ldbl_opt.h`.
- **Integration role:** Basic sign predicate API.
- **Risks:** Minimal; depends on builtin correctness for this ABI.
- **Study notes:** Mostly symbol/export layer.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_sincosl.c`
- **Purpose:** Combined `sincosl` computes sine and cosine together with shared reduction.
- **Important symbols/configuration:** Fast kernel for small args; `rem_pio2l` + quadrant switch for general args; `EDOM` on Inf.
- **Dependencies:** trig kernels, `math_private.h`.
- **Integration role:** Performance-oriented dual-output trig API.
- **Risks:** Correct sign/quadrant mapping is critical.
- **Study notes:** Good reference for unified trig reduction flow.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_sinl.c`
- **Purpose:** `sinl` implementation via kernel + argument reduction.
- **Important symbols/configuration:** small-argument threshold around `pi/4`, NaN/Inf handling, quadrant switch.
- **Dependencies:** `math_private.h`, ldbl opt.
- **Integration role:** Core sine API.
- **Risks:** Same reduction/sign mapping sensitivity as `cosl/tanl`.
- **Study notes:** Almost parallel structure to `cosl.c`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_tanhl.c`
- **Purpose:** `tanhl` with piecewise formulas (`expm1`-based) for tiny/medium/large inputs.
- **Important symbols/configuration:** thresholds `2^-57`, `1`, `40`; uses `__expm1l`; returns `1-tiny` for huge finite x.
- **Dependencies:** `math_private.h`, `math-underflow.h`, ldbl opt.
- **Integration role:** Hyperbolic tangent API.
- **Risks:** Ensuring correct inexact/underflow and sign-symmetric behavior.
- **Study notes:** Branch map is compact and easy to verify numerically.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_tanl.c`
- **Purpose:** `tanl` via kernel and `rem_pio2l` reduction.
- **Important symbols/configuration:** small-angle direct kernel; NaN/Inf -> NaN with `EDOM`; odd/even quadrant selects reciprocal sign through kernel flag.
- **Dependencies:** trig kernels, `math_private.h`.
- **Integration role:** Core tangent API.
- **Risks:** Kernel flag `1-((n&1)<<1)` is terse and easy to misread.
- **Study notes:** Check parity mapping carefully when debugging sign errors.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_totalorderl.c`
- **Purpose:** Implements IEEE total ordering for long doubles (`totalorderl`), including NaNs.
- **Important symbols/configuration:** High-part adjusted compare by sign-bit transform; low part only compared when significant; symbol version split (`GLIBC_2_31`) with compat wrapper.
- **Dependencies:** `nan-high-order-bit.h`, `shlib-compat.h`, `math_private.h`.
- **Integration role:** Deterministic ordering primitive for APIs/tests requiring total order.
- **Risks:** NaN convention macro has unimplemented branch (`#error not implemented`) for alternate signaling-bit policy.
- **Study notes:** Understand “low part significance” rules for NaN/Inf/zero cases.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_totalordermagl.c`
- **Purpose:** Total ordering by magnitude (`totalordermagl`).
- **Important symbols/configuration:** Clears sign before high-part compare, then low-part compare with sign-adjusted ordering; versioning/compat like `totalorderl`.
- **Dependencies:** same as `s_totalorderl.c`.
- **Integration role:** Absolute-value total ordering API.
- **Risks:** Same alternate-NaN-convention unimplemented path.
- **Study notes:** Compare with `totalorderl` to isolate sign handling differences.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_truncl.c`
- **Purpose:** `truncl` (toward zero) with hi/lo double decomposition.
- **Important symbols/configuration:** rounds high with `trunc`, low with `floor/ceil` based on sign when high is integral; canonicalize and signed-zero fix.
- **Dependencies:** `math_private.h`, ldbl opt.
- **Integration role:** Standard truncation API.
- **Risks:** Correct low-part direction depends on high sign and canonicalization.
- **Study notes:** Shared structure with `floorl/ceill/roundl` family.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_ufromfpl.c`
- **Purpose:** C23 unsigned `ufromfpl` wrapper.
- **Important symbols/configuration:** `UNSIGNED=1`, `INEXACT=0`, shared versioned alias logic.
- **Dependencies:** `s_fromfpl_main.c`.
- **Integration role:** Public unsigned conversion API.
- **Risks:** Macro-generated ABI surface.
- **Study notes:** Thin wrapper.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/s_ufromfpxl.c`
- **Purpose:** C23 unsigned inexact-reporting `ufromfpxl` wrapper.
- **Important symbols/configuration:** `UNSIGNED=1`, `INEXACT=1`.
- **Dependencies:** `s_fromfpl_main.c`.
- **Integration role:** Public unsigned conversion API variant.
- **Risks:** Same wrapper/versioning considerations.
- **Study notes:** Thin wrapper.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128ibm/strtold_l.c`
- **Purpose:** Locale-aware `strtold_l`/`wcstold_l` front-end for ldbl-128ibm, instantiated from generic `strtod_l.c`.
- **Important symbols/configuration:** Type-selection macros (`FLOAT`, `FLT`, `MPN2FLOAT=__mpn_construct_long_double`), wide-char vs narrow-char symbol setup.
- **Dependencies:** generic `strtod_l.c`, `__mpn_construct_long_double`, libc symbol/version macros.
- **Integration role:** Entry point connecting generic parser with IBM long-double construction backend.
- **Risks:** Macro-heavy generation makes control flow non-obvious; symbol aliasing differs under `__LONG_DOUBLE_MATH_OPTIONAL`.
- **Study notes:** Treat as specialization glue; actual parsing logic resides in shared `strtod_l.c`.

