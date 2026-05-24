# Research: sources/base-system/glibc/sysdeps/ieee754/flt-32/tst-scanf-format-float-ee.input

Source group: `group-002737-859be07f9757`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Work Item `group-002737-859be07f9757` Research Notes

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_erfcf.c`
- Purpose: Correctly-rounded `erfcf` (binary32), imported from CORE-MATH.
- Key symbols/config: `__erfcf`; large lookup table `E[128]`; coefficient tables `ch`, `ct`; range cutoffs via raw bit thresholds; explicit exceptional-case constants; `off[] = {0,2}` for sign reconstruction.
- Dependencies/integration: Uses `math_config.h` bit helpers (`asuint`, `asuint64`, `asdouble`), glibc branch hints, `__set_errno(ERANGE)`, and `libm_alias_float (__erfc, erfc)`.
- Risks/study notes: Highly threshold-sensitive CR implementation; many hardcoded “near rounding boundary” constants and one explicit exceptional input. Any refactor can silently break correct rounding or errno behavior.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_erff.c`
- Purpose: Correctly-rounded `erff` for binary32 from CORE-MATH.
- Key symbols/config: Main piecewise polynomial table `C[56][8]` for segmented approximation on `i/16+1/32` windows; small-`x` odd polynomial path; saturation path near `|x| > 3.91921...`.
- Dependencies/integration: Uses `fabsf`, `copysignf`, `floor`, `asuint` from `math_config.h`, and alias `__erf -> erf`.
- Risks/study notes: Dense segmented approximation with table-index dependence (`i-7`); correctness depends on exact segment mapping and cutoff constants.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_exp10m1f.c`
- Purpose: `exp10m1f(x) = 10^x - 1` (binary32), CORE-MATH-derived.
- Key symbols/config: Multiple nested small-`|x|` polynomial regimes with tuned coefficients and specific exceptional inputs; medium/large path uses decomposition via `iln10h/iln10l`, `tb[16]` table, and polynomial in reduced `h`.
- Dependencies/integration: `math_config.h` bit/likely helpers, `__math_oflowf`, alias `__exp10m1 -> exp10m1`.
- Risks/study notes: Very branchy boundary lattice; special exact-decimal cases for integer powers of 10 and exact-bit exceptions are easy to break.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_exp2m1f.c`
- Purpose: Correctly-rounded `exp2m1f(x) = 2^x - 1`.
- Key symbols/config: Similar two-path design as `exp10m1f`: deep small-`|x|` polynomial ladder + table-based reduction (`tb[16]`) for general range; overflow handling has rounding-mode-aware `FLT_MAX + 2^103` logic.
- Dependencies/integration: `<math-narrow-eval.h>`, `fix-fp-int-convert-overflow` style helpers, `__math_oflowf`, alias `__exp2m1 -> exp2m1`.
- Risks/study notes: Subtle overflow corner (`x == FLT_MAX_EXP`) and several exact exceptional inputs; sensitive to FE behavior and narrowing semantics.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_expm1f.c`
- Purpose: Correctly-rounded `expm1f(x) = e^x - 1`.
- Key symbols/config: Fast small-`|x|` polynomial; general path uses `roundeven_finite(iln2*x)` range reduction, table `td[32]`, two-pass “ub/lb” test and fallback high-precision recompute.
- Dependencies/integration: `math-underflow.h`, `math_config.h`, `__math_oflowf`, `fmaf`, alias `__expm1 -> expm1`.
- Risks/study notes: Double-pass rounding-check logic (`ub != lb`) is central; any constant drift breaks correctly-rounded guarantees around hard-to-round points.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_fabsf.c`
- Purpose: Float absolute value.
- Key symbols/config: `__fabsf` is a direct `__builtin_fabsf`.
- Dependencies/integration: Minimal; aliased as `fabs`.
- Risks/study notes: Low risk; behavior delegated to compiler builtin.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_finitef.c`
- Purpose: Branchless finite test for float.
- Key symbols/config: Bit extraction via `GET_FLOAT_WORD`; returns 1 iff exponent != all ones.
- Dependencies/integration: `math_private.h`; exports hidden `__finitef` and weak `finitef`.
- Risks/study notes: Legacy bit-hack style; correctness tied to IEEE-754 binary32 layout.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_floorf.c`
- Purpose: `floorf`.
- Key symbols/config: Builtin fast path via `USE_FLOORF_BUILTIN`; otherwise manual exponent/mantissa masking with special handling for subunit negatives.
- Dependencies/integration: `math_private.h`, `math_config`-style likely macros, alias `__floor -> floor`.
- Risks/study notes: Bit-twiddling path must preserve signed zero/NaN propagation semantics.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_fpclassifyf.c`
- Purpose: Return `FP_ZERO/SUBNORMAL/NORMAL/INFINITE/NAN`.
- Key symbols/config: Clears sign and checks magnitude ranges.
- Dependencies/integration: `math_private.h`, hidden def `__fpclassifyf`.
- Risks/study notes: Straightforward classifier; low algorithmic risk.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_frexpf.c`
- Purpose: Optimized `frexpf` split into normalized fraction and exponent.
- Key symbols/config: Fast path for normals; special path for zero/Inf/NaN; subnormal normalization via `stdc_leading_zeros`; uses `MANTISSA_WIDTH`, `EXPONENT_BIAS`, masks from `math_config.h`.
- Dependencies/integration: `<stdbit.h>`, `math_private.h`, alias `__frexp -> frexp`.
- Risks/study notes: Newer implementation (2025+); subnormal shifting math is compact but easy to misread.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_fromfpf.c`
- Purpose: C23 `fromfp` float wrapper (signed, no inexact signaling).
- Key symbols/config: Macro-instantiates `s_fromfpf_main.c` with `UNSIGNED=0`, `INEXACT=0`, `FUNC=__fromfpf`; shared-lib symbol versioning to `GLIBC_2_43`.
- Dependencies/integration: Depends entirely on shared template file and `libm_alias_float`.
- Risks/study notes: Behavior is template-driven; wrapper risk is mostly symbol/versioning correctness.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_fromfpf_main.c`
- Purpose: Common implementation template for `fromfp`/`ufromfp` (+ inexact variants) on float.
- Key symbols/config: Uses `fromfp_adjust_width`, `fromfp_round`, `fromfp_max_exponent`, `fromfp_domain_error`, `fromfp_return`; checks width, finiteness, sign, exponent bounds.
- Dependencies/integration: `fromfp.h` macro framework, `math_private.h`, `shlib-compat.h`.
- Risks/study notes: Core policy engine for several APIs; macro parameters (`UNSIGNED`, `INEXACT`, `FUNC`) alter semantics, so reading instantiations is required.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_fromfpxf.c`
- Purpose: C23 `fromfpx` float wrapper (signed, inexact-enabled variant).
- Key symbols/config: Instantiates same template with `UNSIGNED=0`, `INEXACT=1`, `FUNC=__fromfpxf`; versioned symbols for shared builds.
- Dependencies/integration: Same template/symbol machinery as `s_fromfpf.c`.
- Risks/study notes: Same as wrapper above; semantics depend on template + macro config.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_getpayloadf.c`
- Purpose: Extract NaN payload as float.
- Key symbols/config: Returns `-1` for non-NaN or Inf; payload from mantissa low 22 bits (`ix &= 0x3fffff`), optional zero-conversion guard via `FIX_INT_FP_CONVERT_ZERO`.
- Dependencies/integration: `math_private.h`, `fix-int-fp-convert-zero.h`, alias `__getpayload -> getpayload`.
- Risks/study notes: API semantics are intentionally nontrivial (`-1` sentinel); payload width and quiet/signaling conventions matter.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_isinff.c`
- Purpose: Branchless infinity sign classifier (`1`, `-1`, `0`).
- Key symbols/config: Bitwise transform against `0x7f800000`, returns sign-scaled result.
- Dependencies/integration: `math_private.h`, hidden/weak aliases.
- Risks/study notes: Compact legacy trick; correctness depends on two’s-complement shift behavior assumptions already used widely in glibc.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_isnanf.c`
- Purpose: Branchless `isnanf`.
- Key symbols/config: `ix = 0x7f800000 - |ix|`, then sign bit test.
- Dependencies/integration: `math_private.h`, hidden + weak alias.
- Risks/study notes: Classic bit idiom; low change tolerance but stable.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_issignalingf.c`
- Purpose: Detect signaling NaNs.
- Key symbols/config: Behavior conditional on `HIGH_ORDER_BIT_IS_SET_FOR_SNAN`; either direct mask compare or quiet/signaling-bit toggle then range compare.
- Dependencies/integration: `nan-high-order-bit.h`, hidden def.
- Risks/study notes: Platform-NaN-convention-sensitive; easy source of cross-arch inconsistencies if macros mismatch ABI.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_llrintf.c`
- Purpose: `llrintf` (round per current FP mode to `long long`).
- Key symbols/config: Builtin optional; generic path uses `two23` trick to force rounding, then conversion; overflow path raises `FE_INVALID` with compatibility guard.
- Dependencies/integration: `math-narrow-eval.h`, `fix-fp-int-convert-overflow.h`, alias to `llrint`.
- Risks/study notes: FE exception behavior and overflow return value are subtle; relies on current rounding mode and environment.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_llroundf.c`
- Purpose: `llroundf` (round-half-away-from-zero to `long long`).
- Key symbols/config: Bit decomposition and manual rounding increment (`0x400000 >> j0`); overflow compatibility path with `FE_INVALID`.
- Dependencies/integration: `fix-fp-int-convert-overflow.h`, alias to `llround`.
- Risks/study notes: Distinct semantics from `llrintf`; overflow contract handling is compatibility-sensitive.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_log10p1f.c`
- Purpose: Correctly-rounded `log10p1f(x) = log10(1+x)`.
- Key symbols/config: `as_special` handles domain/errors; table-driven reciprocal/log decomposition (`tr`, `tl`), fast path with bounded-error `ub/lb`, fallback high-precision polynomial; explicit exceptional table `tb[]`.
- Dependencies/integration: `__math_divzerof`, `__math_invalidf`, `__set_errno(ERANGE)`, `math_config.h`, alias `__log10p1 -> log10p1`.
- Risks/study notes: Hard-to-round handling includes explicit input patches and two-phase approximations; very sensitive to constants and offsets.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_log1pf.c`
- Purpose: Correctly-rounded `log1pf`.
- Key symbols/config: Special handler for `x<=-1`/NaN/Inf; tiny-`x` polynomial; general path via `x0[32]` reciprocal table + `lix[32]` offset logs; fallback compensated reconstruction with `ln2h/ln2l`.
- Dependencies/integration: `math_config.h`, `fmaf`, `copysignf`, aliases for `log1p` and legacy `logp1`.
- Risks/study notes: Uses error-bracketing (`ub/lb`) and final tie correction using float perturbation; correctness depends on careful cancellation management.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_log2p1f.c`
- Purpose: Correctly-rounded `log2(1+x)`.
- Key symbols/config: Special-case helper; tiny-`x` polynomial `g[]`; general table reduction (`ix[65]`, `lix[65]`) with quick bound check then fallback polynomial `c[]`; explicit exceptional `tb[]`.
- Dependencies/integration: `math-underflow.h`, `math_config.h`, alias `__log2p1 -> log2p1`.
- Risks/study notes: Bias-sign choice in `lix` is intentional (fast error has known sign). Refactoring that changes sign of approximation error can break quick-bound logic.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_logbf.c`
- Purpose: `logbf` exponent extraction.
- Key symbols/config: Builtin optional; manual exponent decode with subnormal normalization via `__builtin_clz`; handles zero as `-1/fabsf(x)` and Inf/NaN as `x*x`.
- Dependencies/integration: `fix-int-fp-convert-zero.h`, alias `__logb -> logb`.
- Risks/study notes: Includes POSIX denormal handling and conversion-zero guard macro.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_lrintf.c`
- Purpose: `lrintf` to `long int`.
- Key symbols/config: Same structure as `llrintf` but target type/range differs; `two23` rounding trick.
- Dependencies/integration: `math-narrow-eval.h`, overflow fix macro for long, alias `lrint`.
- Risks/study notes: Behavior differs across ILP32/LP64 due to `long` width.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_lroundf.c`
- Purpose: `lroundf` to `long int`.
- Key symbols/config: Bitwise rounding-away-from-zero; overflow/`FE_INVALID` compatibility path.
- Dependencies/integration: `fix-fp-int-convert-overflow.h`, alias `lround`.
- Risks/study notes: `long`-width dependence and overflow compatibility are main portability concerns.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_modff.c`
- Purpose: Split float into integer and fractional parts.
- Key symbols/config: Builtin-trunc path optionally used; manual path masks fractional bits by exponent; preserves signed zero; forces invalid for sNaN via `x * 1.0f`.
- Dependencies/integration: `math_config.h` helpers (`get_exponent`, masks), alias `__modf -> modf`.
- Risks/study notes: Signed-zero handling is intentional and easy to regress.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_nearbyintf.c`
- Purpose: `nearbyintf` (respect mode, no inexact exception visible to caller).
- Key symbols/config: Saves/restores env with `libc_feholdexceptf`/`libc_fesetenvf`; rounding via `TWO23` trick and barriers.
- Dependencies/integration: `fenv_private.h`, `math-barriers.h`, alias `nearbyint`.
- Risks/study notes: FE state management is the core; changes can leak exception flags.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_nextafterf.c`
- Purpose: Next representable float from `x` toward `y`.
- Key symbols/config: Classic integer-step ULP movement; handles zero bootstrap, NaN propagation, overflow/underflow with `ERANGE`, forced eval for flags.
- Dependencies/integration: `math_private.h`, `math-barriers.h`, alias `nextafter`.
- Risks/study notes: Exception/errno behavior and signed subnormal transitions are the tricky parts.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_nextupf.c`
- Purpose: Return least float greater than `x`.
- Key symbols/config: Zero -> `FLT_TRUE_MIN`; NaN -> `x+x`; positive increments bit pattern, negative decrements.
- Dependencies/integration: `math_private.h`, alias `nextup`.
- Risks/study notes: Simpler than `nextafterf`; relies on monotonic sign-magnitude stepping logic.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_remquof.c`
- Purpose: `remquof` remainder plus low quotient bits/sign.
- Key symbols/config: Uses `__ieee754_fmodf(x, 8*y)` pre-reduction, then subtractive quotient accumulation (`cquo`), sign composition `qs`.
- Dependencies/integration: `math_private.h`, `fabsf`, alias `remquo`.
- Risks/study notes: Branch structure tuned for precision and quotient parity; subtle tie handling for `y/2` case.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_rintf.c`
- Purpose: `rintf` (round by current mode, may raise inexact).
- Key symbols/config: `TWO23` add/subtract trick; NaN/Inf pass-through via `x+x`.
- Dependencies/integration: `math_private.h`, alias `rint`.
- Risks/study notes: Distinct from `nearbyintf` because exception flags are not suppressed.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_roundevenf.c`
- Purpose: Round to integral value with ties-to-even, independent of current mode.
- Key symbols/config: Bit-level implementation using exponent regions; explicit halfway-bit handling; NaN/sNaN quieting via `x+x`.
- Dependencies/integration: `math_private.h`, alias `roundeven`.
- Risks/study notes: Boundary between `(0.5,1)` and exact ties is manually encoded; easy to off-by-one on bit positions.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_roundf.c`
- Purpose: `roundf` (ties away from zero).
- Key symbols/config: Manual exponent/mantissa manipulation with add-half-ulp then mask; NaN/Inf via `x+x`.
- Dependencies/integration: `math_private.h`, alias `round`.
- Risks/study notes: Similar risks to `floorf`/`truncf` bit paths; signed-zero behavior matters.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_scalblnf.c`
- Purpose: Scale by power-of-two exponent (`scalblnf`, long exponent).
- Key symbols/config: Handles subnormal normalization via multiply by `two25`; clamps large `n` via heuristic bounds (`±50000`); overflow/underflow via `huge`/`tiny` and sign copy.
- Dependencies/integration: `math_private.h`.
- Risks/study notes: Legacy implementation; uses magnitude heuristics rather than FE-specific helpers.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_scalbnf.c`
- Purpose: `scalbnf` variant with `int n`.
- Key symbols/config: Same logic/constants as `s_scalblnf.c` with `int` exponent.
- Dependencies/integration: `math_private.h`.
- Risks/study notes: Near-duplicate; keep both in sync to avoid behavior drift.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_setpayloadf.c`
- Purpose: Wrapper for quiet-NaN payload setter.
- Key symbols/config: `SIG=0`, `FUNC=__setpayloadf`, includes shared main; alias `setpayload`.
- Dependencies/integration: Template instantiation file.
- Risks/study notes: Wrapper-only; semantics in shared main.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_setpayloadf_main.c`
- Purpose: Shared implementation for `setpayloadf`/`setpayloadsigf`.
- Key symbols/config: Validates payload range/integrality; constructs NaN bits using `SET_HIGH_BIT` and `SIG`; constants: `PAYLOAD_DIG=22`, `EXPLICIT_MANT_DIG=23`.
- Dependencies/integration: `nan-high-order-bit.h`, `math_private.h`.
- Risks/study notes: Payload validation expression is dense; behavior depends on NaN convention macro and whether signaling/quiet requested.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_setpayloadsigf.c`
- Purpose: Wrapper for signaling-NaN payload setter.
- Key symbols/config: `SIG=1`, `FUNC=__setpayloadsigf`; alias `setpayloadsig`.
- Dependencies/integration: Uses same shared main as quiet variant.
- Risks/study notes: Convention-dependent signaling bit behavior.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_signbitf.c`
- Purpose: `signbitf`.
- Key symbols/config: Direct `__builtin_signbitf`.
- Dependencies/integration: minimal.
- Risks/study notes: Low risk.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_sincosf.c`
- Purpose: Fast combined `sincosf` computation.
- Key symbols/config: Three range paths: tiny/small (`|y|<pi/4`), medium (`<120` using `reduce_fast`), large finite (`reduce_large`), plus Inf/NaN invalid path; shared polynomial evaluation via `sincosf_poly`.
- Dependencies/integration: `s_sincosf.h` tables/helpers, `math_config.h`, errno/`__math_invalidf` path, alias `sincos`.
- Risks/study notes: Accuracy/ULP budget depends on reduction path choice and table constants; shared with sinf/cosf family.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_sincosf.h`
- Purpose: Internal helpers/data declarations for `sinf/cosf/sincosf`.
- Key symbols/config: `sincos_t` table externs, `__inv_pio4` table, `abstop12`, `reduce_fast`, `reduce_large`, constants `pi63`, `pio4`.
- Dependencies/integration: Includes `sincosf_poly.h`, `math_config.h`.
- Risks/study notes: Range-reduction math is performance-critical and precision-sensitive; comments document exact bit-precision assumptions.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_sincosf_data.c`
- Purpose: Data definitions for `sincosf` kernels.
- Key symbols/config: `__sincosf_table[2]` polynomial/sign sets (2nd entry encodes `-cos` trick), `__inv_pio4[24]` 192-bit 4/pi table.
- Dependencies/integration: Consumed by `s_sincosf.h` reducers and polynomial kernels.
- Risks/study notes: Constant integrity is critical; small edits can break ULP guarantees globally.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_sincospif_data.c`
- Purpose: Shared constants for `sinpif/cospif`.
- Key symbols/config: Polynomial-tail arrays `__sincospi_sn`, `__sincospi_cn`, and large sine lookup table `__sincospi_S`.
- Dependencies/integration: Exported with hidden visibility and used by `sinpif`/`tanpif` style implementations.
- Risks/study notes: Table symmetry/periodicity encodes angle reduction behavior; must remain exact.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_sincospif_data.h`
- Purpose: Header exposing sinpi/cospi shared data.
- Key symbols/config: extern declarations + macros `SN`, `CN`, `S`.
- Dependencies/integration: Included by `s_sinpif.c` and related sources.
- Risks/study notes: Thin interface layer; low risk except naming/visibility mismatch.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_sinf.c`
- Purpose: Fast `sinf`.
- Key symbols/config: Mirrors `sincosf` range split and reductions; uses `sinf_poly`.
- Dependencies/integration: `s_sincosf.h`/data, `math_config.h`, invalid handling via `__math_invalidf`, alias `sin`.
- Risks/study notes: Accuracy depends on shared reduction tables; any drift from `sincosf` behavior can create inconsistency.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_sinpif.c`
- Purpose: Correctly-rounded `sinpi(x)` for float (`sin(pi*x)` domain).
- Key symbols/config: Integer/bit-based quadrant logic using exponent/mantissa; tiny-`x` polynomial; uses shared tables `SN/CN/S`; exact-zero handling for integer/half-integer classes.
- Dependencies/integration: `s_sincospif_data.h`, `math_config.h`, alias `sinpi`.
- Risks/study notes: Bit-level reduction for half-revolutions is compact but non-obvious; many boundary cases hinge on shift counts.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_tanf.c`
- Purpose: Correctly-rounded `tanf`.
- Key symbols/config: Two reducers: `rltl` for `|x|<2^28`, `rbig` for large finite using 128-bit arithmetic (`math_uint128.h` + 4/pi limbs); rational approximation; table of hard-to-round exceptional arguments.
- Dependencies/integration: `roundeven_finite`, `asuint`, alias `tan`.
- Risks/study notes: Most complex part is large-argument reduction with fixed-point multiplications; exceptional patch table indicates sensitivity near rounding boundaries.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_tanhf.c`
- Purpose: Correctly-rounded `tanhf`.
- Key symbols/config: Special NaN/Inf path; tiny-`x` linearized with FMA; saturation threshold (`|x|` cutoff around hex `0x41102cb3`) to `±1` minus tiny offset; rational polynomial for midrange.
- Dependencies/integration: `math_config.h`, alias `tanh`.
- Risks/study notes: Saturation and tiny-input paths are tuned for rounding-mode correctness, not just approximation error.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_tanpif.c`
- Purpose: Correctly-rounded `tanpi(x)` (`tan(pi*x)`).
- Key symbols/config: Handles huge `|x|` -> signed zero, Inf -> invalid, detects quarter/half/integer lattice via `x4=4*x` and `roundevenf_finite`; explicit exceptional values for rounding modes; rational approximation in reduced `zf`.
- Dependencies/integration: `math_config.h`, errno `ERANGE`, alias `tanpi`.
- Risks/study notes: Lattice-case logic is delicate (`dx4==0`) and coupled to errno/Inf returns.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_totalorderf.c`
- Purpose: IEEE total ordering comparator for float values.
- Key symbols/config: Representation-based compare with NaN quiet/signaling bit adjustment under `HIGH_ORDER_BIT_IS_SET_FOR_SNAN`; shared-lib versioning and compat shim.
- Dependencies/integration: `nan-high-order-bit.h`, `shlib-compat.h`, symbol version plumbing.
- Risks/study notes: ABI/versioning complexity is as important as numeric logic here.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_totalordermagf.c`
- Purpose: Total ordering on magnitudes (`|x|`, `|y|`).
- Key symbols/config: Similar to `totalorderf` but sign-stripped before comparison; same NaN convention handling and versioned symbols.
- Dependencies/integration: same compatibility/symbol machinery.
- Risks/study notes: Same ABI/versioning risk profile as `s_totalorderf.c`.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_truncf.c`
- Purpose: `truncf`.
- Key symbols/config: Builtin optional; generic path clears fractional bits by exponent; handles `|x|<1` to signed zero; NaN/Inf via `x+x`.
- Dependencies/integration: `math_private.h`, alias `trunc`.
- Risks/study notes: Signed-zero behavior and NaN quieting are key semantics.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_ufromfpf.c`
- Purpose: C23 `ufromfp` wrapper (unsigned, no inexact).
- Key symbols/config: Template instantiation with `UNSIGNED=1`, `INEXACT=0`, `FUNC=__ufromfpf`; symbol versioning for shared lib.
- Dependencies/integration: uses `s_fromfpf_main.c`.
- Risks/study notes: Wrapper behavior inherits all template semantics.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/s_ufromfpxf.c`
- Purpose: C23 `ufromfpx` wrapper (unsigned, inexact variant).
- Key symbols/config: `UNSIGNED=1`, `INEXACT=1`, `FUNC=__ufromfpxf`; same versioning pattern.
- Dependencies/integration: template-based.
- Risks/study notes: same as above.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/sincosf_poly.h`
- Purpose: Shared polynomial kernels/types for `sinf/cosf/sincosf`.
- Key symbols/config: `sincos_t` struct with signs/reduction constants and polynomial coefficients; inline evaluators `sincosf_poly` and `sinf_poly`.
- Dependencies/integration: Included by `s_sincosf.h` and used by all trig float frontends.
- Risks/study notes: Kernel inlines are central to performance and consistency; any coefficient field reordering is catastrophic.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/tst-scanf-format-float-a.input`
- Purpose: Test vectors for `%a` hex-float scanning into float.
- Key symbols/config: Colon-delimited cases encode format string (including width/suppression), input text, expected assignment count, consumed chars, and expected normalized output token.
- Dependencies/integration: Consumed by scanf-format test harness; covers NaN payloads, infinities, signed zero, underflow/overflow, width truncation, optional sign/whitespace.
- Risks/study notes: Large golden file; ordering and exact expected tokens are part of regression contract.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/tst-scanf-format-float-aa.input`
- Purpose: Same as above for uppercase `%A` forms and uppercase literals.
- Key symbols/config: Mirrors `%a` coverage with uppercase syntax (`0X`, `P`, `INFINITY`, `NAN`).
- Dependencies/integration: Validates case-insensitive parsing and output normalization consistency.
- Risks/study notes: Duplicative by design; useful for catching case-path parser regressions.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/tst-scanf-format-float-e.input`
- Purpose: Test vectors for `%e` decimal scientific notation scanning into float.
- Key symbols/config: Extensive width/whitespace/sign/NaN/Inf and boundary magnitude coverage (including exact float min/max style constants).
- Dependencies/integration: Parser conformance testing for lowercase exponential format.
- Risks/study notes: Many near-boundary decimal strings; subtle rounding and consumed-length expectations make this high-sensitivity regression data.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/tst-scanf-format-float-ee.input`
- Purpose: `%E` uppercase counterpart of `%e` scan tests.
- Key symbols/config: Same structure with uppercase exponent and special tokens.
- Dependencies/integration: Ensures `%E` path matches `%e` semantics.
- Risks/study notes: Case-path parity file; parser bugs often appear only in one tokenization path.

### FILE: `sources/base-system/glibc/sysdeps/ieee754/flt-32/tst-scanf-format-float-f.input`
- Purpose: `%f` fixed-point decimal scanning tests for float.
- Key symbols/config: Very long integer/fractional strings, field-width truncation behavior, whitespace/sign variants, special values, assignment suppression.
- Dependencies/integration: Exercises non-exponent decimal parser path and rounding on long mantissas.
- Risks/study notes: Especially useful for checking precision-loss and partial-token consumption rules under width limits.

