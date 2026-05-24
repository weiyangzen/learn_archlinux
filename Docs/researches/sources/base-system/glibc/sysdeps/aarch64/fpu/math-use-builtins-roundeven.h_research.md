# Research: sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-roundeven.h

Source group: `group-002626-f0d90fc18cba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log1p_sve.c`
- Purpose: SVE `log1p` for `double`, using range reduction to `f in [sqrt(2)/2-1, sqrt(2)-1]` plus an order-18 Estrin polynomial.
- Key symbols/config: `data` coeff table (`c0..c18`), `ln2_hi/ln2_lo`, bit-top constants `hfrt2_top`, `onemhfrt2_top`; `special_case()` maps NaN/±Inf/domain edge `x=-1`.
- Dependencies: `sv_math.h`, `poly_sve_f64.h`, SVE intrinsics/macros, alias macros (`SV_NAME_D1`, `strong_alias`).
- Integration role: Vector libmvec backend for `_ZGVsMxv_log1p` and alias `_ZGVsMxv_logp1`.
- Risks/study notes: Accuracy target is ~2.46 ULP worst-case; correctness is sensitive to exponent-bit reconstruction and correction term `c/m` near zero.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log1pf_advsimd.c`
- Purpose: AdvSIMD `float` `log1pf` wrapper around shared inline core.
- Key symbols/config: `struct v_log1pf_data d` (`V_LOG1PF_CONSTANTS_TABLE`), `special_case()` lane fixups for NaN/+Inf/-1.
- Dependencies: `v_math.h`, `v_log1pf_inline.h`.
- Integration role: Exposes `_ZGVnN4v_log1pf`, plus aliases/hidden defs for `logp1f`.
- Risks/study notes: Fast-path predicate logic uses signed compare plus OR-NOT to catch `-NaN`; easy area for subtle mask regressions.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log1pf_sve.c`
- Purpose: SVE `float` `log1pf`, mostly delegating math to `sv_log1pf_inline`.
- Key symbols/config: `special_case()` with `d->nan/d->inf`; special mask built from `x<-1` or Inf/NaN.
- Dependencies: `math_config.h`, `sv_math.h`, `sv_log1pf_inline.h`.
- Integration role: SVE entrypoint `_ZGVsMxv_log1pf` (+ `logp1f` alias).
- Risks/study notes: Special-mask construction is compact (`svorn_z`) and worth careful review for inactive-lane behavior.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log2_advsimd.c`
- Purpose: AdvSIMD `double` `log2` via table-driven reduction + polynomial.
- Key symbols/config: `lookup()` into `__v_log2_data.table`, `inline_log2()`, `special_case()` uses sqrt trick for subnormals.
- Dependencies: `v_math.h`, global `__v_log2_data`.
- Integration role: Core `_ZGVnN2v_log2` vector routine.
- Risks/study notes: Comment header says “exp2 function” but file is `log2`; special handling combines NaN/neg/zero/inf logic and is high-risk for corner-case semantics.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log2_sve.c`
- Purpose: SVE `double` `log2` implementation parallel to AdvSIMD design.
- Key symbols/config: `v_log2_inline()`, `special_case()` with subnormal renormalization by `2^52` and `-52` correction.
- Dependencies: `sv_math.h`, `__v_log2_data` table.
- Integration role: `_ZGVsMxv_log2`.
- Risks/study notes: Predicate usage (`svptest_any(special,special)`) and special-lane add-back are correctness-critical.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log2f_advsimd.c`
- Purpose: AdvSIMD `float` `log2f` using `x=2^n*(1+r)` reduction and polynomial for `log2(1+r)/r`.
- Key symbols/config: `off=0x3f2aaaab` (2/3), `mantissa_mask`, coefficients `c0..c8`, `special_case()` with sqrt trick.
- Dependencies: `v_math.h`.
- Integration role: `_ZGVnN4v_log2f`.
- Risks/study notes: Packed fast special detection via `u16` halves is performance-oriented; easy to break if constants change.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log2f_sve.c`
- Purpose: SVE `float` `log2f`, same algorithm as AdvSIMD with SVE intrinsics.
- Key symbols/config: `v_log2f_inline()`, `special_case()` using `2^23` scaling and `-23` correction.
- Dependencies: `sv_math.h`.
- Integration role: `_ZGVsMxv_log2f`.
- Risks/study notes: Coeff layout optimized for lane loads; maintain coeff order carefully during edits.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log2p1_advsimd.c`
- Purpose: AdvSIMD `double` `log2(1+x)` with high-order FPMinmax polynomial on reduced interval.
- Key symbols/config: coeffs `c1..c20`, reduction via top-bit manipulation around `sqrt(2)/2`, correction `cm*inv_ln2`.
- Dependencies: `v_math.h`.
- Integration role: `_ZGVnN2v_log2p1`.
- Risks/study notes: Domain mask `x<=-1 || x>=Inf`; polynomial depth and many FMAs make maintenance error-prone.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log2p1_sve.c`
- Purpose: SVE `double` `log2p1` counterpart of AdvSIMD routine.
- Key symbols/config: same coeff family, `special_case()` for NaN/+Inf/-Inf at `x=-1`.
- Dependencies: `sv_math.h`.
- Integration role: `_ZGVsMxv_log2p1`.
- Risks/study notes: Compact special mask (`svorn_z` with `x<Inf`) is subtle; correctness hinges on precise predicate logic.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log2p1f_advsimd.c`
- Purpose: AdvSIMD `float` `log2p1f`, reduction into `m in [-0.25,0.5]`, order-12 pairwise Horner.
- Key symbols/config: scale trick `s=4*k` for representable exponent adjustment; coeffs `c1..c12`; `small=2^-23`.
- Dependencies: `v_math.h`.
- Integration role: `_ZGVnN4v_log2p1f`.
- Risks/study notes: Bit-level exponent manipulation on `x`/`k` is delicate and tightly coupled to IEEE layout.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log2p1f_sve.c`
- Purpose: SVE `float` `log2p1f` with same reduction/poly strategy as AdvSIMD.
- Key symbols/config: `three_quarters`, `four`, `scaled_c1` assembly, explicit special-case handler.
- Dependencies: `sv_math.h`.
- Integration role: `_ZGVsMxv_log2p1f`.
- Risks/study notes: Uses immediate constants (`0.25f`, `0x1.0p-23f`) in-line; keep consistency with AdvSIMD version during updates.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log_advsimd.c`
- Purpose: AdvSIMD `double` natural log via table-driven reduction and polynomial in `r=z/c-1`.
- Key symbols/config: `__v_log_data.table` (`invc`, `logc`), `inline_log()`, sqrt-based `special_case()` for subnormals.
- Dependencies: `v_math.h`, `__v_log_data`.
- Integration role: `_ZGVnN2v_log`.
- Risks/study notes: Special-case path handles negative/zero/inf/nan by masked post-processing; high semantic sensitivity.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log_sve.c`
- Purpose: SVE `double` natural log matching AdvSIMD algorithm.
- Key symbols/config: `v_log_inline()`, subnormal correction term `ln2_52`, `special_case()` with `x*2^52`.
- Dependencies: `sv_math.h`, `__v_log_data`.
- Integration role: `_ZGVsMxv_log`.
- Risks/study notes: Predicate-selected correction for subnormals is compact but easy to misread.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/logf_advsimd.c`
- Purpose: AdvSIMD `float` `logf` with `x=2^n*(1+r)` and degree-7 style nested polynomial.
- Key symbols/config: coeffs `c0..c6`, `ln2`, `off=2/3`, special-case via sqrt and post-fixup.
- Dependencies: `v_math.h`.
- Integration role: `_ZGVnN4v_logf`.
- Risks/study notes: Dual special masks (`u32` and faster `u16`) can diverge if constants changed incorrectly.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/logf_sve.c`
- Purpose: SVE `float` `logf`, coefficient-reordered copy of AdvSIMD polynomial.
- Key symbols/config: `v_logf_inline()`, special-case scaling by `2^23` and `ln2_23` correction.
- Dependencies: `sv_math.h`.
- Integration role: `_ZGVsMxv_logf`.
- Risks/study notes: Comment in code references `ln2(52)` once; verify wording vs actual `23` behavior when maintaining docs/comments.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-barriers.h`
- Purpose: AArch64 asm barriers controlling FP evaluation/reordering.
- Key symbols/config: `math_opt_barrier(x)` (`"+w"`), `math_force_eval(x)` volatile asm side effect.
- Dependencies: GCC/Clang inline asm constraints for AArch64 SIMD/FP regs.
- Integration role: Used by libm code to prevent undesired optimizations around exceptions/rounding.
- Risks/study notes: Compiler/ABI constraint correctness is essential; subtle portability breakage risk.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-tests-arch.h`
- Purpose: Runtime architecture gate for math tests requiring SVE.
- Key symbols/config: `CHECK_ARCH_EXT` checks `getauxval(AT_HWCAP) & HWCAP_SVE`.
- Dependencies: `<sys/auxv.h>`, hwcap macros.
- Integration role: Prevents executing SVE-only tests on non-SVE hosts.
- Risks/study notes: If hwcap probing changes, tests may silently skip/run incorrectly.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-ceil.h`
- Purpose: Per-type builtin policy for ceil.
- Key symbols/config: enable `double/float`, disable `long double` and `f128`.
- Dependencies: build-time macro consumers in generic math framework.
- Integration role: Chooses instruction/builtin lowering on AArch64.
- Risks/study notes: ABI differences for long double/f128 intentionally excluded.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-floor.h`
- Purpose: Builtin policy for floor.
- Key symbols/config: same pattern as ceil.
- Dependencies: generic math config includes.
- Integration role: AArch64 tuning switch.
- Risks/study notes: Keep consistent with compiler support matrix.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-fma.h`
- Purpose: Builtin policy for FMA family.
- Key symbols/config: enable `fma/fmaf`, disable `fmal/fmaf128`.
- Dependencies: compiler builtins and libm selection logic.
- Integration role: Forces intrinsic-based FMA where desirable.
- Risks/study notes: long-double exclusion may affect precision-path expectations in mixed code.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-fmax.h`
- Purpose: Builtin policy for fmax.
- Key symbols/config: enable scalar `double/float`; disable LD/f128.
- Dependencies: math framework macros.
- Integration role: Optimization/config surface.
- Risks/study notes: NaN-handling semantics rely on compiler builtin correctness.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-fmin.h`
- Purpose: Builtin policy for fmin.
- Key symbols/config: enable `fmin/fminf`; disable LD/f128.
- Dependencies: same macro framework.
- Integration role: AArch64 behavior/perf tuning.
- Risks/study notes: As with fmax, NaN rules must remain IEEE-conformant.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-llrint.h`
- Purpose: Builtin policy for `llrint`.
- Key symbols/config: enable `double/float`; disable LD/f128.
- Dependencies: compiler rounding builtins.
- Integration role: drives conversion path selection.
- Risks/study notes: Rounding mode/exception behavior needs test coverage.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-llround.h`
- Purpose: Builtin policy for `llround`.
- Key symbols/config: enable `double/float`; disable LD/f128.
- Dependencies: math macro infra.
- Integration role: compile-time implementation selection.
- Risks/study notes: conversion overflow semantics still rely on surrounding wrappers.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-lrint.h`
- Purpose: Builtin policy for `lrint`.
- Key symbols/config: enable `double/float`; disable LD/f128.
- Dependencies: same.
- Integration role: architecture-specific toggle.
- Risks/study notes: same rounding-mode sensitivity as llrint.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-lround.h`
- Purpose: Builtin policy for `lround`.
- Key symbols/config: enable `double/float`; disable LD/f128.
- Dependencies: macro consumers.
- Integration role: config header.
- Risks/study notes: keep aligned with toolchain behavior.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-nearbyint.h`
- Purpose: Builtin policy for `nearbyint`.
- Key symbols/config: enable `double/float`; disable LD/f128.
- Dependencies: macro framework.
- Integration role: architecture tuning.
- Risks/study notes: nearbyint exception behavior differs from rint; tests should confirm.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-rint.h`
- Purpose: Builtin policy for `rint`.
- Key symbols/config: enable `double/float`; disable LD/f128.
- Dependencies: math framework.
- Integration role: compile-time dispatch.
- Risks/study notes: relies on strict FP env semantics from compiler.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-round.h`
- Purpose: Builtin policy for `round`.
- Key symbols/config: enable `double/float`; disable LD/f128.
- Dependencies: config consumers.
- Integration role: target optimization switches.
- Risks/study notes: behavior should match C rounding rules exactly.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-roundeven.h`
- Purpose: Builtin policy for `roundeven`.
- Key symbols/config: enable `double/float`; disable LD/f128.
- Dependencies: toolchain builtin availability.
- Integration role: tuning for banker's rounding ops.
- Risks/study notes: nonstandard builtin coverage may vary by compiler version.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-sqrt.h`
- Purpose: Builtin policy for sqrt functions.
- Key symbols/config: enable `sqrt/sqrtf`; disable LD/f128.
- Dependencies: macro framework.
- Integration role: selects hardware builtin path.
- Risks/study notes: special-value semantics must still be IEEE-consistent.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math-use-builtins-trunc.h`
- Purpose: Builtin policy for trunc.
- Key symbols/config: enable `trunc/truncf`; disable LD/f128.
- Dependencies: macro config system.
- Integration role: per-arch compile-time switch.
- Risks/study notes: conversion edge cases remain outside this header.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/math_private.h`
- Purpose: AArch64 private math config extensions.
- Key symbols/config: `TOINT_INTRINSICS=1`, inline `roundtoint` and `converttoint` via `round/lround`.
- Dependencies: `<math.h>`, `<stdint.h>`, `#include_next <math_private.h>`.
- Integration role: architecture override layer for generic internals.
- Risks/study notes: assumes round/lround lower to efficient instructions.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/poly_advsimd_f32.h`
- Purpose: Type-specialized wrapper exposing generic polynomial helpers for NEON `float32x4_t`.
- Key symbols/config: defines `VTYPE`, `FMA`, `VWRAP` then includes `poly_generic.h`.
- Dependencies: `<arm_neon.h>`, `poly_generic.h`.
- Integration role: shared utility for many AdvSIMD transcendental kernels.
- Risks/study notes: macro contract with `poly_generic.h` is strict; naming mismatch breaks all generated helpers.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/poly_advsimd_f64.h`
- Purpose: Same as above for NEON `float64x2_t`.
- Key symbols/config: `FMA -> vfmaq_f64`.
- Dependencies: `<arm_neon.h>`, `poly_generic.h`.
- Integration role: shared polynomial evaluation infra for `double` AdvSIMD kernels.
- Risks/study notes: same macro hygiene sensitivity.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/poly_generic.h`
- Purpose: Generic polynomial evaluators (Horner/Estrin/pairwise Horner) parametrized by macros.
- Key symbols/config: helpers `estrin_4..19`, `horner_3..12`, `pw_horner_4..18`.
- Dependencies: external macro definitions `VTYPE`, `VWRAP`, `FMA`.
- Integration role: central reuse point for vector kernels across precisions/ISAs.
- Risks/study notes: heavy template-like macro indirection; debugging wrong helper expansion can be difficult.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/poly_sve_f32.h`
- Purpose: SVE `float` wrapper around SVE-generic polynomial helpers.
- Key symbols/config: sets `VTYPE=svfloat32_t`, `STYPE=float`, `DUP=svdup_n_f32`.
- Dependencies: `<arm_sve.h>`, `poly_sve_generic.h`.
- Integration role: utility include for SVE `float` kernels.
- Risks/study notes: relies on consistent `_x` predicate semantics in generated helpers.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/poly_sve_f64.h`
- Purpose: SVE `double` wrapper for `poly_sve_generic.h`.
- Key symbols/config: `VTYPE=svfloat64_t`, `STYPE=double`.
- Dependencies: `<arm_sve.h>`, `poly_sve_generic.h`.
- Integration role: shared polynomial utility for SVE `double` functions.
- Risks/study notes: same macro-contract fragility as other wrappers.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/poly_sve_generic.h`
- Purpose: Predicate-aware SVE polynomial evaluation library (precision-agnostic).
- Key symbols/config: many `estrin_*`, `horner_*`, `pw_horner_*` helpers using `svmla_x/svmad_x`.
- Dependencies: macros `VTYPE/STYPE/VWRAP/DUP`.
- Integration role: core reusable math building block for SVE libmvec.
- Risks/study notes: function naming partly hardcoded for f32 horner 10-12; consistency with macro wrappers should be monitored.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/pow_advsimd.c`
- Purpose: AdvSIMD `double` `pow`, vector fast path + scalar fallback for complex specials.
- Key symbols/config: `pow_scalar_special_case()`, `v_pow_inline()`, sign-bias handling, finite/subnormal normalization.
- Dependencies: `v_math.h`, `v_pow_inline.h`, pow constants/macros from shared data.
- Integration role: `_ZGVnN2vv_pow`.
- Risks/study notes: falls back whole vector if any `x<=0` or inf/nan lane; correctness strong, but throughput penalty in mixed-lane workloads.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/pow_common.h`
- Purpose: Shared scalar helpers for `double` pow-family.
- Key symbols/config: `top12`, `checkint`, `zeroinfnan`.
- Dependencies: `math_config.h`, `<math.h>`, `<stdint.h>`.
- Integration role: reused by vector pow/powr scalar fallback logic.
- Risks/study notes: bit-level integer checks are foundational; any bug propagates to many domain-edge cases.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/pow_sve.c`
- Purpose: SVE `double` `pow` with vector core and scalar fallback for zero/inf/nan cases.
- Key symbols/config: `WANT_SV_POW_SIGN_BIAS=1`, `sv_log_inline` + `sv_exp_inline`, `sv_pow_specialcase`.
- Dependencies: `math_config.h`, `sv_math.h`, `sv_pow_inline.h`.
- Integration role: `_ZGVsMxvv_pow`.
- Risks/study notes: lane predicates around negative `x` + integer `y` are subtle; comment notes reduced handling for extreme `|y|` vs scalar for non-nearest modes.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/powf_advsimd.c`
- Purpose: AdvSIMD `float` `powf` with dedicated handling for negative/subnormal `x`.
- Key symbols/config: `visint/visodd`, `v_powf_core` vs `v_powrf_core`, `special_case()` scalar callback.
- Dependencies: `flt-32/math_config.h`, `powf_common.h`, `v_math.h`, `v_powf_inline.h`.
- Integration role: `_ZGVnN4vv_powf`.
- Risks/study notes: multiple flow branches (normal path, negative/subnormal path, scalar special fixups) make control complexity high.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/powf_common.h`
- Purpose: Shared scalar helpers for `float` pow-family.
- Key symbols/config: `checkint(uint32_t)`, `zeroinfnan(uint32_t)`.
- Dependencies: `flt-32/math_config.h`.
- Integration role: reused by powf/powrf variants.
- Risks/study notes: integer test relies on IEEE-754 encoding; assumptions must hold across toolchains.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/powf_sve.c`
- Purpose: SVE `float` `powf` mirroring AdvSIMD algorithm in predicate form.
- Key symbols/config: `WANT_SV_POWF_SIGN_BIAS=1`, `sv_powf_core`, overflow/underflow bound checks on `ylogx`.
- Dependencies: `flt-32/math_config.h`, `sv_math.h`, `sv_powf_inline.h`.
- Integration role: `_ZGVsMxvv_powf`.
- Risks/study notes: staged reconstruction (`tmp/i/top/k`) and flow clamp logic are high-impact for edge correctness.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/powr_advsimd.c`
- Purpose: AdvSIMD `double` `powr` (`exp(y*log(x))` semantics, stricter domain than `pow`).
- Key symbols/config: `powr_scalar_special_case()` returns NaN for negative `x`; vector fast path reuses `v_pow_inline`.
- Dependencies: `pow_common.h`, `v_math.h`, `v_pow_inline.h`.
- Integration role: `_ZGVnN2vv_powr`.
- Risks/study notes: domain differences vs `pow` are semantic-critical; fallback-on-any-special-lane may reduce throughput.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/powr_sve.c`
- Purpose: SVE `double` `powr` version using `sv_pow_inline` with sign bias disabled.
- Key symbols/config: `WANT_SV_POW_SIGN_BIAS=0`, `powr_specialcase` scalar helper, positive-domain core.
- Dependencies: `math_config.h`, `pow_common.h`, `sv_math.h`, `sv_pow_inline.h`.
- Integration role: `_ZGVsMxvv_powr`.
- Risks/study notes: `x<0` forced NaN in core path; special-case mask built only on positive lanes (`xpos`) is intentional and subtle.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/powrf_advsimd.c`
- Purpose: AdvSIMD `float` `powr` with `powrf` core.
- Key symbols/config: `powrf_specialcase`, `v_powrf_x_is_neg_or_sub`, always NaN for negative finite `x`.
- Dependencies: `flt-32/math_config.h`, `v_math.h`, `v_powrf_inline.h`.
- Integration role: `_ZGVnN4vv_powr`.
- Risks/study notes: semantics differ from `powf` for negative integer exponents; ensure caller expectations match C23 `powr` behavior.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/powrf_sve.c`
- Purpose: SVE `float` `powr` (`powrf`) equivalent.
- Key symbols/config: `WANT_SV_POWF_SIGN_BIAS=0`, `sv_powf_core` reuse with dummy sign bias.
- Dependencies: `flt-32/math_config.h`, `sv_math.h`, `sv_powf_inline.h`.
- Integration role: `_ZGVsMxvv_powr`.
- Risks/study notes: under/overflow post-fix uses predicate blend; comment has minor typo (“underflow and underflow”).

### `sources/base-system/glibc/sysdeps/aarch64/fpu/rsqrt_advsimd.c`
- Purpose: AdvSIMD `double` reciprocal sqrt using hardware estimate + 3 Newton steps.
- Key symbols/config: `inline_rsqrt()`, subnormal scaling bounds (`scale_up=2^54`, `scale_down=2^27`).
- Dependencies: `v_math.h`.
- Integration role: `_ZGVnN2v_rsqrt`.
- Risks/study notes: special path only checks `x<special_bound`; behavior for negative/NaN relies on hardware ops, worth explicit tests.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/rsqrt_sve.c`
- Purpose: SVE `double` rsqrt analog of AdvSIMD implementation.
- Key symbols/config: `svrsqrte_f64`, `svrsqrts_f64`, scaling via `svscale_f64_m`.
- Dependencies: `sv_math.h`.
- Integration role: `_ZGVsMxv_rsqrt`.
- Risks/study notes: exponent scaling expressed as integer exponents; easy to mis-tune if bounds change.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/rsqrtf_advsimd.c`
- Purpose: AdvSIMD `float` rsqrt with 2 Newton refinements.
- Key symbols/config: special bound `0x1p-128f`, scaling `2^22` / `2^11`.
- Dependencies: `v_math.h`.
- Integration role: `_ZGVnN4v_rsqrtf`.
- Risks/study notes: comment typo (`rqsrtf`); domain-special handling mirrors double variant.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/rsqrtf_sve.c`
- Purpose: SVE `float` rsqrt version.
- Key symbols/config: `svrsqrte_f32`, `svrsqrts_f32`, special-case scaling exponents 22/11.
- Dependencies: `sv_math.h`.
- Integration role: `_ZGVsMxv_rsqrtf`.
- Risks/study notes: special detection uses immediate constant instead of `d->special_bound` in compare; keep synchronized.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sin_advsimd.c`
- Purpose: AdvSIMD `double` sin with range reduction by nearest integer multiples of `pi`.
- Key symbols/config: `inv_pi`, split `pi_1/pi_2/pi_3`, degree-13 odd polynomial.
- Dependencies: `v_math.h`.
- Integration role: `_ZGVnN2v_sin`.
- Risks/study notes: scalar fallback for large/special lanes; reduction quality bound limited to `|x|<2^23`.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sin_sve.c`
- Purpose: SVE `double` sin using similar reduction/poly as AdvSIMD.
- Key symbols/config: shift-based rounding (`0x1.8p52`), sign flip via XOR with oddness bit.
- Dependencies: `sv_math.h`.
- Integration role: `_ZGVsMxv_sin`.
- Risks/study notes: special mask built via `|x|<=range_val` inversion; verify inactive-lane masking in `sveor_z`.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sinf_advsimd.c`
- Purpose: AdvSIMD `float` sin with lightweight reduction and degree-7-ish polynomial.
- Key symbols/config: `inv_pi`, split `pi_1/pi_2/pi_3`, oddness mask from rounded quotient.
- Dependencies: `v_math.h`.
- Integration role: `_ZGVnN4v_sinf`.
- Risks/study notes: no tiny-input fast special path; fallback only on large/special lanes.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sinf_sve.c`
- Purpose: SVE `float` sin.
- Key symbols/config: coeffs from Taylor odd terms, packed `negpi1/2/3/invpi`, `RangeVal=2^20`.
- Dependencies: `sv_math.h`.
- Integration role: `_ZGVsMxv_sinf`.
- Risks/study notes: sign reconstruction via `x ^ abs(x)` + oddness flip is compact but non-obvious.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sinh_advsimd.c`
- Purpose: AdvSIMD `double` sinh built from `expm1`.
- Key symbols/config: `special_bound` near expm1 overflow, compound-angle fallback using `cosh(9)` scaling.
- Dependencies: `v_math.h`, `v_expm1_inline.h`.
- Integration role: `_ZGVnN2v_sinh`.
- Risks/study notes: large-argument path subtracts 9 and multiplies by tuned `cosh_9`; numeric tuning is fragile.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sinh_sve.c`
- Purpose: SVE `double` sinh using specialized FEXPA-based `expm1_inline`.
- Key symbols/config: local expm1 mini-table (`expm1_data`), `small_bound` for lookup correction, `special_case()` with `cosh_9`.
- Dependencies: `sv_math.h`.
- Integration role: `_ZGVsMxv_sinh`.
- Risks/study notes: file header says “atanh function” (comment mismatch); naming of constants and lookup condition are maintenance-sensitive.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sinhf_advsimd.c`
- Purpose: AdvSIMD `float` sinh via `expm1f_inline`.
- Key symbols/config: special/inf bounds, `cosh_9`, sign restoration with half-sign trick.
- Dependencies: `v_math.h`, `v_expm1f_inline.h`.
- Integration role: `_ZGVnN4v_sinhf`.
- Risks/study notes: uses adjusted large-argument identity to avoid early overflow; constant tuning affects both accuracy and overflow threshold.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sinhf_sve.c`
- Purpose: SVE `float` sinh using `expm1f_inline` on fast path and `expf_inline` in special path.
- Key symbols/config: `special_bound`, `cosh_9`, `halff` sign packing.
- Dependencies: `sv_expm1f_inline.h`, `sv_expf_inline.h`, `sv_math.h`.
- Integration role: `_ZGVsMxv_sinhf`.
- Risks/study notes: mixed helper usage (`expm1f` + `expf`) increases consistency burden across helper updates.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sinpi_advsimd.c`
- Purpose: AdvSIMD `double` `sinpi(x)` (`sin(pi*x)`) with nearest-integer reduction.
- Key symbols/config: degree-9 coeff table and `v_pw_horner_9_f64`.
- Dependencies: `v_math.h`, `poly_advsimd_f64.h`.
- Integration role: `_ZGVnN2v_sinpi`.
- Risks/study notes: sign selection by rounded parity; for huge `x` parity extraction reliability depends on representable integer range.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sinpi_sve.c`
- Purpose: SVE `double` sinpi equivalent.
- Key symbols/config: `range_val=2^63` gate for parity sign flip, `sv_pw_horner_9_f64_x`.
- Dependencies: `sv_math.h`, `poly_sve_f64.h`.
- Integration role: `_ZGVsMxv_sinpi`.
- Risks/study notes: parity only trusted under `|x|<2^63`; outside range sign flip intentionally suppressed.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sinpif_advsimd.c`
- Purpose: AdvSIMD `float` sinpif.
- Key symbols/config: 6-term Taylor-like coefficients, pairwise Horner `v_pw_horner_5_f32`.
- Dependencies: `v_math.h`, `poly_advsimd_f32.h`.
- Integration role: `_ZGVnN4v_sinpif`.
- Risks/study notes: straightforward reduction/parity logic; large-`x` parity precision remains key limit.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sinpif_sve.c`
- Purpose: SVE `float` sinpif.
- Key symbols/config: `range_val=2^31`, Horner `sv_horner_5_f32_x`.
- Dependencies: `sv_math.h`, `poly_sve_f32.h`.
- Integration role: `_ZGVsMxv_sinpif`.
- Risks/study notes: sign parity masked by range check; consistent with `float` integer precision limits.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sv_exp_special_inline.h`
- Purpose: Shared SVE `double` exp special-case helper (`scale*(1+poly)` overflow/underflow-safe reconstruction).
- Key symbols/config: `SV_EXP_SPECIAL_DATA` biases (`special_offset`, `special_bias1/2`), `special_case()` split scale into `s1*s2`.
- Dependencies: `sv_math.h`.
- Integration role: utility include for exp-like kernels.
- Risks/study notes: magic constants encode exponent arithmetic; must track IEEE-bit assumptions exactly.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sv_expf_inline.h`
- Purpose: SVE `float` inline `exp` approximation helper.
- Key symbols/config: `SV_EXPF_DATA` (`inv_ln2`, `ln2_hi/lo`, `shift`, `c1`), `expf_inline()` with `svexpa`.
- Dependencies: `sv_math.h`.
- Integration role: reused by higher-level functions (e.g., `sinhf_sve` special path).
- Risks/study notes: low-order polynomial (up to `r^2`) is fast but accuracy/domain assumptions depend on caller reduction bounds.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sv_expf_special_inline.h`
- Purpose: Shared SVE `float` exp/expm1 special handling.
- Key symbols/config: `SV_EXPF_SPECIAL_DATA`, `special_exp()`, `special_case()` for expm1-style correction.
- Dependencies: `sv_math.h`.
- Integration role: helper for expBm1 family.
- Risks/study notes: hardcoded overflow threshold (`n>192`) and exponent bit arithmetic are brittle if table scaling changes.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sv_expm1f_inline.h`
- Purpose: SVE `float` inline `expm1f`.
- Key symbols/config: `SV_EXPM1F_DATA`, argument reduction with `j=round(x/ln2)`, polynomial in reduced `f`.
- Dependencies: `sv_math.h`.
- Integration role: shared by `sinhf_sve` and potential expm1-based kernels.
- Risks/study notes: accuracy near zero depends on careful `ln2_hi/lo` split and final `2^j` reconstruction.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sv_log1p_inline.h`
- Purpose: Shared SVE `double` `log1p` core helper.
- Key symbols/config: global `sv_log1p_data`, optional compile-time `WANT_SV_LOG1P_K0_SHORTCUT`.
- Dependencies: `sv_math.h`; caller must define shortcut macro before include.
- Integration role: reusable inline engine for SVE log1p-dependent functions.
- Risks/study notes: `ln2_lo/ln2_hi` field naming appears swapped relative to values; logic still consistent via lane loads but naming is a maintenance hazard.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sv_log1pf_inline.h`
- Purpose: Shared SVE `float` `log1pf` helper.
- Key symbols/config: `sv_log1pf_data`, exponent-manipulation reduction into `[-0.25,0.5]`, polynomial on `m_scale`.
- Dependencies: `sv_math.h`.
- Integration role: called by `log1pf_sve` and other routines needing `log1p(float)`.
- Risks/study notes: bit masks (`SignExponentMask`) and scale-back constants are tightly coupled to IEEE-754 layout.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sv_math.h`
- Purpose: SVE libm utility layer (naming macros, vector dup helpers, scalar fallback adapters).
- Key symbols/config: `SV_NAME_*` mangling macros, `sv_call_f32/f64` and `sv_call2_f32/f64`, `svstr_p`.
- Dependencies: `<arm_sve.h>`, `vecmath_config.h`.
- Integration role: foundational utility included by nearly all SVE kernels.
- Risks/study notes: scalar callback helpers marshal predicate bits manually; correctness depends on bit layout assumptions (`svcntd`, predicate byte mapping).

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sv_pow_inline.h`
- Purpose: Shared SVE `double` pow core (`log` + `exp`) with optional sign-bias support.
- Key symbols/config: `WANT_SV_POW_SIGN_BIAS`, local `data` (log/exp coeffs), `sv_log_inline`, `sv_exp_inline`, special overflow/underflow handlers.
- Dependencies: `pow_common.h`, global pow tables (`__v_pow_log_data`, `__v_pow_exp_data`), `sv_math.h`.
- Integration role: core engine for `pow_sve` and `powr_sve`.
- Risks/study notes: very dense bit arithmetic and threshold constants (`SmallExp/BigExp/HugeExp`) make regression risk high.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/sv_powf_inline.h`
- Purpose: Shared SVE `float` pow core (computed in widened `double` precision).
- Key symbols/config: `WANT_SV_POWF_SIGN_BIAS`, `sv_powf_core_ext`, `sv_powf_core`, bounds (`uflow_bound/oflow_bound`), table aliases `Tinvc/Tlogc/Texp`.
- Dependencies: `powf_common.h`, global `__v_powf_data`, `sv_math.h`.
- Integration role: core reused by `powf_sve` and `powrf_sve`.
- Risks/study notes: unpack/promote/interleave pipeline is performance-sensitive and easy to break with predicate mistakes.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/tan_advsimd.c`
- Purpose: AdvSIMD `double` tan with reduction by `pi/2`, polynomial on half-angle, then recombination via double-angle/reciprocity.
- Key symbols/config: `half_pi` split, `two_over_pi`, coeffs `poly[9]`, `special_case()` scalar fallback.
- Dependencies: `v_math.h`, `poly_advsimd_f64.h`.
- Integration role: `_ZGVnN2v_tan`.
- Risks/study notes: quadrant handling (`no_recip`) and sign-swapping numerators/denominators are common bug hotspots.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/tan_sve.c`
- Purpose: SVE `double` tan analog.
- Key symbols/config: coeff partition (`c2,c4,c6,c8` + `poly_1357`), reciprocal branch via parity of rounded quotient.
- Dependencies: `sv_math.h`, `poly_sve_f64.h`.
- Integration role: `_ZGVsMxv_tan`.
- Risks/study notes: special-case handler recomputes reciprocal path and calls scalar for flagged lanes; parity extraction must remain consistent with main path.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/tanf_advsimd.c`
- Purpose: AdvSIMD `float` tan with reduction by `pi/2`, Estrin polynomial, reciprocal on alternating intervals.
- Key symbols/config: packed `pi_consts` (`-pi/2` hi/mid/lo + `2/pi`), `eval_poly()`, range gate `0x1p15f`.
- Dependencies: `v_math.h`, `poly_advsimd_f32.h`.
- Integration role: `_ZGVnN4v_tanf`.
- Risks/study notes: reciprocal branch (`pred_alt`) driven by rounded quotient parity; large input fallback to scalar is essential for robustness.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/tanf_sve.c`
- Purpose: SVE `float` tan implementation matching AdvSIMD strategy.
- Key symbols/config: `pio2_1/2/3`, `invpio2`, coefficients `c0..c5`, range gate `0x1p15f`.
- Dependencies: `sv_math.h`.
- Integration role: `_ZGVsMxv_tanf`.
- Risks/study notes: branchless sign/reciprocal path is compact; special-case scalar fallback receives precomputed reciprocal candidate and mask.

