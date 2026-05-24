# Research: sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_nearbyint_template.c

Source group: `group-002779-68f5c80ff072`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/Versions`
- Purpose/integration: symbol-version map for m68k `libm`; exports `fmodf` and `fmod` under `GLIBC_2.43`, explicitly with no SVID-compatible error-handling path.
- Key risks/study: ABI contract file; any edit is compatibility-sensitive across dynamic linking.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/branred.c`
- Purpose/integration: empty override stub (`Not needed`) to prevent/use alternative implementation in this sysdeps path.
- Risks/study: build-system wiring only; functional behavior comes from other m68k sources (likely asm/FPU paths).

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/doasin.c`
- Purpose/integration: empty override stub.
- Risks/study: confirms generic range-reduction helper is intentionally not built for this target.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/dosincos.c`
- Purpose/integration: empty override stub.
- Risks/study: same pattern as above; this target relies on dedicated FPU ops/templates.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_acos.c`
- Purpose/integration: generic forwarding wrapper template for IEEE finite-entry functions; calls m68881 inline op via `__m81_u(FUNC)`.
- Key symbols/deps: `FUNC`, `FUNC_FINITE`, `float_type`, `libm_alias_finite`, `mathimpl.h`.
- Risks/study: correctness delegated to inline assembly definitions in `mathimpl.h`; aliasing controls exported symbol behavior.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_acosf.c`
- Purpose/integration: float instantiation of `e_acos.c`.
- Key symbols/deps: defines `FUNC=__ieee754_acosf`, `FUNC_FINITE=__acosf`, `float_type=float`.
- Risks/study: template-driven; no local math logic.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_acosl.c`
- Purpose/integration: long-double instantiation of `e_acos.c`.
- Key symbols/deps: `FUNC=__ieee754_acosl`, `FUNC_FINITE=__acosl`.
- Risks/study: behavior depends on long-double FPU ABI details in `mathimpl.h`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_asin.c`
- Purpose/integration: aliases `asin` IEEE wrapper through `e_acos.c` template mechanism.
- Key symbols/deps: `FUNC=__ieee754_asin`, `FUNC_FINITE=__asin`.
- Risks/study: function naming reuse means audit template macros first when debugging.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_asinf.c`
- Purpose/integration: float `asin` wrapper via `e_acosf.c`.
- Risks/study: thin instantiation only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_asinl.c`
- Purpose/integration: long-double `asin` wrapper via `e_acosl.c`.
- Risks/study: thin instantiation only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_atan2.c`
- Purpose/integration: full m68k-specific `atan2` core with explicit NaN/Inf/zero/quadrant handling and fallback to hardware `atan`.
- Key symbols/deps: `__m81_test` + `__M81_COND_*`, inline `fmovecr/fscale` constants, `m81(__atan)`, `libm_alias_finite`.
- Risks/study: branch-heavy edge-case logic; sign/quadrant behavior and exceptional inputs are primary regression surface.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_atan2f.c`
- Purpose/integration: float variant (`SUFF f`) of `e_atan2.c`.
- Risks/study: inherits all corner-case logic from template.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_atan2l.c`
- Purpose/integration: long-double variant (`SUFF l`) of `e_atan2.c`.
- Risks/study: long-double condition handling depends on FPU test flags.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_atanh.c`
- Purpose/integration: `atanh` wrapper via `e_acos.c` forwarding template.
- Risks/study: hardware op mapping lives in `mathimpl.h`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_atanhf.c`
- Purpose/integration: float `atanh` wrapper.
- Risks/study: no local computation logic.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_atanhl.c`
- Purpose/integration: long-double `atanh` wrapper.
- Risks/study: no local computation logic.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_cosh.c`
- Purpose/integration: `cosh` IEEE wrapper forwarding to m81 implementation.
- Risks/study: alias correctness influences ABI/export names.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_coshf.c`
- Purpose/integration: float `cosh` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_coshl.c`
- Purpose/integration: long-double `cosh` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_exp.c`
- Purpose/integration: `exp` IEEE wrapper.
- Risks/study: delegates to m81 `etox` op mapping.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_exp10.c`
- Purpose/integration: `exp10` IEEE wrapper.
- Risks/study: export/version rules for `exp10*` are sensitive (see float file).

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_exp10f.c`
- Purpose/integration: float `exp10` wrapper plus explicit alias/version plumbing.
- Key symbols/deps: `strong_alias`, `versioned_symbol(...GLIBC_2_32)`, `libm_alias_float_other`.
- Risks/study: ABI glue is nontrivial; verify symbol map consistency with `Versions`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_exp10l.c`
- Purpose/integration: long-double `exp10` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_exp2.c`
- Purpose/integration: `exp2` wrapper.
- Risks/study: hardware mapping in `mathimpl.h`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_exp2f.c`
- Purpose/integration: float `exp2` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_exp2f_data.c`
- Purpose/integration: placeholder; target does not need generic data table.
- Risks/study: indicates hardware op path replaces polynomial/table implementation.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_exp2l.c`
- Purpose/integration: long-double `exp2` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_exp_data.c`
- Purpose/integration: placeholder data file disabled for this target.
- Risks/study: no runtime logic.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_expf.c`
- Purpose/integration: float `exp` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_expl.c`
- Purpose/integration: long-double `exp` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_fmod.c`
- Purpose/integration: m68k `fmod` with explicit invalid-domain checks before hardware instruction.
- Key symbols/deps: `asuint64`, `is_inf/is_nan`, `__math_invalid`, `__m81_u(fmod)`, GLIBC_2_43 symboling.
- Risks/study: edge behavior for Inf/0 inputs and symbol-version transition are key.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_fmodf.c`
- Purpose/integration: float `fmodf` with same invalid checks and versioned export.
- Key symbols/deps: `asuint`, `__math_invalidf`, `versioned_symbol(...GLIBC_2_43)`.
- Risks/study: contains `libm_alias_float_other (__fmod, fmod)` (double symbol) pattern; worth verifying intentional.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_fmodl.c`
- Purpose/integration: long-double `fmodl` direct hardware forwarder.
- Risks/study: no explicit invalid precheck here; behavior relies on FPU operation semantics + finite alias wrapper.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_ilogb.c`
- Purpose/integration: `ilogb` core with explicit zero/NaN/Inf canonical returns and `fgetexp` for normal numbers.
- Key symbols/deps: `FP_ILOGB0`, `FP_ILOGBNAN`, `__m81_test`.
- Risks/study: consistency requirements for special returns are called out in comments.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_ilogbf.c`
- Purpose/integration: float instantiation.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_ilogbl.c`
- Purpose/integration: long-double instantiation.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_log.c`
- Purpose/integration: `log` wrapper.
- Risks/study: no local domain/error logic in this file.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_log10.c`
- Purpose/integration: `log10` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_log10f.c`
- Purpose/integration: float `log10` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_log10l.c`
- Purpose/integration: long-double `log10` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_log2.c`
- Purpose/integration: `log2` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_log2_data.c`
- Purpose/integration: placeholder for unused generic data table.
- Risks/study: build-selection marker only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_log2f.c`
- Purpose/integration: float `log2` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_log2f_data.c`
- Purpose/integration: placeholder data file.
- Risks/study: none beyond build masking.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_log2l.c`
- Purpose/integration: long-double `log2` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_log_data.c`
- Purpose/integration: placeholder data file.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_logf.c`
- Purpose/integration: float `log` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_logf_data.c`
- Purpose/integration: placeholder data file.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_logl.c`
- Purpose/integration: long-double `log` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_pow.c`
- Purpose/integration: custom m68k `pow` implementation with broad special-case handling and hardware-accelerated paths.
- Key symbols/deps: `__m81_test`, `m81(__rint/__ieee754_exp/__ieee754_log/sqrt)`, direct `ftentox/ftwotox`, `GET_LDOUBLE_WORDS` parity check for negative base integer exponent.
- Risks/study: highest complexity in group; sensitive NaN/Inf/sign/parity edge cases.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_pow_log_data.c`
- Purpose/integration: unused data-table placeholder.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_powf.c`
- Purpose/integration: float instantiation of `pow` logic.
- Risks/study: inherits all edge cases.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_powf_log2_data.c`
- Purpose/integration: unused data-table placeholder.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_powl.c`
- Purpose/integration: long-double instantiation of `pow` logic.
- Risks/study: parity/exponent extraction path already long-double-oriented.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_rem_pio2l.c`
- Purpose/integration: empty blocker file to suppress generic `e_rem_pio2l.c`; assembler implementation used instead.
- Risks/study: confirms arch-specific range reduction external dependency.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_remainder.c`
- Purpose/integration: `remainder` with invalid precheck then hardware `frem`.
- Key symbols/deps: `__math_invalid`, `__m81_u(__ieee754_remainder)`, GLIBC_2_43 symboling.
- Risks/study: comment says `fmod` but function is `remainder`; ensure semantic checks still match expected domain errors.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_remainderf.c`
- Purpose/integration: float `remainderf` equivalent precheck + hardware call.
- Risks/study: same alias pattern caveat as `e_fmodf` (`libm_alias_float_other (__remainder, remainder)`).

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_remainderl.c`
- Purpose/integration: long-double `remainderl` direct forwarder.
- Risks/study: no explicit invalid guard in wrapper.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_scalb.c`
- Purpose/integration: legacy `scalb` implementing NaN/Inf/integervalued-exponent rules, then `fscale`.
- Key symbols/deps: `__m81_test`, `m81(__rint)`.
- Risks/study: returns NaN via `(x-x)/(x-x)` for non-integer exponent; verify standards expectations.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_scalbf.c`
- Purpose/integration: float `scalb` variant include wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_scalbl.c`
- Purpose/integration: long-double `scalb` variant include wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_sinh.c`
- Purpose/integration: `sinh` IEEE wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_sinhf.c`
- Purpose/integration: float `sinh` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_sinhl.c`
- Purpose/integration: long-double `sinh` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_sqrt.c`
- Purpose/integration: `sqrt` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/e_sqrtl.c`
- Purpose/integration: long-double `sqrt` wrapper.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/fraiseexcpt.c`
- Purpose/integration: `__feraiseexcept` implementation that raises FP exceptions by executing crafted FPU ops in defined sequence.
- Key symbols/deps: FE_* constants, inline asm (`fmul`, `fdiv`, `fetox`), compat/version symbols.
- Risks/study: ordering is intentional (divide-by-zero before overflow/underflow); ABI compat for old `feraiseexcept` included.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/k_cosl.c`
- Purpose/integration: unused stub.
- Risks/study: suppresses generic kernel cos long-double file.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/k_rem_pio2.c`
- Purpose/integration: empty suppressor; assembler range-reduction is authoritative.
- Risks/study: build plumbing only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/k_sinl.c`
- Purpose/integration: unused stub.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/k_tanf.c`
- Purpose/integration: unused stub.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/k_tanl.c`
- Purpose/integration: unused stub.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/math-barriers.h`
- Purpose/integration: architecture-specific optimizer barriers for FP expression evaluation control.
- Key symbols/deps: `math_opt_barrier`, `math_force_eval`.
- Risks/study: critical for precise exception/rounding behavior in functions like `nextafterl`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/mathimpl.h`
- Purpose/integration: central m68881 inline math backend used throughout this directory; defines wrappers, condition testing, and many IEEE ops.
- Key symbols/deps: `__m81_u`, `__inline_mathop`, `__m81_test`, `__M81_COND_*`, inline asm ops (`fatan`, `fmod`, `frem`, `fscale`, etc.).
- Risks/study: single highest-impact header; any change affects many functions and all precisions.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_atan.c`
- Purpose/integration: double-type include shim for `atan` template.
- Risks/study: macro-driven generation.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_atan_template.c`
- Purpose/integration: exported `atan` wrapper calling `__m81_u(__atan*)`.
- Key symbols/deps: `M_DECL_FUNC`, `M_SUF`, `declare_mgen_alias`.
- Risks/study: thin wrapper; behavior from `mathimpl.h`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_atanf.c`
- Purpose/integration: float shim for atan template.
- Risks/study: none beyond template integration.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_atanl.c`
- Purpose/integration: long-double shim for atan template.
- Risks/study: none beyond template integration.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_ccosh_template.c`
- Purpose/integration: complex hyperbolic cosine with explicit finite/Inf/NaN branch handling and sign-preserving zeros.
- Key symbols/deps: `__m81_test`, `fsincos`, `__ieee754_cosh/sinh`.
- Risks/study: complex special-value behavior is subtle; good candidate for edge-case tests.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_ceil.c`
- Purpose/integration: double shim for ceil template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_ceil_template.c`
- Purpose/integration: ceil wrapper to m81 inline `__ceil*`.
- Key symbols/deps: `NO_MATH_REDIRECT`, `declare_mgen_alias`.
- Risks/study: relies on control-register rounding manipulation in `mathimpl.h`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_ceilf.c`
- Purpose/integration: float shim for ceil template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_ceill.c`
- Purpose/integration: long-double shim for ceil template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_cexp_template.c`
- Purpose/integration: complex exponential with overflow scaling strategy, quadrant logic for infinite real parts, and NaN/Inf handling.
- Key symbols/deps: `LDBL_MAX_EXP`, `M_LN2l`, `__sincosl`, `__ieee754_expl`, direct FPSR quadrant extraction.
- Risks/study: very branch-heavy; numerically delicate around huge real inputs and infinite components.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_cos.c`
- Purpose/integration: double shim for sin/cos style template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_cos_template.c`
- Purpose/integration: `cos` wrapper that sets `errno=EDOM` when input is Inf, then executes hardware `cos`.
- Key symbols/deps: `__m81_test`, `__set_errno`.
- Risks/study: errno policy differs from pure IEEE; wrapper semantics matter for libm compatibility modes.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_cosf.c`
- Purpose/integration: float shim for cos template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_cosl.c`
- Purpose/integration: long-double shim for cos template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_csin_template.c`
- Purpose/integration: complex sine with finite-real fast path and explicit exceptional component rules.
- Key symbols/deps: `fsincos`, `__ieee754_cosh/sinh`, `__m81_test`.
- Risks/study: NaN propagation/sign of zeros for complex outputs should be validated.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_csinh_template.c`
- Purpose/integration: complex hyperbolic sine analog with finite-imaginary fast path.
- Key symbols/deps: `fsincos`, `__ieee754_sinh/cosh`, `__m81_test`.
- Risks/study: exceptional path symmetry with `csin`/`ccosh` is important.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_expm1.c`
- Purpose/integration: double shim for `expm1` template with overflow threshold constant.
- Risks/study: threshold tuning is precision-specific.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_expm1_template.c`
- Purpose/integration: `expm1` wrapper that sets `ERANGE` on large finite positive input before hardware op.
- Key symbols/deps: `o_threshold`, `isgreater`, `__m81_test`, `__set_errno`.
- Risks/study: errno-only overflow signaling relies on threshold accuracy.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_expm1f.c`
- Purpose/integration: float `expm1` threshold specialization.
- Risks/study: float threshold is much smaller; test around boundary.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_expm1l.c`
- Purpose/integration: long-double `expm1` threshold specialization and hidden def.
- Risks/study: very large threshold constant; overflow boundary correctness matters.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_fabs.c`
- Purpose/integration: double shim for fabs template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_fabs_template.c`
- Purpose/integration: direct `fabs` forwarder to m81 inline op.
- Key symbols/deps: `declare_mgen_alias`.
- Risks/study: minimal wrapper.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_fabsf.c`
- Purpose/integration: float fabs shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_fabsl.c`
- Purpose/integration: long-double fabs shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_finite.c`
- Purpose/integration: `finite` symbol generated by reusing `s_isinf.c` pattern.
- Risks/study: function name macro controls which low-level predicate is called.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_finitef.c`
- Purpose/integration: float `finitef` via `s_isinff.c`.
- Risks/study: template aliasing only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_finitel.c`
- Purpose/integration: long-double `finitel` via `s_isinfl.c`.
- Risks/study: template aliasing only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_floor.c`
- Purpose/integration: double shim for floor template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_floor_template.c`
- Purpose/integration: `floor` wrapper to m81 inline floor op.
- Key symbols/deps: `NO_MATH_REDIRECT`, alias macros.
- Risks/study: depends on control-word round-mode manipulation in backend.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_floorf.c`
- Purpose/integration: float floor shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_floorl.c`
- Purpose/integration: long-double floor shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_fpclassifyl.c`
- Purpose/integration: manual long-double classification by bitfields (zero/subnormal/normal/inf/nan).
- Key symbols/deps: `GET_LDOUBLE_WORDS`, `FP_*` macros.
- Risks/study: tightly coupled to m68k long-double layout assumptions.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_frexp.c`
- Purpose/integration: double shim for frexp template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_frexp_template.c`
- Purpose/integration: generic frexp using `fgetexp`/`fscale`; returns value unchanged for non-finite/zero.
- Key symbols/deps: FPSR read via asm; `declare_mgen_alias`.
- Risks/study: exponent extraction and scaling rely on FPU semantics.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_frexpf.c`
- Purpose/integration: float frexp shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_frexpl.c`
- Purpose/integration: dedicated long-double frexp with extra renormalization to avoid `fscale` overflow on unnormalized values.
- Key symbols/deps: hardcoded `0x1p±16383L` adjustments.
- Risks/study: edge handling around extreme exponents is critical.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_isinf.c`
- Purpose/integration: macro-template wrapper for `isinf`/`finite`/`isnan` family function names.
- Key symbols/deps: `FUNC`, `float_type`, `__m81_u(__FUNC)`, hidden/weak aliases.
- Risks/study: name-macro indirection can obscure which backend function is actually called.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_isinff.c`
- Purpose/integration: float instantiation of `s_isinf.c`.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_isinfl.c`
- Purpose/integration: long-double instantiation.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_isnan.c`
- Purpose/integration: `isnan` entry via `s_isinf.c` macro reuse.
- Risks/study: depends on `mathimpl.h` definition of `__isnan*`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_isnanf.c`
- Purpose/integration: float `isnanf` entry via template reuse.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_isnanl.c`
- Purpose/integration: long-double `isnanl` entry via template reuse.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_llrint.c`
- Purpose/integration: double `llrint` using hardware rounding then manual IEEE-bit conversion to `long long`.
- Key symbols/deps: `EXTRACT_WORDS`, exponent/sign manipulation, `__m81_u(__rint)`.
- Risks/study: overflow/NaN/Inf returns `-1LL` (undefined by standard but deliberate policy).

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_llrintf.c`
- Purpose/integration: float `llrintf` with similar manual bit conversion.
- Risks/study: alias macro appears as `libm_alias_float (__llrint, llrint)` (not `__llrintf`); worth verifying intentional.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_llrintl.c`
- Purpose/integration: long-double `llrintl` conversion path.
- Key symbols/deps: `GET_LDOUBLE_WORDS` and exponent bounds for 64-bit integer range.
- Risks/study: same overflow policy (`-1LL`).

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_log1p.c`
- Purpose/integration: macro-template wrapper that forwards `log1p`-style names to m81 inline backend.
- Key symbols/deps: `FUNC`, `float_type`, `__m81_u(__FUNC)`.
- Risks/study: reused by `significand*`; function naming is context-sensitive.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_log1pf.c`
- Purpose/integration: float `log1pf` instantiation.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_log1pl.c`
- Purpose/integration: long-double `log1pl` instantiation.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_logbl.c`
- Purpose/integration: Sun-derived long-double `logbl` implementation for IEEE conformance tests.
- Key symbols/deps: direct long-double word extraction; special handling for zero/inf/nan/subnormal.
- Risks/study: legacy code path; note comment discouraging use vs `ilogb`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_lrint.c`
- Purpose/integration: double shim for lrint template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_lrint_template.c`
- Purpose/integration: `lrint` wrapper calling m81 inline `__lrint*`.
- Key symbols/deps: `M_DECL_FUNC`, `declare_mgen_alias`.
- Risks/study: conversion semantics implemented in backend inline asm.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_lrintf.c`
- Purpose/integration: float shim for lrint template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_lrintl.c`
- Purpose/integration: long-double shim for lrint template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_modf.c`
- Purpose/integration: double shim for modf template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_modf_template.c`
- Purpose/integration: `modf` via truncation (`fintrz`), then special handling for Inf/zero.
- Key symbols/deps: `__m81_test`, sign-preserved zero behavior for infinite input fractional part.
- Risks/study: exceptional-result sign handling is subtle.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_modff.c`
- Purpose/integration: float modf shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_modfl.c`
- Purpose/integration: long-double modf shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_nearbyint.c`
- Purpose/integration: double shim for nearbyint template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_nearbyint_template.c`
- Purpose/integration: `nearbyint` wrapper to m81 backend.
- Key symbols/deps: backend disables inexact flag for operation.
- Risks/study: exception behavior entirely in `mathimpl.h`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_nearbyintf.c`
- Purpose/integration: float nearbyint shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_nearbyintl.c`
- Purpose/integration: long-double nearbyint shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_nextafterl.c`
- Purpose/integration: bit-level long-double nextafter/nexttoward implementation with errno and forced under/overflow evaluation.
- Key symbols/deps: `GET/SET_LDOUBLE_WORDS`, `math_force_eval`, aliasing to `nexttowardl`.
- Risks/study: very layout-dependent and edge-case dense; high-value for regression tests.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_remquo.c`
- Purpose/integration: double shim for remquo template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_remquo_template.c`
- Purpose/integration: computes remainder via `frem` and extracts quotient bits/sign from FPSR.
- Key symbols/deps: FPSR decode (`(fpsr>>16)&0x7f`, sign bit 23).
- Risks/study: FPSR bit interpretation is architecture-specific and brittle if ISA docs misunderstood.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_remquof.c`
- Purpose/integration: float remquo shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_remquol.c`
- Purpose/integration: long-double remquo shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_rint.c`
- Purpose/integration: double shim for rint template with `NO_MATH_REDIRECT`.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_rint_template.c`
- Purpose/integration: `rint` wrapper to m81 backend.
- Key symbols/deps: `declare_mgen_alias`.
- Risks/study: rounding mode behavior inherited from FPU control settings.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_rintf.c`
- Purpose/integration: float rint shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_rintl.c`
- Purpose/integration: long-double rint shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_scalbln.c`
- Purpose/integration: comment-only marker; `scalbln` is aliased to `scalbn`.
- Risks/study: no code here; real aliasing done in `s_scalbn.c`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_scalblnf.c`
- Purpose/integration: float marker file for same alias relationship.
- Risks/study: no runtime logic.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_scalblnl.c`
- Purpose/integration: long-double marker file for alias relationship.
- Risks/study: no runtime logic.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_scalbn.c`
- Purpose/integration: `scalbn*` wrappers forwarding to m81 backend and defining strong alias to `scalbln*`; includes GLIBC compat symbol for older `scalbln`.
- Key symbols/deps: macro undef dance around declarations, `strong_alias`, `compat_symbol`.
- Risks/study: ABI/versioning-sensitive; macro hygiene critical.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_scalbnf.c`
- Purpose/integration: float instantiation of `s_scalbn.c`.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_scalbnl.c`
- Purpose/integration: long-double instantiation of `s_scalbn.c`.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_significand.c`
- Purpose/integration: `significand` entry built through `s_log1p.c` macro wrapper (`FUNC significand`) then weak alias.
- Risks/study: unusual reuse can confuse navigation; backend op is `getman` in `mathimpl.h`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_significandf.c`
- Purpose/integration: float `significandf` via same wrapper pattern.
- Risks/study: template indirection only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_significandl.c`
- Purpose/integration: long-double `significandl` via same wrapper pattern.
- Risks/study: template indirection only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_sin.c`
- Purpose/integration: double shim for sin template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_sin_template.c`
- Purpose/integration: `sin` wrapper with `EDOM` on infinite input, then hardware `sin`.
- Key symbols/deps: `__m81_test`, `__set_errno`.
- Risks/study: wrapper-level errno policy is key behavioral difference.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_sincos.c`
- Purpose/integration: double shim for sincos template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_sincos_template.c`
- Purpose/integration: `sincos` wrapper calling backend combined op.
- Key symbols/deps: `__m81_u(__sincos*)`.
- Risks/study: no local error handling.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_sincosf.c`
- Purpose/integration: float sincos shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_sincosl.c`
- Purpose/integration: long-double sincos shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_sinf.c`
- Purpose/integration: float sin shim.
- Risks/study: inherits template `EDOM` behavior for Inf.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_sinl.c`
- Purpose/integration: long-double sin shim.
- Risks/study: inherits template behavior.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_tan.c`
- Purpose/integration: double shim for tan template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_tan_template.c`
- Purpose/integration: `tan` wrapper with `EDOM` on Inf, then hardware tan.
- Key symbols/deps: `__m81_test`, `__set_errno`.
- Risks/study: same errno semantics concern as sin/cos wrappers.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_tanf.c`
- Purpose/integration: float tan shim.
- Risks/study: template-only.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_tanh.c`
- Purpose/integration: double shim for tanh template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_tanh_template.c`
- Purpose/integration: direct `tanh` wrapper to backend op.
- Key symbols/deps: alias template macros.
- Risks/study: no explicit special-case logic here.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_tanhf.c`
- Purpose/integration: float tanh shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_tanhl.c`
- Purpose/integration: long-double tanh shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_tanl.c`
- Purpose/integration: long-double tan shim.
- Risks/study: inherits template Inf/EDOM behavior.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_trunc.c`
- Purpose/integration: double shim for trunc template.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_trunc_template.c`
- Purpose/integration: `trunc` wrapper to backend op.
- Key symbols/deps: `NO_MATH_REDIRECT`.
- Risks/study: no local edge-case branching.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_truncf.c`
- Purpose/integration: float trunc shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/s_truncl.c`
- Purpose/integration: long-double trunc shim.
- Risks/study: none.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/sincos32.c`
- Purpose/integration: unused stub.
- Risks/study: generic table/algorithm excluded for this target.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/sincostab.c`
- Purpose/integration: unused stub.
- Risks/study: no runtime role.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_acosf_compat.c`
- Purpose/integration: compatibility wrapper selection; shared builds include generic compat with `NO_COMPAT_NEEDED`, static builds use `w_acos_template`.
- Risks/study: build-mode-dependent symbol compatibility behavior.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_asinf_compat.c`
- Purpose/integration: same compat pattern for `asinf`.
- Risks/study: shared/static divergence.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_atan2f_compat.c`
- Purpose/integration: compat wrapper selector for `atan2f`.
- Risks/study: wrapper behavior depends on `SHARED`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_atanhf_compat.c`
- Purpose/integration: compat wrapper selector for `atanhf`.
- Risks/study: same.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_cosh_compat.c`
- Purpose/integration: compat wrapper selector for `cosh` (comment typo mentions `atan2f`).
- Risks/study: comment inconsistency suggests minor maintenance drift.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_coshf_compat.c`
- Purpose/integration: compat wrapper selector for `coshf` (comment has typo `coshhf`).
- Risks/study: comment typos only; logic straightforward.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_exp.c`
- Purpose/integration: defers to shared generic wrapper `math/w_exp.c`.
- Risks/study: behavior controlled outside this directory.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_exp10_compat.c`
- Purpose/integration: compat wrapper selector for `exp10`.
- Risks/study: shared/static split applies.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_exp2.c`
- Purpose/integration: includes generic `w_exp2.c`.
- Risks/study: no m68k-local behavior here.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_exp2f.c`
- Purpose/integration: includes generic `w_exp2f.c`.
- Risks/study: no local logic.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_expf.c`
- Purpose/integration: includes generic `w_expf.c`.
- Risks/study: no local logic.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_fmod_compat.c`
- Purpose/integration: special SVID-compat wrapper handling for `fmod`; in shared mode forcibly enables compat macros and aliases `__fmod_compat` to `fmod`.
- Key symbols/deps: `math-svid-compat.h`, macro redefinitions of `SHLIB_COMPAT`, `LIBM_SVID_COMPAT`, `compat_symbol`.
- Risks/study: high ABI/compat complexity; comment typo `__ieee752_fmod`.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_log.c`
- Purpose/integration: includes generic `w_log.c`.
- Risks/study: no local logic.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_log10f_compat.c`
- Purpose/integration: compat wrapper selector for `log10f`.
- Risks/study: shared/static behavior split.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_log1pf.c`
- Purpose/integration: m68k wrapper instantiation for `log1pf` errno handling via common template.
- Key symbols/deps: `w_log1p_template.c` with float macros.
- Risks/study: depends on template for domain/range errno policy.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_log2.c`
- Purpose/integration: includes generic `w_log2.c`.
- Risks/study: no local logic.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_log2f.c`
- Purpose/integration: includes generic `w_log2f.c`.
- Risks/study: no local logic.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_logf.c`
- Purpose/integration: includes generic `w_logf.c`.
- Risks/study: no local logic.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_pow.c`
- Purpose/integration: includes generic `w_pow.c`.
- Risks/study: wrapper-level policy external.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_powf.c`
- Purpose/integration: includes generic `w_powf.c`.
- Risks/study: wrapper-level policy external.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_sinh_compat.c`
- Purpose/integration: compat wrapper selector for `sinh`.
- Risks/study: shared/static divergence; comment says optimized IEEE path exists.

### `sources/base-system/glibc/sysdeps/m68k/m680x0/fpu/w_sinhf_compat.c`
- Purpose/integration: compat wrapper selector for `sinhf` (comment typo `sinhhf`).
- Risks/study: comment typo only; behavior matches other compat selectors.

