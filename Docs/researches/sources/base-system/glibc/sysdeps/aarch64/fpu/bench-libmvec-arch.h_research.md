# Research: sources/base-system/glibc/sysdeps/aarch64/fpu/bench-libmvec-arch.h

Source group: `group-002623-234c53112536`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/Makefile`
- **Purpose:** Declares AArch64 libmvec function set, build targets, tests, benches, and per-file SVE compile flags.
- **Key symbols/config:** `libmvec-supported-funcs`, `libmvec-support`, `sve-cflags`, `bench-libmvec`, `libmvec-tests`, `STATIC-BENCHTESTS`.
- **Dependencies:** Python bench generators (`bench_libmvec_advsimd.py`, `bench_libmvec_sve.py`), `mathvec`/`math` libs.
- **Integration role:** Central wiring between mathvec sources, symbol variants (float/double, AdvSIMD/SVE), and benchmark/test generation.
- **Risks:** Function list drift vs actual files/Versions; forced `-mcpu/-march` overrides may hide target-specific issues.
- **Study notes:** Start here to understand naming conventions and why every function exists in four vector flavors.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/Versions`
- **Purpose:** Symbol version script for `libmvec` exported vector ABI.
- **Key symbols/config:** `_ZGV...` symbols grouped by `GLIBC_2.38` through `GLIBC_2.44`.
- **Dependencies:** Built object symbol names must exactly match this map.
- **Integration role:** ABI contract; controls when new vector functions become visible and under what GLIBC version.
- **Risks:** Missing or wrong symbol version breaks compatibility/linking.
- **Study notes:** Track feature timeline: base trig/exp/log first, then hyperbolics/pi-family/powr/rsqrt later.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/acos_advsimd.c`
- **Purpose:** Double AdvSIMD `acos` via shared asin-style polynomial and piecewise transform.
- **Key symbols/config:** `data` coeffs `c0..c11`, `pi`, `pi_over_2`, `abs_mask`; Estrin order-11.
- **Dependencies:** `v_math.h` intrinsics/macros.
- **Integration role:** Implements `_ZGVnN2v_acos` family backend.
- **Risks:** Domain-edge behavior near `|x|≈1`; branchless sign/offset logic is easy to break.
- **Study notes:** Reuses one polynomial for both `[0,0.5]` and `[0.5,1]` via change of variables.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/acos_sve.c`
- **Purpose:** SVE double `acos` matching AdvSIMD algorithm with predicate-aware intrinsics.
- **Key symbols/config:** `svmla_lane` Estrin, `a_gt_half`, sign-bit synthesis for final affine step.
- **Dependencies:** `sv_math.h`.
- **Integration role:** Scalable-vector variant `_ZGVsMxv_acos`.
- **Risks:** Predicate misuse can corrupt inactive lanes; sign/mul/add bit tricks are non-obvious.
- **Study notes:** Compare line-by-line with AdvSIMD to verify numerical parity.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/acosf_advsimd.c`
- **Purpose:** Float AdvSIMD `acosf`, order-4 polynomial.
- **Key symbols/config:** `poly[5]`, `AbsMask`, `Half`, `v_horner_4_f32`.
- **Dependencies:** `v_math.h`, `poly_advsimd_f32.h`.
- **Integration role:** `_ZGVnN4v_acosf` and hidden alias macros.
- **Risks:** Float precision/ULP tightness near transition at `|x|=0.5`.
- **Study notes:** Same piecewise structure as double, cheaper polynomial.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/acosf_sve.c`
- **Purpose:** SVE float `acosf`.
- **Key symbols/config:** `sv_horner_4_f32_x`, `a_gt_half`, sign-restore using bit OR.
- **Dependencies:** `sv_math.h`, `poly_sve_f32.h`.
- **Integration role:** `_ZGVsMxv_acosf` scalable path.
- **Risks:** Special values depend on generic path behavior (no explicit scalar fallback).
- **Study notes:** Good template for other SVE float odd/even trig-inverse transforms.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/acosh_advsimd.c`
- **Purpose:** Double AdvSIMD `acosh` based on `log1p`.
- **Key symbols/config:** `WANT_V_LOG1P_K0_SHORTCUT`, `thresh` (`2^511` logic), `special_case`.
- **Dependencies:** `v_log1p_inline.h`.
- **Integration role:** Provides domain-aware `acosh` with large-argument shortcut `ln(2x)`.
- **Risks:** Special-lane selection must preserve `x<1 -> NaN`, `x=inf -> inf`.
- **Study notes:** Shows common pattern: fast main path + lane-wise special correction.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/acosh_sve.c`
- **Purpose:** SVE double `acosh` using `sv_log1p_inline`.
- **Key symbols/config:** `One`, `Thres`, `special_case` with `ln2` add and inf/nan checks.
- **Dependencies:** `sv_log1p_inline.h`.
- **Integration role:** SVE equivalent of AdvSIMD acosh.
- **Risks:** Predicate composition (`special`, `is_inf_nan`) can misclassify NaN/inf if changed.
- **Study notes:** Uses scalar-like semantics but masked lane operations.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/acoshf_advsimd.c`
- **Purpose:** Float AdvSIMD `acoshf` using `log1pf_inline`.
- **Key symbols/config:** `special_bound_u16` via narrowed exponent check; special mask widening.
- **Dependencies:** `v_log1pf_inline.h`.
- **Integration role:** Float hyperbolic inverse with overflow-safe special path.
- **Risks:** 16-bit predicate widening is delicate; incorrect mask expansion breaks lane select.
- **Study notes:** Good example of low-cost special detection with `vsubhn_u32`.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/acoshf_sve.c`
- **Purpose:** SVE float `acoshf`.
- **Key symbols/config:** `Thres`, `special_case` handling `x<1`, `x==inf`, NaN.
- **Dependencies:** `sv_math.h`, `sv_log1pf_inline.h`.
- **Integration role:** Scalable float hyperbolic inverse.
- **Risks:** Comments mention `2^64` regime; threshold semantics are bit-pattern based.
- **Study notes:** Shares formula `log1p(x-1 + sqrt((x-1)(x+1)))`.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/acospi_advsimd.c`
- **Purpose:** Double AdvSIMD `acospi` (normalized by π).
- **Key symbols/config:** dedicated asinpi polynomial coeffs, `inv_pi`, piecewise transforms.
- **Dependencies:** `v_math.h`.
- **Integration role:** Implements new pi-scaled inverse trig API family.
- **Risks:** Mixed affine forms (`0.5`, `1`, `±2`) are easy to sign-flip incorrectly.
- **Study notes:** Not simply `acos(x)/pi`; tuned directly for ulp quality.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/acospi_sve.c`
- **Purpose:** SVE double `acospi`.
- **Key symbols/config:** same order-11 Estrin + `inv_pi`, lane-wise sign/mul/add bit construction.
- **Dependencies:** `sv_math.h`.
- **Integration role:** `_ZGVsMxv_acospi`.
- **Risks:** Slightly different predicate names (`a_gt_half`) vs AdvSIMD; parity testing needed.
- **Study notes:** Mirrors acos/advsimd structure with π-normalization folded in.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/acospif_advsimd.c`
- **Purpose:** Float AdvSIMD `acospif`.
- **Key symbols/config:** order-5 Estrin, `inv_pi`, branchless sign handling.
- **Dependencies:** `v_math.h`.
- **Integration role:** Float pi-scaled acos vector entry.
- **Risks:** Accuracy degrades most in high-interval branch (`|x|>0.5`), per comments.
- **Study notes:** Coefficients differ from `acosf` (targeting `asin(x)/pi` basis).

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/acospif_sve.c`
- **Purpose:** SVE float `acospif`.
- **Key symbols/config:** compact Horner-like chain for poly, `half`-based final form.
- **Dependencies:** `sv_math.h`.
- **Integration role:** SVE variant of float acospi.
- **Risks:** Coefficients are not identical to AdvSIMD; cross-impl drift can happen.
- **Study notes:** Uses `svmad_x`/`svmla_x` mix; verify FMA ordering effects on ulp.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/advsimd_f32_protos.h`
- **Purpose:** Hidden prototype declarations for all AdvSIMD float vector routines.
- **Key symbols/config:** `libmvec_hidden_proto(V_NAME_F1/F2(...))`.
- **Dependencies:** macro definitions from libmvec headers.
- **Integration role:** Internal linkage hygiene; enables aliasing/ifunc wiring.
- **Risks:** Prototype omissions create link/runtime mismatches.
- **Study notes:** Checklist file for supported float APIs.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/asin_advsimd.c`
- **Purpose:** Double AdvSIMD `asin`.
- **Key symbols/config:** shared coeff set with acos; piecewise formula with `pi/2 - 2Q`.
- **Dependencies:** `v_math.h`.
- **Integration role:** `_ZGVnN2v_asin`.
- **Risks:** Transition region around `0.5` dominates worst-case ulp.
- **Study notes:** Compare with acos: same core polynomial, different finalize stage.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/asin_sve.c`
- **Purpose:** SVE double `asin`.
- **Key symbols/config:** predicate `a_ge_half`, Estrin chain, sign reinsertion.
- **Dependencies:** `sv_math.h`.
- **Integration role:** `_ZGVsMxv_asin`.
- **Risks:** Inactive-lane semantics must remain consistent in all `svmla_x`/`svmad_m`.
- **Study notes:** Good reference for SVE odd-function sign restoration.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/asinf_advsimd.c`
- **Purpose:** Float AdvSIMD `asinf`.
- **Key symbols/config:** order-4 polynomial, pairwise/Horner mix.
- **Dependencies:** `v_math.h`.
- **Integration role:** `_ZGVnN4v_asinf` + aliases.
- **Risks:** Near-1 inputs rely heavily on cancellation handling in transformed branch.
- **Study notes:** Uses explicit bitmask sign copy at end.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/asinf_sve.c`
- **Purpose:** SVE float `asinf`.
- **Key symbols/config:** `poly[5]`, `sv_horner_4_f32_x`, `a_ge_half`.
- **Dependencies:** `sv_math.h`, `poly_sve_f32.h`.
- **Integration role:** `_ZGVsMxv_asinf`.
- **Risks:** Path selection and sqrt masking correctness are critical for NaN behavior.
- **Study notes:** Algorithmic twin of AdvSIMD float asin.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/asinh_advsimd.c`
- **Purpose:** Double AdvSIMD `asinh` with two regimes (`|x|>=1` log-path, else polynomial).
- **Key symbols/config:** large coefficient table, internal `log_inline`, `huge_bound` (`2^511`) special handling.
- **Dependencies:** `v_math.h`, `poly_advsimd_f64.h`, `__v_log_data`.
- **Integration role:** High-accuracy vector asinh with custom inlined log.
- **Risks:** Complex lookup/log path and special-lane blending are maintenance-heavy.
- **Study notes:** Most intricate file in this batch; study `lookup()` + two-option blend first.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/asinh_sve.c`
- **Purpose:** SVE double `asinh`, mirroring dual-regime strategy.
- **Key symbols/config:** `__sv_log_inline`, polynomial coefficients split into even/odd groups, `Thres`.
- **Dependencies:** `sv_math.h`, `__v_log_data`.
- **Integration role:** Scalable counterpart of AdvSIMD asinh.
- **Risks:** Custom log copy diverging from canonical log implementation.
- **Study notes:** Has explicit NaN/inf handling in `special_case`; sign applied at end via XOR.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/asinhf_advsimd.c`
- **Purpose:** Float AdvSIMD `asinhf` using `log1pf_inline`.
- **Key symbols/config:** `square_lim` threshold (`sqrt(FLT_MAX)`), sign extracted separately.
- **Dependencies:** `v_math.h`, `v_log1pf_inline.h`.
- **Integration role:** Fast float asinh plus overflow-safe special path.
- **Risks:** Division/sqrt on extreme lanes can contaminate values before masking if logic changes.
- **Study notes:** Formula uses `x + x^2/(1+sqrt(x^2+1))` for stability.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/asinhf_sve.c`
- **Purpose:** SVE float `asinhf`.
- **Key symbols/config:** `BigBound`, special path adds `ln2` to `log(ax)` for huge `x`.
- **Dependencies:** `sv_math.h`, `sv_log1pf_inline.h`.
- **Integration role:** SVE float asinh entry.
- **Risks:** Special predicate only based on magnitude threshold; relies on final path for NaN/inf.
- **Study notes:** Very close structurally to SVE double asinh but with `log1pf` backend.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/asinpi_advsimd.c`
- **Purpose:** Double AdvSIMD `asinpi`.
- **Key symbols/config:** reuses asin polynomial, then multiply by `inv_pi`.
- **Dependencies:** `v_math.h`.
- **Integration role:** Pi-scaled inverse sine ABI.
- **Risks:** Additional multiply can amplify error near branch boundary.
- **Study notes:** Same two-interval asin core; only final normalization differs.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/asinpi_sve.c`
- **Purpose:** SVE double `asinpi`.
- **Key symbols/config:** order-11 Estrin, signed `inv_pi` trick in final multiply.
- **Dependencies:** `sv_math.h`.
- **Integration role:** `_ZGVsMxv_asinpi`.
- **Risks:** Sign of `inv_pi` is injected via bit OR; subtle but intentional.
- **Study notes:** Checks against scalar should emphasize tiny inputs and near-1 inputs.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/asinpif_advsimd.c`
- **Purpose:** Float AdvSIMD `asinpif`.
- **Key symbols/config:** order-5 Estrin, includes `1/pi` in polynomial final coefficient.
- **Dependencies:** `v_math.h`.
- **Integration role:** float pi-scaled asin vector routine.
- **Risks:** Highest ulp in transformed high interval.
- **Study notes:** Final branch for `|x|>=0.5` uses `0.5 - 2Q`.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/asinpif_sve.c`
- **Purpose:** SVE float `asinpif`.
- **Key symbols/config:** pairwise Horner order-5, sign reinsertion with XOR.
- **Dependencies:** `sv_math.h`.
- **Integration role:** scalable float asinpif path.
- **Risks:** Coefficient/data comment still references older asin wording; potential documentation drift.
- **Study notes:** Validate behavior for very small magnitudes where pi-scaling is sensitive.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atan2_advsimd.c`
- **Purpose:** Double AdvSIMD `atan2`.
- **Key symbols/config:** `zeroinfnan` detector, sign quadrant logic, split Estrin degree-19.
- **Dependencies:** `math_config.h`, `v_math.h`, scalar fallback via `v_call2_f64`.
- **Integration role:** Core 2-argument inverse tangent vector API.
- **Risks:** Quadrant shift logic and special fallback mask are correctness-critical.
- **Study notes:** `num/den` transformation normalizes to `|z|<=1` before polynomial.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atan2_sve.c`
- **Purpose:** SVE double `atan2`.
- **Key symbols/config:** predicate special detection, sign synthesis, split Estrin.
- **Dependencies:** `math_config.h`, `sv_math.h`, scalar fallback `sv_call2_f64`.
- **Integration role:** SVE atan2 backend.
- **Risks:** Shift construction differs from AdvSIMD (bit+multiply form); easy to regress.
- **Study notes:** Great case study for quadrant handling under predication.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atan2f_advsimd.c`
- **Purpose:** Float AdvSIMD `atan2f`.
- **Key symbols/config:** degree-7 poly, `comp_const` special detector.
- **Dependencies:** `v_math.h`, scalar fallback.
- **Integration role:** float two-argument atan.
- **Risks:** fp32 division and close `x≈y` inputs dominate error.
- **Study notes:** Same structure as double atan2 with reduced polynomial depth.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atan2f_sve.c`
- **Purpose:** SVE float `atan2f`.
- **Key symbols/config:** `zeroinfnan`, shift via sign + `pi/2`.
- **Dependencies:** `sv_math.h`, `sv_call2_f32`.
- **Integration role:** scalable float atan2.
- **Risks:** `svdiv_x` used on all active lanes; masking around special lanes must remain robust.
- **Study notes:** Polynomial is pure Estrin degree-7.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atan2pi_advsimd.c`
- **Purpose:** Double AdvSIMD `atan2pi` (atan2 divided by π).
- **Key symbols/config:** custom `atanpi` polynomial with `c0=1/pi`, special fallback via scalar `atan2 * 1/pi`.
- **Dependencies:** `v_math.h`.
- **Integration role:** Pi-normalized two-arg inverse tangent API.
- **Risks:** No scalar `atan2pi`; fallback composition must preserve special semantics.
- **Study notes:** Shift terms are `-1,-0.5,0,0.5` instead of radian constants.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atan2pi_sve.c`
- **Purpose:** SVE double `atan2pi`.
- **Key symbols/config:** same normalized shift logic, `special_case` uses scalar `atan2` then `*1/pi`.
- **Dependencies:** `math_config.h`, `sv_math.h`.
- **Integration role:** scalable atan2pi.
- **Risks:** Mixed-path consistency with AdvSIMD/scalar in NaN/inf corners.
- **Study notes:** Coefficients mirror AdvSIMD double atan2pi.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atan2pif_advsimd.c`
- **Purpose:** Float AdvSIMD `atan2pif`.
- **Key symbols/config:** float degree-8-ish compressed poly terms, special fallback `atan2f * 1/pi`.
- **Dependencies:** `v_math.h`.
- **Integration role:** float normalized atan2.
- **Risks:** Special-case blending with `vbslq_f32` must avoid changing non-special lanes.
- **Study notes:** Uses same quadrant logic as atan2f, different scale/coeffs.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atan2pif_sve.c`
- **Purpose:** SVE float `atan2pif`.
- **Key symbols/config:** `comp_const`, shift in half-turn units, special via `sv_call2_f32(atan2f)*1/pi`.
- **Dependencies:** `sv_math.h`.
- **Integration role:** scalable float atan2pi.
- **Risks:** Comment says “atan2pi” while function is float; ensure symbol mapping, not comments.
- **Study notes:** Pure Estrin form on reduced `z`.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atan_advsimd.c`
- **Purpose:** Double AdvSIMD `atan`.
- **Key symbols/config:** reduction using `z=-1/x` for `|x|>1`, degree-19 split Estrin.
- **Dependencies:** `v_math.h`.
- **Integration role:** base inverse tangent vector kernel.
- **Risks:** No explicit fallback; relies on approximation behavior for inf/nan/fenv nuance.
- **Study notes:** Shares polynomial table with atan2 radian implementation.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atan_sve.c`
- **Purpose:** SVE double `atan`.
- **Key symbols/config:** same reduction, shift built from `neg_one/shift_val`, split Estrin.
- **Dependencies:** `sv_math.h`.
- **Integration role:** SVE atan backend.
- **Risks:** Constant packing comments mention reuse hacks; readability/maintainability tradeoff.
- **Study notes:** Good target for verifying SVE vs AdvSIMD bitwise closeness.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atanf_advsimd.c`
- **Purpose:** Float AdvSIMD `atanf`.
- **Key symbols/config:** degree-7 polynomial, sign-mask + `pi/2` reduction.
- **Dependencies:** `v_math.h`, `poly_advsimd_f32.h`.
- **Integration role:** float atan.
- **Risks:** Reduction branch near `|x|=1` is principal error hotspot.
- **Study notes:** Straightforward template for float odd function with reciprocal reduction.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atanf_sve.c`
- **Purpose:** SVE float `atanf`.
- **Key symbols/config:** same reduction and coeffs; `shift_val=pi/2`.
- **Dependencies:** `sv_math.h`.
- **Integration role:** scalable atanf path.
- **Risks:** No special-case fallback; fenv details depend on hardware instructions.
- **Study notes:** Minimal SVE port of AdvSIMD algorithm.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atanh_advsimd.c`
- **Purpose:** Double AdvSIMD `atanh` using `log1p(2x/(1-x))`.
- **Key symbols/config:** `WANT_V_LOG1P_K0_SHORTCUT 0`, `halfsign`, domain special handling for `|x|>=1`.
- **Dependencies:** `v_log1p_inline.h`.
- **Integration role:** hyperbolic inverse tangent vector function.
- **Risks:** Correct signed infinities at `x=±1` and NaN for `|x|>1` are critical.
- **Study notes:** Half-sign multiplication pattern reused in float/SVE variants.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atanh_sve.c`
- **Purpose:** SVE double `atanh`.
- **Key symbols/config:** `halfsign` bit assembly, `special_case` using `ax==1` and `special`.
- **Dependencies:** `sv_log1p_inline.h`.
- **Integration role:** scalable atanh double.
- **Risks:** Special mask also catches NaNs; behavior intentionally routes to NaN.
- **Study notes:** Uses same transformed expression as AdvSIMD with predication.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atanhf_advsimd.c`
- **Purpose:** Float AdvSIMD `atanhf`.
- **Key symbols/config:** `abs_mask`, `half`, explicit `pinf/minf/nan` constants.
- **Dependencies:** `v_math.h`, `v_log1pf_inline.h`.
- **Integration role:** float atanh vector implementation.
- **Risks:** Multiple layered special selects; ordering matters for ±1 and NaN.
- **Study notes:** Clean explicit handling for `x==1`, `x==-1`, `|x|>1`.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atanhf_sve.c`
- **Purpose:** SVE float `atanhf`.
- **Key symbols/config:** `halfsign` built by OR with `0x3f000000`, special uses global `sv_log1pf_data`.
- **Dependencies:** `sv_math.h`, `sv_log1pf_inline.h`.
- **Integration role:** scalable float atanh.
- **Risks:** Uses `svptrue_b32()` in several ops; inactive lane policy should be reviewed when integrating.
- **Study notes:** Simpler special logic than AdvSIMD but same domain semantics.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atanpi_advsimd.c`
- **Purpose:** Double AdvSIMD `atanpi`.
- **Key symbols/config:** polynomial for `atan(x)/pi`, shift in half-turns (`±0.5`).
- **Dependencies:** `v_math.h`.
- **Integration role:** pi-scaled one-arg atan API.
- **Risks:** Correct sign injection into shift is key for `x<-1`.
- **Study notes:** Same reduction structure as atan, with normalized constants.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atanpi_sve.c`
- **Purpose:** SVE double `atanpi`.
- **Key symbols/config:** `shift_val=1.5` trick with `neg_one` to synthesize `0.5`.
- **Dependencies:** `sv_math.h`.
- **Integration role:** scalable atanpi.
- **Risks:** Constant-synthesis trick is opaque; regression risk during refactor.
- **Study notes:** Polynomial and structure mirror AdvSIMD atanpi.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atanpif_advsimd.c`
- **Purpose:** Float AdvSIMD `atanpif`.
- **Key symbols/config:** coefficients from Remez, half-shift mask.
- **Dependencies:** `v_math.h`.
- **Integration role:** float atanpi kernel.
- **Risks:** fp32 reciprocal reduction around `|x|≈1` sensitive to ulp.
- **Study notes:** Directly emits `shift + z*P(z^2)` (no extra multiply by `1/pi` later).

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/atanpif_sve.c`
- **Purpose:** SVE float `atanpif`.
- **Key symbols/config:** `shift_val=1.5` pattern, pairwise-style polynomial assembly.
- **Dependencies:** `sv_math.h`.
- **Integration role:** scalable float atanpi.
- **Risks:** Uses always-active operations for some steps; lane masking assumptions matter.
- **Study notes:** Mirrors SVE atanpi(double) style with float coeffs.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/bench-libmvec-arch.h`
- **Purpose:** Runtime architecture gate for benchmark binaries.
- **Key symbols/config:** `INIT_ARCH()`, `supported()`, `REQUIRE_SVE`, `getauxval(AT_HWCAP)`.
- **Dependencies:** `<sys/auxv.h>`, HWCAP bits.
- **Integration role:** Skips benches with exit code `77` on unsupported hardware.
- **Risks:** Only checks SVE when macro is set; other ISA assumptions are unchecked.
- **Study notes:** Important for CI portability and avoiding false benchmark failures.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cbrt_advsimd.c`
- **Purpose:** Double AdvSIMD `cbrt` using frexp-like decomposition + polynomial + 2 Newton steps.
- **Key symbols/config:** `table[5]=2^((i-2)/3)`, `exp_bias`, `special_case`.
- **Dependencies:** `v_math.h`, `poly_advsimd_f64.h`, scalar fallback.
- **Integration role:** high-accuracy vector cube root with sign restore.
- **Risks:** Subnormal handling relies on special fallback; decomposition is intentionally approximate.
- **Study notes:** Classic `m*2^e` split plus remainder-class table recombination.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cbrt_sve.c`
- **Purpose:** SVE double `cbrt`.
- **Key symbols/config:** same decomposition/Newton/table strategy; `svscale_x` for ldexp-like step.
- **Dependencies:** `sv_math.h`, `poly_sve_f64.h`, `sv_call_f64`.
- **Integration role:** scalable cbrt double.
- **Risks:** Table gather indices (`em3+2`) must stay bounded [-2,2].
- **Study notes:** Very close conceptual match to AdvSIMD version.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cbrtf_advsimd.c`
- **Purpose:** Float AdvSIMD `cbrtf` with one Newton iteration.
- **Key symbols/config:** rough poly in `[0.5,1]`, table correction by exponent mod 3.
- **Dependencies:** `v_math.h`, `poly_advsimd_f32.h`.
- **Integration role:** float cbrt vector routine.
- **Risks:** One-iteration approach trades speed vs accuracy; relies on good initial poly.
- **Study notes:** Special detection via narrowed exponent check (`vsubhn_u32`).

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cbrtf_sve.c`
- **Purpose:** SVE float `cbrtf`.
- **Key symbols/config:** same table/Newton method, `svscale_x` for exponent scaling.
- **Dependencies:** `sv_math.h`, `poly_sve_f32.h`.
- **Integration role:** scalable float cbrt.
- **Risks:** Subnormal/special lanes must route to scalar fallback correctly.
- **Study notes:** Good SVE example of mixed integer/float exponent arithmetic.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cos_advsimd.c`
- **Purpose:** Double AdvSIMD `cos` via range reduction and sine polynomial over reduced interval.
- **Key symbols/config:** `inv_pi`, `pi_1..pi_3` split constants, `odd` sign-flip bit.
- **Dependencies:** `v_math.h`, scalar fallback for out-of-range.
- **Integration role:** base cosine vector kernel.
- **Risks:** High-range reduction accuracy depends on split-π constants.
- **Study notes:** Computes `sin(r)` then flips sign based on quadrant parity.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cos_sve.c`
- **Purpose:** SVE double `cos` using trigonometric instructions (`FTMAD/FTSSEL/FTSMUL`).
- **Key symbols/config:** `inv_pio2`, `pio2_1..3`, special range bound `2^23`.
- **Dependencies:** `sv_math.h`, scalar fallback.
- **Integration role:** high-throughput SVE cosine.
- **Risks:** ISA-specific trig instructions reduce portability/readability.
- **Study notes:** Distinct from polynomial-only AdvSIMD path; relies on hardware trig support.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cosf_advsimd.c`
- **Purpose:** Float AdvSIMD `cosf`.
- **Key symbols/config:** 4-term polynomial, split π constants, odd-parity sign toggle.
- **Dependencies:** `v_math.h`, scalar fallback.
- **Integration role:** float cosine vector path.
- **Risks:** Large-magnitude arguments routed to scalar to avoid reduction loss.
- **Study notes:** Same structure as double but with fp32 tuning.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cosf_sve.c`
- **Purpose:** SVE float `cosf` using trig instructions.
- **Key symbols/config:** `neg_pio2_*`, `inv_pio2`, `shift`; `svtmad` polynomial-like sequence.
- **Dependencies:** `sv_math.h`, scalar fallback.
- **Integration role:** scalable float cosine.
- **Risks:** Correctness tightly coupled to instruction semantics of `svtssel/svtsmul/svtmad`.
- **Study notes:** Range guard at `2^20` before fallback.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cosh_advsimd.c`
- **Purpose:** Double AdvSIMD `cosh` using `exp_inline` + reciprocal term.
- **Key symbols/config:** custom `exp_inline`, `special_bound`, `inf_bound`, `cosh_9` offset trick.
- **Dependencies:** `v_math.h`, `__v_exp_tail_data`.
- **Integration role:** vector hyperbolic cosine with overflow-safe special handling.
- **Risks:** Large-argument handling depends on carefully tuned bound constants.
- **Study notes:** Uses compound-angle reduction (`x-9`) to delay overflow.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cosh_sve.c`
- **Purpose:** SVE double `cosh`.
- **Key symbols/config:** `exp_over_two_inline`, `special_bound`, `exp_9`, polynomial exp approximation.
- **Dependencies:** `sv_math.h`.
- **Integration role:** scalable double cosh.
- **Risks:** Multiple constants (`ln2_hi/lo`, shift) are finely tuned; minor edits can break ulp.
- **Study notes:** Computes `exp(x)/2` directly via shift trick.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/coshf_advsimd.c`
- **Purpose:** Float AdvSIMD `coshf` using `v_expf_inline`.
- **Key symbols/config:** `special_bound`, `inf_bound`, `cosh_9`, special-case compound-angle adjustment.
- **Dependencies:** `v_expf_inline.h`, `v_math.h`.
- **Integration role:** float hyperbolic cosine vector path.
- **Risks:** Overflow routing and inf threshold alignment with expf helper.
- **Study notes:** Main formula `exp(x)/2 + exp(-x)/2`.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/coshf_sve.c`
- **Purpose:** SVE float `coshf`.
- **Key symbols/config:** `SpecialBound`, `expf_inline`, special uses `x-9` and `cosh_9`.
- **Dependencies:** `sv_math.h`, `sv_expf_inline.h`.
- **Integration role:** scalable float cosh.
- **Risks:** Comment notes subnormal handling limitation in `FEXPA` path.
- **Study notes:** Fast path intentionally uses signed `x` instead of `|x|` for register pressure.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cospi_advsimd.c`
- **Purpose:** Double AdvSIMD `cospi`.
- **Key symbols/config:** Remez sinpi polynomial, `range_val=2^63`, odd-round sign flip.
- **Dependencies:** `v_math.h`, `poly_advsimd_f64.h`, scalar fallback.
- **Integration role:** pi-periodic trig API.
- **Risks:** Large-integer range behavior and parity extraction are correctness-sensitive.
- **Study notes:** Evaluates `sinpi(0.5-|frac(x)|)` then applies parity sign.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cospi_sve.c`
- **Purpose:** SVE double `cospi`.
- **Key symbols/config:** polynomial coeffs, `range_val=2^53`, sign from rounded integer oddness.
- **Dependencies:** `sv_math.h`, `poly_sve_f64.h`.
- **Integration role:** scalable cospi.
- **Risks:** Behavior for huge |x| depends on conversion limits and range gating.
- **Study notes:** Uses round-to-int then fractional reduction path.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cospif_advsimd.c`
- **Purpose:** Float AdvSIMD `cospif`.
- **Key symbols/config:** 6-term sinpi Taylor-like poly, `range_val=2^31`.
- **Dependencies:** `v_math.h`, `poly_advsimd_f32.h`, scalar fallback.
- **Integration role:** float pi-cosine vector function.
- **Risks:** Reduced coeff depth can raise ulp in near-quarter-cycle points.
- **Study notes:** Same transformation as double cospi but float-specific bounds.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/cospif_sve.c`
- **Purpose:** SVE float `cospif`.
- **Key symbols/config:** polynomial array, odd-parity sign from rounded integer.
- **Dependencies:** `sv_math.h`, `poly_sve_f32.h`.
- **Integration role:** scalable cospif.
- **Risks:** Range clipping threshold (`2^31`) critical for parity correctness.
- **Study notes:** Clean compact path: reduce -> polynomial -> sign xor.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/erf_advsimd.c`
- **Purpose:** Double AdvSIMD `erf` using table lookup around nearest `1/128` and local series in `d=x-r`.
- **Key symbols/config:** table `__v_erf_data.tab` (`erf`,`scale`), `max=6-1/128`, polynomial terms up to `d^5`.
- **Dependencies:** `v_math.h`, external `__v_erf_data`.
- **Integration role:** vector error function implementation with bounded approximation interval.
- **Risks:** Table index saturation and sign/mask logic for NaN/inf lanes must remain exact.
- **Study notes:** This is a table+local-Taylor architecture, unlike pure polynomial trig files.

