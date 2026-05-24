# Research: sources/base-system/glibc/sysdeps/ieee754/ldbl-128/math-nan-payload-ldouble.h

Source group: `group-002740-3c8ae0d43302`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/lgamma_negl.c`
- Purpose: Implements `__lgamma_negl` for `_Float128` on `-50 < x < -2`, with sign handling via `signgamp`.
- Key symbols/config: Large precomputed tables (`lgamma_zeros`, `poly_coeff`, `lgamma_coeff`), helpers `lg_sinpi/lg_cospi/lg_cotpi`, `SET_RESTORE_ROUNDL(FE_TONEAREST)`.
- Dependencies: `math_private.h`, `fenv_private.h`, internal libm entry points (`__log1pl`, `__ieee754_logl`, `__lgamma_productl`, trigs).
- Integration role: Critical negative-argument branch for `lgammal`, combining reflection identity + Stirling-based gamma ratio + near-zero expansions.
- Risks/study notes: Extremely table-sensitive; branch split (`i<2` polynomial vs Stirling path) and cancellation-control (`log` vs `log1p`) are core accuracy points.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/lgamma_productl.c`
- Purpose: Computes product `Π(1 + t/(x+x_eps+i)) - 1` for `i=0..n-1`.
- Key symbols/config: `__lgamma_productl`, compensated accumulation (`ret`, `ret_eps`), `mul_splitl` high/low splitting.
- Dependencies: `mul_splitl.h`, `math_private.h`.
- Integration role: Helper used by `lgamma_negl.c` to adjust gamma ratios after argument shifting.
- Risks/study notes: Assumes `x_eps/x` is small and higher-order terms can be neglected; correctness relies on cancellation-aware error tracking.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/math-nan-payload-ldouble.h`
- Purpose: Macro to set NaN payload bits in ldbl-128 representation.
- Key symbols/config: `SET_NAN_PAYLOAD(flt, mant)` writing `mantissa2/3`.
- Dependencies: `union ieee854_long_double` layout from IEEE headers.
- Integration role: Shared low-level support for NaN payload APIs.
- Risks/study notes: Bitfield-layout dependent; only stores when resulting payload is nonzero.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/math_ldbl.h`
- Purpose: ldbl-128 bit-manipulation utilities and type glue.
- Key symbols/config: `ieee854_long_double_shape_type`, `GET/SET_LDOUBLE_*` macros, `_Float128 long double` alias + `L(x)` literal macro.
- Dependencies: endianness via `__FLOAT_WORD_ORDER`, `<stdint.h>`, `<endian.h>`.
- Integration role: Foundational header used by many ldbl-128 math routines.
- Risks/study notes: Strong ABI/layout assumptions; this aliasing model is central to sharing `_Float128` code with `long double`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/mpn2ldbl.c`
- Purpose: Builds a binary128 `long double` from GMP limbs + exponent + sign.
- Key symbols/config: `__mpn_construct_long_double`, `BITS_PER_MP_LIMB` split paths (32/64), bias add.
- Dependencies: GMP internals (`gmp.h`, `gmp-impl.h`), `<ieee754.h>`, `LDBL_MANT_DIG`.
- Integration role: Backend helper for decimal/hex string-to-float conversion path.
- Risks/study notes: Exact limb/mantissa packing must match target ABI; guarded compile-time error for unknown limb sizes.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/printf_fphex.c`
- Purpose: Instantiates long-double `%a/%A` hexadecimal formatting.
- Key symbols/config: `PRINT_FPHEX_LONG_DOUBLE` macro invocation.
- Dependencies: local `printf_fphex_macros.h`, shared engine `stdio-common/printf_fphex.c`.
- Integration role: Wiring file that binds generic formatter to ldbl-128 layout.
- Risks/study notes: Logic mostly delegated; correctness depends on macro contract and union layout.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/printf_fphex_macros.h`
- Purpose: Core extraction/format macro for ldbl-128 hex float printing.
- Key symbols/config: `PRINT_FPHEX(...)`, mantissa packing into `num0/num1`, exponent/sign handling incl. subnormals.
- Dependencies: `_itoa_word/_itoa`, `assert`, ieee union fields.
- Integration role: Reused by print path to render binary128 mantissa/exponent exactly.
- Risks/study notes: Very format-sensitive; denormal exponent treatment and zero-padding widths are key compliance points.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_asinhl.c`
- Purpose: `_Float128` `asinh` implementation.
- Key symbols/config: piecewise formulas by magnitude, constants `ln2`, `huge`; underflow guard for tiny x.
- Dependencies: `math_private.h`, `math-underflow.h`, `__ieee754_logl`, `__log1pl`, `sqrtl`.
- Integration role: Public `asinhl` via `libm_alias_ldouble`.
- Risks/study notes: Bit-threshold branches (`ix`) are architecture-specific tuning for accuracy/exception behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_atanl.c`
- Purpose: 128-bit `atanl` with table-based argument reduction + rational polynomial.
- Key symbols/config: `atantbl[84]`, polynomial coeffs `p0..p4/q0..q4`, special-case saturation.
- Dependencies: `math_private.h`, underflow helper, table constants.
- Integration role: Main inverse tangent for ldbl-128 ABI.
- Risks/study notes: Uses bit-field decoding and nearest-table indexing asymmetry to limit cancellation; table integrity is critical.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_cbrtl.c`
- Purpose: Long-double cube root via frexp reduction + polynomial seed + Newton iterations.
- Key symbols/config: constants `CBRT2/4` and inverses; 3 Newton steps.
- Dependencies: `__frexpl`, `__ldexpl`, `math_private.h`.
- Integration role: `cbrtl` entry for ldbl-128.
- Risks/study notes: Accuracy depends on initial polynomial and exponent remainder handling (`e mod 3`).

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_ceill.c`
- Purpose: `ceill` via bit twiddling (or builtin).
- Key symbols/config: exponent extraction `j0`, masking/round increment paths for high/low mantissa words.
- Dependencies: `GET/SET_LDOUBLE_WORDS64`.
- Integration role: Standard rounding-up primitive.
- Risks/study notes: Edge cases at bit boundaries (`j0<0`, `j0==48`, `j0>111`) are correctness hotspots.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_compat_fromfpl.c`
- Purpose: Instantiates pre-C23 compat `fromfp` (`intmax_t`, no inexact signaling variant).
- Key symbols/config: `UNSIGNED=0`, `INEXACT=0`, `FUNC=__compat_fromfpl`, compat symbol macros.
- Dependencies: shared template `s_compat_fromfpl_main.c`, `SHLIB_COMPAT`.
- Integration role: ABI/version bridge for older libm symbol versions.
- Risks/study notes: Symbol-versioning glue is the main complexity, not numeric logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_compat_fromfpl_main.c`
- Purpose: Core implementation of old `fromfp`/`ufromfp` integer conversion semantics.
- Key symbols/config: explicit mantissa/exponent extraction, width clamping, round-bit detection (`half_bit/more_bits`), `fromfp_round_and_return`.
- Dependencies: `compat_fromfp.h`, `math_private.h`, `shlib-compat.h`.
- Integration role: Shared engine for four compat wrappers (`signed/unsigned` × `fromfp/fromfpx`).
- Risks/study notes: Correct rounding and overflow-domain behavior relies on careful shift math around 113-bit significand.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_compat_fromfpxl.c`
- Purpose: Compat `fromfpx` wrapper (signed + inexact-aware variant).
- Key symbols/config: `UNSIGNED=0`, `INEXACT=1`, symbol-compat aliases.
- Dependencies: `s_compat_fromfpl_main.c`.
- Integration role: Exposes historical `fromfpx` ABI.
- Risks/study notes: Shares template risks; wrapper mainly version plumbing.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_compat_ufromfpl.c`
- Purpose: Compat `ufromfp` wrapper (unsigned, non-inexact form).
- Key symbols/config: `UNSIGNED=1`, `INEXACT=0`.
- Dependencies: shared compat template.
- Integration role: Historical unsigned API compatibility.
- Risks/study notes: Unsigned overflow boundary checks driven by template logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_compat_ufromfpxl.c`
- Purpose: Compat `ufromfpx` wrapper (unsigned + inexact-aware).
- Key symbols/config: `UNSIGNED=1`, `INEXACT=1`.
- Dependencies: shared compat template + symbol version macros.
- Integration role: Completes compat matrix.
- Risks/study notes: Mostly ABI wiring.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_copysignl.c`
- Purpose: `copysignl` for ldbl-128.
- Key symbols/config: builtin fast path or manual sign-bit splice on MSW.
- Dependencies: `GET/SET_LDOUBLE_MSW64`.
- Integration role: Fundamental sign utility used across libm and user code.
- Risks/study notes: Must preserve payload/magnitude bits exactly.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_cosl.c`
- Purpose: `cosl` with kernel path and `π/2` argument reduction.
- Key symbols/config: small-angle threshold, `__ieee754_rem_pio2l`, quadrant switch.
- Dependencies: kernel trig routines, errno for `cos(Inf)`.
- Integration role: Primary cosine implementation.
- Risks/study notes: Correct quadrant mapping and Inf/NaN signaling behavior are key.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_daddl.c`
- Purpose: Add two `_Float128`, narrow to `double`.
- Key symbols/config: `NARROW_ADD_ROUND_TO_ODD`.
- Dependencies: `math-narrow.h`, union layout.
- Integration role: Mixed-precision helper for C TS 18661 style APIs / aliases.
- Risks/study notes: Relies on round-to-odd strategy to avoid double-rounding errors.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_ddivl.c`
- Purpose: Divide `_Float128`, narrow to `double`.
- Key symbols/config: `NARROW_DIV_ROUND_TO_ODD(..., false)`.
- Dependencies: `math-narrow.h`.
- Integration role: Double-result division from long-double inputs.
- Risks/study notes: Tininess mode parameter impacts exception behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_dfmal.c`
- Purpose: FMA on `_Float128` args, narrow to `double`.
- Key symbols/config: `NARROW_FMA_ROUND_TO_ODD(..., false)`.
- Dependencies: `math-narrow.h`.
- Integration role: Correctly rounded fused op for narrowed double API.
- Risks/study notes: FMA + narrowing is sensitive to intermediate precision/exception semantics.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_dmull.c`
- Purpose: Multiply `_Float128`, narrow to `double`.
- Key symbols/config: `NARROW_MUL_ROUND_TO_ODD`.
- Dependencies: `math-narrow.h`, tininess parameter.
- Integration role: Mixed-precision multiply endpoint.
- Risks/study notes: Same double-rounding avoidance pattern as sibling files.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_dsqrtl.c`
- Purpose: Sqrt `_Float128`, narrow to `double`.
- Key symbols/config: `NARROW_SQRT_ROUND_TO_ODD`.
- Dependencies: `math-narrow.h`.
- Integration role: Narrowed sqrt wrapper.
- Risks/study notes: Correct NaN/signaling propagation delegated to macro engine.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_dsubl.c`
- Purpose: Subtract `_Float128`, narrow to `double`.
- Key symbols/config: `NARROW_SUB_ROUND_TO_ODD`.
- Dependencies: `math-narrow.h`.
- Integration role: Mixed-precision subtraction endpoint.
- Risks/study notes: Mostly template-driven behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_erfcl.c`
- Purpose: Placeholder stating erfc-specific file not required in this variant.
- Key symbols/config: None.
- Dependencies: None.
- Integration role: Build-system marker; actual `erfc` logic is in `s_erfl.c`.
- Risks/study notes: Ensure no duplicate symbol generation.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_erfl.c`
- Purpose: Implements both `__erfl` and `__erfcl` with many piecewise rational approximations.
- Key symbols/config: Huge coefficient tables (`TN*`, `TD*`, `RNr*`, `RDr*`, constants `C13a/b`…); helpers `neval/deval`.
- Dependencies: `math_private.h`, underflow/errno helpers, `__ieee754_expl`.
- Integration role: Core erf/erfc implementation for ldbl-128.
- Risks/study notes: Heavily region-partitioned; table indexing by exponent/magnitude is accuracy-critical and hard to audit manually.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_expm1l.c`
- Purpose: Implements `expm1l` via ln2 range reduction and rational approximation.
- Key symbols/config: coeffs `P0..P7/Q0..Q7`, split `ln2` (`C1`,`C2`), `minarg` cutoff.
- Dependencies: `__expl`, `__ldexpl`, underflow helpers.
- Integration role: Numerically stable `exp(x)-1` primitive used directly and by other functions (`tanh`, etc.).
- Risks/study notes: Carefully avoids catastrophic cancellation near zero and special-case underflow/NaN/Inf paths.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_f64xaddf128.c`
- Purpose: `_Float128 + _Float128 -> _Float64x`.
- Key symbols/config: conditional path on `__HAVE_FLOAT64X_LONG_DOUBLE && __HAVE_DISTINCT_FLOAT128`.
- Dependencies: `math-narrow.h`.
- Integration role: Cross-type arithmetic API plumbing.
- Risks/study notes: `#undef _Float128` avoids wrong alias signatures when `_Float128` differs from `long double`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_f64xdivf128.c`
- Purpose: `_Float128 / _Float128 -> _Float64x`.
- Key symbols/config: `NARROW_DIV_ROUND_TO_ODD`, `TININESS_AFTER_ROUNDING`.
- Dependencies: `math-narrow.h`, `tininess.h`.
- Integration role: Float64x narrowing divide helper.
- Risks/study notes: Exception timing depends on tininess mode.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_f64xfmaf128.c`
- Purpose: `_Float128` FMA to `_Float64x`.
- Key symbols/config: only compiled when float64x-long-double and distinct float128 are both true.
- Dependencies: `math-narrow.h`, `tininess.h`.
- Integration role: Conditional symbol provider; else handled by alias elsewhere.
- Risks/study notes: Build-config-dependent symbol presence is important for ABI consistency.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_f64xmulf128.c`
- Purpose: `_Float128 * _Float128 -> _Float64x`.
- Key symbols/config: narrow-to-odd macro or trivial path.
- Dependencies: `math-narrow.h`, `tininess.h`.
- Integration role: Float64x narrowing multiply.
- Risks/study notes: Same conditional-ABI pattern as other `f64x*` files.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_f64xsqrtf128.c`
- Purpose: `sqrt(_Float128) -> _Float64x`.
- Key symbols/config: conditional compilation; `NARROW_SQRT_ROUND_TO_ODD`.
- Dependencies: `math-narrow.h`.
- Integration role: float64x sqrt provider when needed.
- Risks/study notes: Alternative alias path when not distinct types.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_f64xsubf128.c`
- Purpose: `_Float128 - _Float128 -> _Float64x`.
- Key symbols/config: narrow/sub macros with compile-time capability checks.
- Dependencies: `math-narrow.h`.
- Integration role: float64x subtraction narrowing entry.
- Risks/study notes: Trivial-vs-precise narrowing path selected by target configuration.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_fabsl.c`
- Purpose: `fabsl` via compiler builtin.
- Key symbols/config: `__fabsl`, `libm_alias_ldouble`.
- Dependencies: minimal (`math_private.h` mostly for consistency).
- Integration role: Absolute value primitive.
- Risks/study notes: Straightforward; correctness delegated to compiler builtin semantics.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_faddl.c`
- Purpose: `_Float128 + _Float128 -> float`.
- Key symbols/config: `NARROW_ADD_ROUND_TO_ODD`.
- Dependencies: `math-narrow.h`.
- Integration role: Narrowed float add API.
- Risks/study notes: Template-driven, rounding strategy protects against double rounding.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_fdivl.c`
- Purpose: `_Float128 / _Float128 -> float`.
- Key symbols/config: `NARROW_DIV_ROUND_TO_ODD(..., false)`.
- Dependencies: `math-narrow.h`.
- Integration role: Narrowed float division.
- Risks/study notes: Exception/tininess behavior encoded by macro parameter.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_ffmal.c`
- Purpose: `_Float128` fused multiply-add -> float.
- Key symbols/config: `NARROW_FMA_ROUND_TO_ODD`.
- Dependencies: `math-narrow.h`.
- Integration role: Narrowed float FMA endpoint.
- Risks/study notes: Inherits complexity from macro implementation.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_finitel.c`
- Purpose: Branchless `finitel` test.
- Key symbols/config: exponent mask compare trick returning 0/1.
- Dependencies: bit extraction macro.
- Integration role: Classification helper for finite checks.
- Risks/study notes: Uses precise exponent bit assumptions for binary128.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_floorl.c`
- Purpose: `floorl` via bit manipulation (or builtin).
- Key symbols/config: exponent-driven masking/addition logic mirroring `ceill` with sign-inverted behavior.
- Dependencies: `GET/SET_LDOUBLE_WORDS64`.
- Integration role: Core rounding-down primitive.
- Risks/study notes: Boundary conditions at mantissa split (`j0=48`) are subtle.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_fmal.c`
- Purpose: Full software `fmal` fallback with correct rounding/exception behavior.
- Key symbols/config: extensive scaling/edge-case normalization, Dekker product split, Knuth summation, temporary FE mode changes, round-to-odd correction.
- Dependencies: `fenv`, `math-barriers.h`, `tininess.h`, ieee union fields.
- Integration role: High-precision core for ternary fused op when builtin not used.
- Risks/study notes: Most complex file in set; correctness depends on FE environment handling, tininess mode, and numerous extreme-exponent branches.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_fmull.c`
- Purpose: `_Float128 * _Float128 -> float`.
- Key symbols/config: `NARROW_MUL_ROUND_TO_ODD`.
- Dependencies: `math-narrow.h`.
- Integration role: Narrowed float multiply.
- Risks/study notes: Template/ABI-driven.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_fpclassifyl.c`
- Purpose: Implements `fpclassify` for ldbl-128.
- Key symbols/config: exponent/mantissa decode into `FP_ZERO/SUBNORMAL/NORMAL/NAN/INFINITE`.
- Dependencies: `math_private.h`.
- Integration role: Base classification utility used by macros/APIs.
- Risks/study notes: Must stay synchronized with binary128 encoding.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_frexpl.c`
- Purpose: Optimized `frexpl` (2025+) for binary128.
- Key symbols/config: fast normal-number path, subnormal normalization via `*2^114`, `EXPONENT_BIAS`.
- Dependencies: bit macros + libm alias.
- Integration role: Performance-sensitive decomposition primitive used widely (e.g., `cbrtl`, `log1pl`).
- Risks/study notes: Zero/Inf/NaN path returns `x+x` with `*eptr=0`; subnormal scaling correctness is key.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_fromfpl.c`
- Purpose: C23 `fromfp` wrapper (signed, non-inexact).
- Key symbols/config: `UNSIGNED=0`, `INEXACT=0`, symbol versioning to `GLIBC_2_43` in shared builds.
- Dependencies: `s_fromfpl_main.c`.
- Integration role: Public entrypoint instantiation.
- Risks/study notes: Wrapper semantics are template-controlled; ABI version tags are critical.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_fromfpl_main.c`
- Purpose: Core C23 `fromfp` / `ufromfp` logic for ldbl-128.
- Key symbols/config: `fromfp_adjust_width`, `fromfp_round`, exponent check vs `fromfp_max_exponent`, `fromfp_return/domain_error`.
- Dependencies: `<fromfp.h>`, `math_private.h`.
- Integration role: Shared engine for modern conversion APIs.
- Risks/study notes: Distinguishes domain overflow from finite rounding; signed negative boundary check includes mantissa nonzero condition.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_fromfpxl.c`
- Purpose: C23 `fromfpx` wrapper (signed + inexact-reporting flavor).
- Key symbols/config: `UNSIGNED=0`, `INEXACT=1`.
- Dependencies: shared main template.
- Integration role: Completes modern signed conversion variant.
- Risks/study notes: Mostly symbol/template instantiation.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_fsqrtl.c`
- Purpose: `sqrt(_Float128)` narrowed to `float`.
- Key symbols/config: `NARROW_SQRT_ROUND_TO_ODD`.
- Dependencies: `math-narrow.h`.
- Integration role: Narrowed float sqrt API.
- Risks/study notes: Macro path carries exception/rounding semantics.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_fsubl.c`
- Purpose: `_Float128 - _Float128 -> float`.
- Key symbols/config: `NARROW_SUB_ROUND_TO_ODD`.
- Dependencies: `math-narrow.h`.
- Integration role: Narrowed float subtraction endpoint.
- Risks/study notes: Same narrowing caveats as siblings.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_getpayloadl.c`
- Purpose: Extract NaN payload as `_Float128` numeric value.
- Key symbols/config: validates NaN, strips sign/exponent/quiet bit context, normalizes payload bits via `clz` and explicit word construction.
- Dependencies: bit macros, builtins `__builtin_clzll`.
- Integration role: C payload API support.
- Risks/study notes: Non-NaN returns `-1`; transformation is bit-level and subtle for high/low-word-only payloads.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_isinfl.c`
- Purpose: Branchless infinity sign test (`1`, `-1`, or `0`).
- Key symbols/config: word-level arithmetic/bit ops on exponent and sign.
- Dependencies: `GET_LDOUBLE_WORDS64`.
- Integration role: Legacy/classification helper.
- Risks/study notes: Compact bit trick; relies on two’s-complement behavior assumptions used throughout glibc math code.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_isnanl.c`
- Purpose: Branchless NaN test.
- Key symbols/config: manipulates combined high/low bits, compares against inf pattern.
- Dependencies: bit macros.
- Integration role: Core `isnanl` implementation.
- Risks/study notes: Must preserve signaling/quiet distinction neutrality (just classification).

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_issignalingl.c`
- Purpose: Detect signaling NaN for ldbl-128.
- Key symbols/config: conditional logic on `HIGH_ORDER_BIT_IS_SET_FOR_SNAN`; toggles quiet/signaling bit in one convention.
- Dependencies: `nan-high-order-bit.h`, bit macros.
- Integration role: Supports NaN exception semantics and total ordering logic.
- Risks/study notes: Convention-dependent behavior; architecture macro must match hardware NaN encoding.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_llrintl.c`
- Purpose: `llrintl` respecting current rounding mode.
- Key symbols/config: rounding-via-`two112` trick, explicit overflow exception handling (`FE_INVALID/FE_INEXACT`), overflow fix macro.
- Dependencies: `fenv.h`, `fix-fp-int-convert-overflow.h`.
- Integration role: float→`long long` conversion primitive with IEEE exception semantics.
- Risks/study notes: Overflow corner cases near `LLONG_MIN/MAX` are explicitly patched for platform quirks.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_llroundl.c`
- Purpose: `llroundl` (round half away from zero to `long long`).
- Key symbols/config: manual bit rounding based on exponent region; explicit invalid exception paths.
- Dependencies: `fenv.h`, overflow-fix config.
- Integration role: Standard C rounding conversion function.
- Risks/study notes: Separate handling for `j0<48`, `48..111`, and huge exponents; signed overflow behavior guarded by compile-time fixes.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_log1pl.c`
- Purpose: High-accuracy `log1pl`.
- Key symbols/config: two rational forms (for `log1p`-small vs transformed `log`), large coefficient sets `P*/Q*`, `R*/S*`, split ln2 constants.
- Dependencies: `__frexpl`, underflow helper, `fabsl`.
- Integration role: Critical primitive for many numerically sensitive formulas.
- Risks/study notes: Piecewise switching on exponent range and `sqrth` controls cancellation; correct handling of `x=-1` and `x<-1` domain is explicit.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_logbl.c`
- Purpose: `logbl` returns unbiased exponent-like value.
- Key symbols/config: inf/zero/NaN handling, subnormal normalization via leading-zero count.
- Dependencies: `GET_LDOUBLE_WORDS64`, `__builtin_clzll`.
- Integration role: IEEE logb API implementation.
- Risks/study notes: Domain exceptions delegated via divide by zero / multiplication behavior per IEEE conventions.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_lrintl.c`
- Purpose: `lrintl` (round according to current mode to `long`).
- Key symbols/config: same `two112` rounding strategy as `llrintl` with 32/64-bit `long` branches.
- Dependencies: `fenv`, overflow fix macros.
- Integration role: Long-int conversion path.
- Risks/study notes: Width-dependent branches make portability-sensitive correctness points.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_lroundl.c`
- Purpose: `lroundl` (half-away-from-zero) to `long`.
- Key symbols/config: exponent-region bit rounding; overflow invalid exception logic conditioned on `sizeof(long)`.
- Dependencies: `fenv`, overflow fix macros.
- Integration role: Standard conversion API implementation.
- Risks/study notes: Signed overflow detection via `result == LONG_MIN` on positive side is subtle but intentional.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_modfl.c`
- Purpose: `modfl` splits integer and fractional parts.
- Key symbols/config: exponent-based masking; preserves signed zero and handles NaN/inf special cases.
- Dependencies: bit extraction/set macros.
- Integration role: Decomposition primitive for numeric code.
- Risks/study notes: Must avoid exceptions and preserve sign conventions exactly.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_nearbyintl.c`
- Purpose: `nearbyintl` rounds per current mode without raising inexact.
- Key symbols/config: `feholdexcept/fesetenv` around two112-add/sub trick.
- Dependencies: `fenv`, `math-barriers.h`.
- Integration role: Exception-suppressed rounding primitive.
- Risks/study notes: FE environment restore correctness is central; small-negative-zero sign fix included.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_nextafterl.c`
- Purpose: `nextafterl` step one ulp from `x` toward `y`.
- Key symbols/config: manual increment/decrement of high/low words by sign/order relation; ERANGE on over/underflow.
- Dependencies: `math-barriers.h`, errno.
- Integration role: Directed rounding primitive for ulp stepping.
- Risks/study notes: Bitwise neighbor logic across sign domains is tricky; explicit underflow flag forcing via multiply.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_nexttoward.c`
- Purpose: `nexttoward` for `double` toward `_Float128`.
- Key symbols/config: same ulp-step logic adapted to double word layout.
- Dependencies: double word macros (`EXTRACT_WORDS/INSERT_WORDS`) + ldbl extraction.
- Integration role: Cross-precision directed-step API.
- Risks/study notes: Compares `(_Float128)x` to `y`; errno/exception behavior mirrors `nextafter`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_nexttowardf.c`
- Purpose: `nexttowardf` for `float` toward `_Float128`.
- Key symbols/config: float-word stepping with sign-aware increment/decrement.
- Dependencies: float word macros + ldbl extraction.
- Integration role: Float variant of cross-precision stepping.
- Risks/study notes: Similar branch complexity; correct tiny-subnormal creation from zero is important.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_nextupl.c`
- Purpose: `nextupl` returns least representable ldbl-128 greater than `x`.
- Key symbols/config: NaN pass-through, zero -> `LDBL_TRUE_MIN`, sign-separated bit step.
- Dependencies: bit macros, `isinf`.
- Integration role: C23 nextup API implementation.
- Risks/study notes: For negative values, stepping “up” means decreasing magnitude (bit decrement path).

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_remquol.c`
- Purpose: Computes remainder + low bits of quotient (`remquo`).
- Key symbols/config: initial reduction via `fmodl(x,8y)`, subtractive quotient accumulation `cquo`, sign combine `qs`.
- Dependencies: `__ieee754_fmodl`, `fabsl`.
- Integration role: IEEE remainder-with-quotient API.
- Risks/study notes: Branches for tiny `y` vs normal `y_half` avoid underflow/precision pitfalls.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_rintl.c`
- Purpose: `rintl` rounds to integer per current mode and may raise inexact.
- Key symbols/config: two112 add/sub trick, explicit inf/NaN handling.
- Dependencies: bit macros.
- Integration role: Core rounding primitive.
- Risks/study notes: Simpler than `nearbyintl` because it does not preserve exception flags.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_roundevenl.c`
- Purpose: `roundevenl` (ties-to-even independent of current mode).
- Key symbols/config: detailed bit-position logic across exponent ranges; constants `BIAS`, `MANT_DIG`, `MAX_EXP`.
- Dependencies: bit macros.
- Integration role: C23 ties-to-even integer rounding API.
- Risks/study notes: Many exponent regimes; correctness hinges on exact guard/round/sticky bit interpretation.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_roundl.c`
- Purpose: `roundl` (half away from zero) using bit operations.
- Key symbols/config: exponent-based masking and half-ulp add.
- Dependencies: bit macros.
- Integration role: Standard rounding API.
- Risks/study notes: Distinct from `rint`/`nearbyint` semantics; handles inf/NaN by `x+x`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_scalblnl.c`
- Purpose: `scalblnl(x,n)` scales by `2^n` using exponent manipulation.
- Key symbols/config: constants `two114`, `twom114`, overflow/underflow guards `huge/tiny`.
- Dependencies: word macros, `copysignl`.
- Integration role: Long-int exponent scaling primitive.
- Risks/study notes: Manual normalization of subnormals and hard `n` bounds (`±50000`) enforce behavior.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_scalbnl.c`
- Purpose: `scalbnl(x,n)` int-exponent version of same algorithm.
- Key symbols/config: nearly identical to `scalblnl` but `int n`.
- Dependencies: same as above.
- Integration role: Core scaling function used by higher-level APIs.
- Risks/study notes: Duplicate logic increases maintenance risk if one file changes without the other.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_setpayloadl.c`
- Purpose: Wrapper instantiating quiet-NaN payload setter.
- Key symbols/config: `SIG=0`, `FUNC=__setpayloadl`.
- Dependencies: `s_setpayloadl_main.c`.
- Integration role: Public `setpayloadl` entry.
- Risks/study notes: Behavior fully defined by shared main template.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_setpayloadl_main.c`
- Purpose: Core payload-to-NaN constructor for quiet/signaling variants.
- Key symbols/config: `SET_HIGH_BIT` derived from signaling convention + `SIG`, payload integer validation, bit shifting into mantissa fields.
- Dependencies: `nan-high-order-bit.h`, ldbl bit macros.
- Integration role: Shared implementation for `setpayload` and `setpayloadsig`.
- Risks/study notes: Rejects invalid payloads by zeroing output and returning `1`; convention-sensitive handling of zero payload is subtle.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_setpayloadsigl.c`
- Purpose: Wrapper instantiating signaling-NaN payload setter.
- Key symbols/config: `SIG=1`, `FUNC=__setpayloadsigl`.
- Dependencies: shared `s_setpayloadl_main.c`.
- Integration role: Public `setpayloadsigl` entry.
- Risks/study notes: Same template risks; key difference is quiet/signaling bit policy.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_signbitl.c`
- Purpose: `signbitl` wrapper.
- Key symbols/config: returns `__builtin_signbitl(x)`.
- Dependencies: compiler builtin.
- Integration role: Standard signbit predicate.
- Risks/study notes: Minimal; relies on compiler correctness.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_sincosl.c`
- Purpose: Combined `sincosl` computation with shared argument reduction.
- Key symbols/config: small-angle kernel fast path, `rem_pio2` quadrant dispatch, NaN/Inf handling with EDOM on Inf.
- Dependencies: kernel sincos + `math_private.h`.
- Integration role: Efficient dual-result trig API.
- Risks/study notes: Quadrant switch writes outputs in swapped/negated forms; mistakes here break both outputs.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_sinl.c`
- Purpose: `sinl` with kernel reduction approach.
- Key symbols/config: threshold `|x|<=pi/4`, `rem_pio2` + quadrant map, Inf EDOM.
- Dependencies: kernel sin/cos routines.
- Integration role: Primary sine implementation.
- Risks/study notes: Similar correctness concerns as `cosl` around special values and quadrant logic.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_tanhl.c`
- Purpose: `tanhl` piecewise implementation using `expm1l`.
- Key symbols/config: tiny-input linearization with underflow check; three magnitude ranges and saturation to `±1`.
- Dependencies: `__expm1l`, underflow helper.
- Integration role: Hyperbolic tangent API.
- Risks/study notes: Uses `tiny` perturbation to raise inexact on saturated finite outputs.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_tanl.c`
- Purpose: `tanl` with argument reduction and kernel tan.
- Key symbols/config: `__kernel_tanl(y0,y1,1-((n&1)<<1))` to select tan vs -cot form.
- Dependencies: `__ieee754_rem_pio2l`, kernel tan.
- Integration role: Primary tangent implementation.
- Risks/study notes: Odd/even quadrant transform is compact but easy to misread; Inf handling sets EDOM.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_totalorderl.c`
- Purpose: Implements IEEE total ordering for all ldbl values (including NaNs).
- Key symbols/config: representation-based ordering with sign-magnitude transforms; optional sNaN/qNaN bit inversion when needed; compat symbol layer for old ABI.
- Dependencies: `nan-high-order-bit.h`, `shlib-compat.h`, `first-versions.h`.
- Integration role: Backend for `totalorder` API and compatibility symbols.
- Risks/study notes: NaN convention handling is architecture-sensitive; also includes special compat wrapper `_compatl` signature variant.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_totalordermagl.c`
- Purpose: Total order on absolute values (`totalordermag`).
- Key symbols/config: masks sign bit first, then similar NaN-bit convention handling and lexicographic compare.
- Dependencies: same as `s_totalorderl.c`.
- Integration role: Implements magnitude-order API + compat aliases.
- Risks/study notes: Same ABI/versioning and NaN convention sensitivity as totalorder.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_truncl.c`
- Purpose: `truncl` (round toward zero) via bit masking.
- Key symbols/config: sign extraction `sx`, exponent-region masking, inf/NaN pass-through via `x+x`.
- Dependencies: bit macros.
- Integration role: Core truncation primitive.
- Risks/study notes: Must preserve signed zero for magnitudes `<1`.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_ufromfpl.c`
- Purpose: C23 unsigned `ufromfp` wrapper.
- Key symbols/config: `UNSIGNED=1`, `INEXACT=0`.
- Dependencies: `s_fromfpl_main.c`.
- Integration role: Public unsigned conversion entry with GLIBC_2_43 versioning.
- Risks/study notes: Wrapper-level risk is symbol/version correctness.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/s_ufromfpxl.c`
- Purpose: C23 unsigned `ufromfpx` wrapper (inexact-aware flavor).
- Key symbols/config: `UNSIGNED=1`, `INEXACT=1`.
- Dependencies: shared fromfp template.
- Integration role: Completes unsigned conversion API matrix.
- Risks/study notes: Semantics inherited from common template.

### `sources/base-system/glibc/sysdeps/ieee754/ldbl-128/strtold_l.c`
- Purpose: Locale-aware `strtold_l` instantiation using generic `strtod_l.c` engine.
- Key symbols/config: macro specialization (`FLOAT`, `FLT`, `MPN2FLOAT=__mpn_construct_long_double`, aliases for `strtof128_l` / `strtof64x_l` when types overlap).
- Dependencies: `strtod_l.c` template, mpn constructor, feature macros (`__HAVE_FLOAT128`, `__HAVE_FLOAT64X_LONG_DOUBLE`).
- Integration role: Entry point for parsing textual numbers into ldbl-128.
- Risks/study notes: Macro-specialization file; ABI aliasing rules for overlapping float types are the most important maintenance area.

