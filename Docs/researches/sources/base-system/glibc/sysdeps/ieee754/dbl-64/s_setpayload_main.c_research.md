# Research: sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_setpayload_main.c

Source group: `group-002730-b0652f7261ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erf.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erf.c)
- **Purpose:** Public `__erf` binary64 entrypoint with fast-path + accurate fallback for correct rounding.
- **Key symbols/config:** `CH/CL` (`2/sqrt(pi)` double-double), hard thresholds (`0x1p-61`, `0x4017afb48dc96626`), `cr_erf_accurate`.
- **Dependencies/integration:** Uses `s_erf_common.h` arithmetic helpers and `s_erf_data` tables; exported via `libm_alias_double`.
- **Risks/study notes:** Correctness relies on tight error interval check (`left==right`) and exception tables; sign-preservation around `-0` and tiny/subnormal handling is critical.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erf_common.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erf_common.c)
- **Purpose:** Shared evaluators for erf fast approximation and tiny accurate polynomial path.
- **Key symbols/config:** `__cr_erf_fast`, `__cr_erf_accurate_tiny`, interval partitioning (`1/16`, `1/32`), per-path error constants.
- **Dependencies/integration:** Consumes `C0/C/P/EXCEPTIONS_TINY` from data tables and helper ops (`a_mul`, `fast_two_sum`, `two_sum`).
- **Risks/study notes:** Piecewise polynomial indexing (`i-1`) and exact-subtraction assumptions are fragile if coefficients/interval endpoints change.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erf_common.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erf_common.h)
- **Purpose:** Inline double-double primitives + shared erf function declarations.
- **Key symbols/config:** `fast_two_sum`, `two_sum`, `a_mul`, declarations for `__cr_erf_fast` and `__cr_erf_accurate_tiny`.
- **Dependencies/integration:** Includes `s_erf_data.h`; used by both `s_erf.c` and `s_erfc.c`.
- **Risks/study notes:** Rounding-mode commentary matters; replacing helpers with “equivalent” ops can break proven error bounds.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erf_data.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erf_data.c)
- **Purpose:** Coefficient and exception database for erf/erfc evaluation paths.
- **Key symbols/config:** Large tables `C`, `C2`, `T1`, `T2`, `Q_1`, `P`, exception arrays and lengths.
- **Dependencies/integration:** Referenced by erf fast/accurate code and erfc exp approximation helpers.
- **Risks/study notes:** Data ordering and exact hexadecimal literals are part of correctness proof; any regeneration requires full re-verification.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erf_data.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erf_data.h)
- **Purpose:** Extern declarations + short macro aliases for erf data arrays.
- **Key symbols/config:** `C0`, `C`, `C2`, `T1`, `T2`, `Q_1`, `EXCEPTIONS*`, `P`.
- **Dependencies/integration:** Central include for erf/erfc implementation files.
- **Risks/study notes:** Macro indirection makes symbol tracing harder; table dimension mismatches would be compile-time sensitive.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erfc.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erfc.c)
- **Purpose:** Correctly-rounded binary64 `erfc`, combining erf-reuse, asymptotic forms, and accurate fallback.
- **Key symbols/config:** `cr_erfc_fast`, `erfc_asympt_fast/accurate`, custom `exp_1/exp_accurate`, threshold constants and exception tables.
- **Dependencies/integration:** Uses `s_erf_common.h`, `s_erfc_data.h`, and shared erf accurate core.
- **Risks/study notes:** Most complex control-flow in this group; underflow/subnormal rounding and exception-list hits are high-risk maintenance zones.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erfc_data.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erfc_data.c)
- **Purpose:** Polynomial tables and exception sets specific to erfc asymptotic and accurate paths.
- **Key symbols/config:** `T`, `E2`, `Tacc`, `EXCEPTIONS_ERFC`, `EXCEPTIONS_ACCURATE_ERFC*`.
- **Dependencies/integration:** Consumed directly by `s_erfc.c` evaluators.
- **Risks/study notes:** Per-interval polynomial degree/shape is encoded structurally; changing interval boundaries requires synchronized code/table updates.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erfc_data.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_erfc_data.h)
- **Purpose:** Declarations/macros for erfc data objects.
- **Key symbols/config:** `T`, `E2`, `Tacc`, exception arrays.
- **Dependencies/integration:** Include boundary between erfc algorithm and generated constants.
- **Risks/study notes:** Straightforward header; major risk is stale declarations if table shapes change.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_expm1.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_expm1.c)
- **Purpose:** Classic SunPro `expm1` implementation with careful argument reduction and polynomial correction.
- **Key symbols/config:** `ln2_hi/lo`, `invln2`, `Q[]` scaled coefficients, overflow threshold, many `k`-dependent reconstruction cases.
- **Dependencies/integration:** Uses `math_private.h` bit macros; aliased as `expm1`.
- **Risks/study notes:** Old but battle-tested; logic is branch-heavy and easy to regress around edge-case scaling paths.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_f32xaddf64.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_f32xaddf64.c)
- **Purpose:** Implement `_Float32x add(_Float64,_Float64)` via narrowing helper macro.
- **Key symbols/config:** `NARROW_ADD_TRIVIAL`.
- **Dependencies/integration:** `math-narrow.h` framework; exports alias family via `libm_alias_float32x_float64`.
- **Risks/study notes:** Behavior centralized in macro/template, not local code.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_f32xdivf64.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_f32xdivf64.c)
- **Purpose:** `_Float32x` division wrapper for double inputs.
- **Key symbols/config:** `NARROW_DIV_TRIVIAL`.
- **Dependencies/integration:** `math-narrow.h`, alias generator.
- **Risks/study notes:** Same macro-driven behavior caveat as other f32x narrow wrappers.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_f32xfmaf64.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_f32xfmaf64.c)
- **Purpose:** Placeholder noting symbol is aliased to `fma`.
- **Key symbols/config:** No local implementation.
- **Dependencies/integration:** Resolved by build-system/alias wiring elsewhere.
- **Risks/study notes:** Easy to overlook when grepping for implementation logic.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_f32xmulf64.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_f32xmulf64.c)
- **Purpose:** `_Float32x` multiply wrapper for double inputs.
- **Key symbols/config:** `NARROW_MUL_TRIVIAL`.
- **Dependencies/integration:** `math-narrow.h`.
- **Risks/study notes:** Rounding/exception behavior defined by shared narrow macros.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_f32xsqrtf64.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_f32xsqrtf64.c)
- **Purpose:** Placeholder alias-to-`sqrt` file.
- **Key symbols/config:** No code.
- **Dependencies/integration:** Alias mapping elsewhere.
- **Risks/study notes:** None locally.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_f32xsubf64.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_f32xsubf64.c)
- **Purpose:** `_Float32x` subtraction wrapper for double inputs.
- **Key symbols/config:** `NARROW_SUB_TRIVIAL`.
- **Dependencies/integration:** `math-narrow.h`.
- **Risks/study notes:** Same template-coupling as sibling files.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fabs.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fabs.c)
- **Purpose:** `__fabs` implemented via compiler builtin.
- **Key symbols/config:** `__builtin_fabs`.
- **Dependencies/integration:** Minimal; exported as `fabs`.
- **Risks/study notes:** Very low risk.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fadd.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fadd.c)
- **Purpose:** Double add narrowed to `float`.
- **Key symbols/config:** `NARROW_ADD_ROUND_TO_ODD`.
- **Dependencies/integration:** `math-narrow.h`; alias family `*_float_double`.
- **Risks/study notes:** Round-to-odd narrowing strategy is intentional for correct final rounding behavior.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fdiv.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fdiv.c)
- **Purpose:** Double division narrowed to `float`.
- **Key symbols/config:** `NARROW_DIV_ROUND_TO_ODD(..., false)`.
- **Dependencies/integration:** `math-narrow.h`.
- **Risks/study notes:** Final boolean macro arg controls special-case handling; worth checking when porting.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_ffma.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_ffma.c)
- **Purpose:** Double FMA narrowed to `float`.
- **Key symbols/config:** `NARROW_FMA_ROUND_TO_ODD`.
- **Dependencies/integration:** `math-narrow.h`.
- **Risks/study notes:** Relies on macro framework for correct one-rounding semantics.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_finite.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_finite.c)
- **Purpose:** Bitwise finite classifier (`1` finite, `0` non-finite).
- **Key symbols/config:** Exponent-mask subtraction/shift trick, compat aliases (`finitel`).
- **Dependencies/integration:** `math_private.h`, shlib compatibility layers.
- **Risks/study notes:** Legacy symbol compatibility is as important as logic.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_floor.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_floor.c)
- **Purpose:** `floor` via builtin or generic bit-twiddling fallback.
- **Key symbols/config:** `USE_FLOOR_BUILTIN`, exponent `j0`, mantissa masks.
- **Dependencies/integration:** `math_private.h`, `libm_alias_double`.
- **Risks/study notes:** Fallback must preserve exact integral inputs and NaN/Inf behavior.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fma.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fma.c)
- **Purpose:** Binary64 `fma`, builtin path or software exact-ish fallback.
- **Key symbols/config:** `normalize`, 128-bit multiply (`math_uint128`), sticky-bit alignment/rounding logic.
- **Dependencies/integration:** `math_config.h`, builtins gate, narrow alias support.
- **Risks/study notes:** High-complexity fallback; subnormal and overflow corner cases are delicate.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fmaf.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fmaf.c)
- **Purpose:** Float `fmaf` with double-intermediate fallback and double-rounding fixup.
- **Key symbols/config:** Low-bit tests on double result to detect tie/inexact risk; manual ULP adjust.
- **Dependencies/integration:** `math_config.h` bit helpers, builtin gate.
- **Risks/study notes:** The adjustment path is subtle but key to correct rounding + exception behavior.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fmul.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fmul.c)
- **Purpose:** Double multiply narrowed to float.
- **Key symbols/config:** `NARROW_MUL_ROUND_TO_ODD`.
- **Dependencies/integration:** `math-narrow.h`.
- **Risks/study notes:** Macro-driven, same caveats as other narrow wrappers.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fpclassify.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fpclassify.c)
- **Purpose:** Implement `__fpclassify` for double.
- **Key symbols/config:** Extract high/low words; classify zero/subnormal/normal/inf/nan.
- **Dependencies/integration:** `math_private.h`; hidden-def used by headers/macros.
- **Risks/study notes:** Straightforward; endian-sensitive macros do heavy lifting.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_frexp.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_frexp.c)
- **Purpose:** Split x into normalized fraction + exponent.
- **Key symbols/config:** Fast normal path; explicit subnormal normalization via leading-zero count.
- **Dependencies/integration:** `math_config.h` bit constants, `libm_alias_double`.
- **Risks/study notes:** Subnormal branch correctness depends on exact shift math.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fromfp.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fromfp.c)
- **Purpose:** C23 `fromfp` wrapper instantiating shared template with `UNSIGNED=0`, `INEXACT=0`.
- **Key symbols/config:** Includes `s_fromfp_main.c`; shared-library versioned-symbol macro override.
- **Dependencies/integration:** Template-based codegen, ABI symbol versioning.
- **Risks/study notes:** Symbol/version macro machinery is easy to break during refactors.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fromfp_main.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fromfp_main.c)
- **Purpose:** Core dbl-64 implementation for `fromfp`/`fromfpx` family.
- **Key symbols/config:** `fromfp_adjust_width`, `fromfp_round`, exponent-window checks, domain-error routing.
- **Dependencies/integration:** `fromfp.h` helper API and compile-time macros (`UNSIGNED`, `INEXACT`, `FUNC`).
- **Risks/study notes:** Template file reused by multiple entrypoints; macro context must remain consistent.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fromfpx.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fromfpx.c)
- **Purpose:** Instantiate `fromfpx` (`INEXACT=1`) from shared template.
- **Key symbols/config:** Same symbol-version override pattern as `s_fromfp.c`.
- **Dependencies/integration:** `s_fromfp_main.c`.
- **Risks/study notes:** Same ABI/versioning caution.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fsqrt.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fsqrt.c)
- **Purpose:** Double `sqrt` narrowed to float.
- **Key symbols/config:** `NARROW_SQRT_ROUND_TO_ODD`.
- **Dependencies/integration:** `math-narrow.h`.
- **Risks/study notes:** Template behavior dominates.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fsub.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_fsub.c)
- **Purpose:** Double subtraction narrowed to float.
- **Key symbols/config:** `NARROW_SUB_ROUND_TO_ODD`.
- **Dependencies/integration:** `math-narrow.h`.
- **Risks/study notes:** Same as other narrow wrappers.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_getpayload.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_getpayload.c)
- **Purpose:** Return NaN payload as double, else `-1`.
- **Key symbols/config:** NaN test on exponent/mantissa; `FIX_INT_FP_CONVERT_ZERO` quirk handling.
- **Dependencies/integration:** `math_private.h` extraction macros, alias as `getpayload`.
- **Risks/study notes:** Semantics for signaling/quiet distinction are intentionally not separated here.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_isinf.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_isinf.c)
- **Purpose:** Branchless `isinf` returning `1/-1/0`.
- **Key symbols/config:** Bit-manipulation with sign-preserving return encoding.
- **Dependencies/integration:** Compat aliases for long double APIs.
- **Risks/study notes:** Tiny function but ABI aliases matter.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_isnan.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_isnan.c)
- **Purpose:** Branchless `isnan`.
- **Key symbols/config:** Compare transformed magnitude against all-ones exponent.
- **Dependencies/integration:** Compat alias infrastructure.
- **Risks/study notes:** Very low algorithmic risk.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_issignaling.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_issignaling.c)
- **Purpose:** Detect signaling NaNs with platform convention switch.
- **Key symbols/config:** `HIGH_ORDER_BIT_IS_SET_FOR_SNAN` conditional logic.
- **Dependencies/integration:** `nan-high-order-bit.h`.
- **Risks/study notes:** Portability-critical; behavior differs by NaN encoding convention.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_llrint.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_llrint.c)
- **Purpose:** `llrint` (current rounding mode), builtin or generic.
- **Key symbols/config:** `two52` trick, exponent-based extraction, overflow fix hooks.
- **Dependencies/integration:** fenv + `fix-fp-int-convert-overflow.h`.
- **Risks/study notes:** Correct exception signaling (`FE_INVALID`) around boundary values is key.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_llround.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_llround.c)
- **Purpose:** `llround` (half-away-from-zero), builtin/fallback.
- **Key symbols/config:** Mantissa rounding bump (`0x800... >> j0`), overflow handling.
- **Dependencies/integration:** FE exception handling and LP64 aliasing to `lround`.
- **Risks/study notes:** Range checks must match C semantics and FE behavior.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_log1p.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_log1p.c)
- **Purpose:** SunPro `log1p` with correction-term argument reduction and high-degree polynomial.
- **Key symbols/config:** `ln2_hi/lo`, `two54`, `Lp[]`, multibranch reduction by magnitude.
- **Dependencies/integration:** `math_private`, barrier/underflow helpers.
- **Risks/study notes:** Historical high-accuracy path; cancellation-sensitive branches (`x` near `-1`, tiny `x`) are essential.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_logb.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_logb.c)
- **Purpose:** Return unbiased exponent (`logb`) with zero/NaN/Inf special handling.
- **Key symbols/config:** builtin gate, explicit subnormal normalization, `FIX_INT_FP_CONVERT_ZERO`.
- **Dependencies/integration:** `math_private.h`, alias as `logb`.
- **Risks/study notes:** Zero handling intentionally raises divide-by-zero via `-1.0/fabs(x)` pattern.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_lrint.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_lrint.c)
- **Purpose:** `lrint` to `long` with current rounding mode.
- **Key symbols/config:** `two52` technique, 32-bit `long` special checks.
- **Dependencies/integration:** fenv, `fix-fp-int-convert-overflow.h`.
- **Risks/study notes:** Distinguishes invalid vs inexact for boundary overflows; architecture-width dependent paths.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_lround.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_lround.c)
- **Purpose:** `lround` fallback for non-LP64.
- **Key symbols/config:** Similar to `llround`, with `long` width dependent checks.
- **Dependencies/integration:** excluded on LP64 (`llround` alias used there).
- **Risks/study notes:** Maintenance must keep non-LP64 semantics aligned with LP64 alias behavior.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_modf.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_modf.c)
- **Purpose:** Split into integral/fractional parts with sign-preserving zero.
- **Key symbols/config:** builtin trunc path or bit-mask fallback by exponent.
- **Dependencies/integration:** `math_config.h` bit helpers.
- **Risks/study notes:** sNaN quieting and signed-zero behavior are explicit requirements.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_nearbyint.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_nearbyint.c)
- **Purpose:** `nearbyint` (no inexact flag) with fenv save/restore around rounding trick.
- **Key symbols/config:** `TWO52[]`, `libc_feholdexcept`/`libc_fesetenv`.
- **Dependencies/integration:** fenv private helpers + barrier macros.
- **Risks/study notes:** Exception masking/restoration is the core behavior difference from `rint`.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_nexttoward.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_nexttoward.c)
- **Purpose:** Marker: implemented as alias to `nextafter`.
- **Key symbols/config:** No code here.
- **Dependencies/integration:** Alias wiring external.
- **Risks/study notes:** Minimal local maintenance surface.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_nextup.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_nextup.c)
- **Purpose:** Return next representable double greater than `x`.
- **Key symbols/config:** Word-level increment/decrement, NaN/zero/Inf handling.
- **Dependencies/integration:** `math_private` macros, alias as `nextup`.
- **Risks/study notes:** Correct signed-zero and negative-number stepping are key edge behaviors.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_remquo.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_remquo.c)
- **Purpose:** Compute IEEE remainder plus low quotient bits.
- **Key symbols/config:** Uses `fmod(x,8y)` reduction, staged subtraction for quotient bits.
- **Dependencies/integration:** `__ieee754_fmod`, sign reconstruction and aliasing.
- **Risks/study notes:** Tie behavior and sign of zero remainder are subtle compliance points.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_rint.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_rint.c)
- **Purpose:** `rint` (may raise inexact), builtin or TWO52 fallback.
- **Key symbols/config:** `TWO52[]` add/sub rounding trick with sign restoration.
- **Dependencies/integration:** `math_private` and aliasing.
- **Risks/study notes:** Different from `nearbyint` in exception behavior; easy confusion point.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_round.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_round.c)
- **Purpose:** `round` (half away from zero).
- **Key symbols/config:** Exponent-based mask, midpoint bump using `0x0008...>>j0`.
- **Dependencies/integration:** builtin gate + manual fallback.
- **Risks/study notes:** Correct handling of `|x|<1` and NaN/Inf is explicit in branches.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_roundeven.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_roundeven.c)
- **Purpose:** C23 `roundeven`.
- **Key symbols/config:** Explicit half-bit/int-bit masking by exponent; quiets sNaN via `x+x`.
- **Dependencies/integration:** builtin gate and alias.
- **Risks/study notes:** Bit-position math around implicit leading bit is easy to misread; tests should include half cases.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_scalbln.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_scalbln.c)
- **Purpose:** Scale by `2^n` (`long n`) via exponent manipulation.
- **Key symbols/config:** `two54/twom54`, hard `±50000` guards, subnormal normalization.
- **Dependencies/integration:** `math_private`.
- **Risks/study notes:** Overflow/underflow guards are heuristic bounds but intentional for portability.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_scalbn.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_scalbn.c)
- **Purpose:** `scalbn` int-`n` variant, same core as `scalbln`.
- **Key symbols/config:** Identical constants/logic with int parameter.
- **Dependencies/integration:** strong alias to long-double variant when configured.
- **Risks/study notes:** Duplicate code suggests synchronization risk between scalbn/scalbln maintenance.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_setpayload.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_setpayload.c)
- **Purpose:** Instantiate quiet-NaN payload setter (`SIG=0`).
- **Key symbols/config:** Includes shared `s_setpayload_main.c`.
- **Dependencies/integration:** Alias as `setpayload`.
- **Risks/study notes:** Behavior mostly in template file.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_setpayload_main.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_setpayload_main.c)
- **Purpose:** Shared payload-setting core for quiet/signaling variants.
- **Key symbols/config:** `SET_HIGH_BIT`, payload range/integer checks, exponent/mantissa packing.
- **Dependencies/integration:** Controlled by compile-time `SIG` and `FUNC`.
- **Risks/study notes:** Validation logic is strict; payload bounds differ with NaN convention macro.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_setpayloadsig.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_setpayloadsig.c)
- **Purpose:** Instantiate signaling-NaN payload setter (`SIG=1`).
- **Key symbols/config:** Includes same template as `setpayload`.
- **Dependencies/integration:** Alias as `setpayloadsig`.
- **Risks/study notes:** Correctness tied to platform NaN signaling convention.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_signbit.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_signbit.c)
- **Purpose:** `__signbit` via compiler builtin.
- **Key symbols/config:** `__builtin_signbit`.
- **Dependencies/integration:** Minimal.
- **Risks/study notes:** Very low risk.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_sin.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_sin.c)
- **Purpose:** IBM “ultimate” sin/cos implementation (`__sin` and `__cos`) with staged argument reduction and table-driven reconstruction.
- **Key symbols/config:** `reduce_sincos`, `do_sin`, `do_cos`, `__branred`, `__sincostab`, FE round-mode guard.
- **Dependencies/integration:** Includes `usncs.h`, external table symbol, shared by `s_sincos.c` via `IN_SINCOS`.
- **Risks/study notes:** Accuracy depends on coordinated reduction+table+polynomial pieces; changing one without others is unsafe.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_sincos.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_sincos.c)
- **Purpose:** Joint `sincos` API using shared kernels from `s_sin.c`.
- **Key symbols/config:** Includes `s_sin.c` with `IN_SINCOS`; quadrant logic chooses sin/cos composition.
- **Dependencies/integration:** Reuses same argument-reduction machinery and FE setup.
- **Risks/study notes:** Inclusion-based reuse can hide coupling; edits in `s_sin.c` affect `sincos` behavior directly.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_tan.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_tan.c)
- **Purpose:** IBM accurate `tan` with multiple range regimes and table-assisted approximations.
- **Key symbols/config:** Regime thresholds (`g1..g5`), three reduction algorithms, `__branred`, included `utan.h/utan.tbl`.
- **Dependencies/integration:** Depends on shared macros (`EADD`, `DIV2`) and table constants.
- **Risks/study notes:** Many regime transitions and cot/tan flips; boundary testing is essential.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_tanh.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_tanh.c)
- **Purpose:** CORE-MATH based correctly-rounded `tanh`.
- **Key symbols/config:** Fast/accurate hybrids (`as_tanh_zero`, `as_exp_accurate`, DB exception lookup), threshold-based asymptotic saturation.
- **Dependencies/integration:** Uses `ddcoremath.h`, `e_tanh_data.h`, `e_coshsinh_data.h`.
- **Risks/study notes:** Double-double arithmetic and exception database are central; tiny errors near hard-to-round cases route to DB fallback.

### [sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_totalorder.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/ieee754/dbl-64/s_totalorder.c)
- **Purpose:** Implement IEEE total ordering for doubles.
- **Key symbols/config:** Representation-order comparison with NaN quiet/signaling bit adjustment under convention macro.
- **Dependencies/integration:** `nan-high-order-bit.h`, symbol version/compat machinery for old ABI.
- **Risks/study notes:** Semantics are representation-sensitive; compatibility symbols and NaN convention handling are the primary maintenance concerns.

