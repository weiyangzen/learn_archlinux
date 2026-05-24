# Research: sources/base-system/glibc/sysdeps/aarch64/fpu/get-rounding-mode.h

Source group: `group-002625-05ce4000ff33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/erfcf_data.c`
- Purpose: Defines `__v_erfcf_data`, a precomputed lookup table for SVE/vector `erfcf`.
- Key symbols/config: 645 `(erfc(r), scale(r))` pairs for `r = n/64` on `[0, 10.0625]`; values are scaled by `2^47` to avoid subnormal-table loss.
- Dependencies/integration: Included via `vecmath_config.h`; consumed by vector `erfcf` kernels (`__v_erfcf_data.tab` layout must match gather logic).
- Risks/study notes: Table ordering/stride is ABI-critical for gather-index math; any regeneration must preserve exact scaling and index mapping.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/erfcf_sve.c`
- Purpose: SVE single-precision vector `erfc`.
- Key symbols/config: `data` struct (`off_idx`, `off_arr`, `max`, polynomial constants), `SignMask`, `TableScale`; function `SV_NAME_F1 (erfc)`.
- Dependencies/integration: Uses `sv_math.h` intrinsics and `__v_erfcf_data` table; follows libmvec naming/masking conventions.
- Risks/study notes: Correctness depends on bit-level index saturation, NaN/Inf path handling, and sign-folded final FMA (`2 - erfc(|x|)`).

### `sources/base-system/glibc/sysdeps/aarch64/fpu/erff_advsimd.c`
- Purpose: AdvSIMD vector `erff`.
- Key symbols/config: Rounded-grid method at step `1/128`, `lookup()` gathers `{erf, scale}`, polynomial `1 - r d - d^2/3`, hard clamp above `3.9375`.
- Dependencies/integration: `v_math.h`, `__v_erff_data`, libmvec symbol macros (`libmvec_hidden_def`, `HALF_WIDTH_ALIAS_F1`).
- Risks/study notes: Manual lane-gather + deinterleave (`vuzp`) is brittle; clamping semantics are part of error guarantees.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/erff_data.c`
- Purpose: Lookup table `__v_erff_data` for vector `erff`.
- Key symbols/config: 513 entries for `r = n/128` on `[0,4]`, storing `erf(r)` and `2/sqrt(pi)*exp(-r^2)`.
- Dependencies/integration: Shared by AdvSIMD/SVE `erff` implementations.
- Risks/study notes: Comments note low indices are effectively unreachable in normal path; structure packing/order must stay stable.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/erff_sve.c`
- Purpose: SVE vector `erf`.
- Key symbols/config: `min` small-argument threshold (`1/64 - 1/512`), `max` saturation (`3.9375`), lane-masked gather and fallback to Taylor around zero.
- Dependencies/integration: `sv_math.h`, `__v_erff_data`.
- Risks/study notes: Predicate-select behavior for small/large lanes is central; sign restoration via bit OR must preserve NaN payload behavior expectations.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp10_advsimd.c`
- Purpose: AdvSIMD double `exp10`.
- Key symbols/config: Table-based `2^(n/N)` via `__v_exp_data`, polynomial in reduced `r`, thresholds `SpecialBound`/`ScaleBound`.
- Dependencies/integration: `v_math.h`, `v_exp_special_case_inline.h`, shared exp table bits (`V_EXP_TABLE_BITS`).
- Risks/study notes: Special-path trigger is intentionally early (performance tradeoff); reduction split (`log2_10_hi/lo`) accuracy is sensitive.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp10_sve.c`
- Purpose: SVE double `exp10` using `FEXPA`.
- Key symbols/config: `shift` encoding for rounded `n`, `svexpa` scale generation, 5-term polynomial, `special_exp()` sign-fix for special path.
- Dependencies/integration: `sv_math.h`, `sv_exp_special_inline.h`.
- Risks/study notes: `FEXPA` NaN/sign behavior requires explicit correction; special-lane path is correctness-critical for overflow/underflow.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp10f_advsimd.c`
- Purpose: AdvSIMD float `exp10f`.
- Key symbols/config: Reduction with `inv_log10_2`, polynomial coefficients `c0..c4`, exponent synthesis from integer `n`.
- Dependencies/integration: `v_expf_special_inline.h`.
- Risks/study notes: Early special triggering around `~38.09` (not exact math overflow point) is intentional; rounding in `vcvtaq_s32_f32` affects ulp edge cases.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp10f_sve.c`
- Purpose: SVE float `exp10f` with fast path + special half-scaling fallback.
- Key symbols/config: `SpecialBound`, `InfBound`, `ZeroBound`; helper `sv_exp10f_inline`; `special_case()` computes `exp10(x/2)^2`.
- Dependencies/integration: `sv_math.h`.
- Risks/study notes: Subnormal handling around negative large inputs is explicitly called out as `FEXPA` limitation.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp10m1_advsimd.c`
- Purpose: AdvSIMD double `exp10m1`.
- Key symbols/config: Combines table-based scale with high-order polynomial and dedicated `scalem1` table for small `x` cancellation control.
- Dependencies/integration: `v_exp_special_case_inline.h`, `__v_exp_data`.
- Risks/study notes: Small-argument accuracy depends on exact index/sign mapping into `scalem1`; table offsets/masks are easy to break.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp10m1_sve.c`
- Purpose: SVE double `exp10m1` (`FEXPA`-based).
- Key symbols/config: `FexpaBound` small-lane table substitute (`scalem1[32]`), `special_m1()` for large/special lanes.
- Dependencies/integration: `sv_exp_special_inline.h`.
- Risks/study notes: Mixing table emulation and `FEXPA` requires exact bit-index semantics; NaN/sign restoration in special path is mandatory.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp10m1f_advsimd.c`
- Purpose: AdvSIMD float `exp10m1f`.
- Key symbols/config: Pairwise Horner (up to `c8`) with split `log10_hi/log10_lo`; result form `(scale-1)+scale*poly`.
- Dependencies/integration: `v_expf_special_inline.h`.
- Risks/study notes: `exp10m1` is cancellation-sensitive near zero; coefficient packing and lane loads are tuned and fragile.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp10m1f_sve.c`
- Purpose: SVE float `exp10m1f`.
- Key symbols/config: Lane-packed constants for `_lane` ops, `svscale_x` exponent scaling, special-lane fallback via `special_case`.
- Dependencies/integration: `sv_math.h`, `sv_expf_special_inline.h`.
- Risks/study notes: Relies on strict struct field order for vector lane loads; refactors can silently alter numerical behavior.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp2_advsimd.c`
- Purpose: AdvSIMD double `exp2`.
- Key symbols/config: Table-based `2^(n/N)` and cubic polynomial for `exp2(r)-1`; thresholds `SpecialBound`, `ScaleBound`.
- Dependencies/integration: `poly_advsimd_f64.h`, `v_exp_special_case_inline.h`.
- Risks/study notes: Special dispatch must catch overflow window before scale synthesis overflows.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp2_sve.c`
- Purpose: SVE double `exp2` using `FEXPA`.
- Key symbols/config: 5-coefficient polynomial, `special_exp()` sign reinjection, `SpecialBound`.
- Dependencies/integration: `sv_exp_special_inline.h`.
- Risks/study notes: Correctness around NaN/Inf and very large magnitudes depends on special-path gating.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp2f_advsimd.c`
- Purpose: AdvSIMD float `exp2f`.
- Key symbols/config: Integer rounding `n`, `scale` via exponent bits, polynomial in `r∈[-0.5,0.5]`, special threshold `126.5`.
- Dependencies/integration: `v_expf_special_inline.h`.
- Risks/study notes: Uses `vcvtaq_s32_f32(x)` for exponent path; subtle dependency on IEEE rounding conversion.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp2f_sve.c`
- Purpose: SVE float `exp2f` with `FEXPA`.
- Key symbols/config: Fast inline path + `special_case()` using half-argument squaring for overflow/underflow-safe handling.
- Dependencies/integration: `sv_math.h`.
- Risks/study notes: Explicit underflow bounds (`-149`) and overflow bounds (`128`) are correctness anchors.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp2m1_advsimd.c`
- Purpose: AdvSIMD double `exp2m1`.
- Key symbols/config: Polynomial + scale table; dedicated small-`x` `scalem1` table for cancellation control.
- Dependencies/integration: `v_exp_special_case_inline.h`, shared `__v_exp_data`.
- Risks/study notes: Near-zero ulp quality depends heavily on table fallback threshold (`TableBound`).

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp2m1_sve.c`
- Purpose: SVE double `exp2m1`.
- Key symbols/config: `FEXPA` scale, polynomial, small-lane `scalem1[32]` substitution, `special_m1`.
- Dependencies/integration: `sv_exp_special_inline.h`.
- Risks/study notes: Correct bit slicing (`u & 0xf` + sign bit) is essential for table index symmetry.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp2m1f_advsimd.c`
- Purpose: AdvSIMD float `exp2m1f`.
- Key symbols/config: Pairwise Horner with `log2_hi/log2_lo`; output `(scale-1)+poly*scale`.
- Dependencies/integration: `v_expf_special_inline.h`.
- Risks/study notes: Coefficients tuned for `[-0.5,0.5]`; any change in reduction convention requires full re-fit.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp2m1f_sve.c`
- Purpose: SVE float `exp2m1f`.
- Key symbols/config: `svscale_x` exponent construction; `_lane` coefficient loads; special dispatch for high-magnitude lanes.
- Dependencies/integration: `sv_expf_special_inline.h`.
- Risks/study notes: Same algorithmic structure as AdvSIMD, but predicate/lane behavior can diverge if modified incautiously.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp_advsimd.c`
- Purpose: AdvSIMD double `exp`.
- Key symbols/config: Table-reduction with `inv_ln2`, `ln2_hi/lo`, polynomial for `exp(r)-1`; overflow early bound.
- Dependencies/integration: `v_exp_special_case_inline.h`, `__v_exp_data`.
- Risks/study notes: Small decomposition error in `ln2_hi/lo` directly impacts ulp; shared special helper centralizes exceptional behavior.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/exp_sve.c`
- Purpose: SVE double `exp`, `FEXPA`-driven.
- Key symbols/config: Detailed bit-encoded shift trick (`1.5*2^46+1023`) to feed `FEXPA` index/exponent fields; polynomial through `c3`.
- Dependencies/integration: `sv_exp_special_inline.h`.
- Risks/study notes: This file is highly bit-encoding sensitive; comments explain invariant assumptions and should be preserved.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/expf_advsimd.c`
- Purpose: AdvSIMD float `expf`.
- Key symbols/config: Reduction by `ln2`, polynomial `c0..c4`, synthesized `2^n` scale, special bound around `87.69`.
- Dependencies/integration: `v_expf_special_inline.h`.
- Risks/study notes: Overflow/underflow bound intentionally conservative vs true limits; special helper handles NaN/Inf/signals.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/expf_sve.c`
- Purpose: SVE float `expf` with fast + slow/special paths.
- Key symbols/config: `expf_inline`, `expf_slow_inline`, special half-argument squaring; constants for `InfBound` and `ZeroBound`.
- Dependencies/integration: `sv_math.h`.
- Risks/study notes: Slow path deliberately adds higher-order correction only when needed to align behavior under special handling.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/expm1_advsimd.c`
- Purpose: AdvSIMD double `expm1`.
- Key symbols/config: Range reduction by ln2, high-order Taylor-like polynomial (`c1..c10`), exact `scale = 2^i` reconstruction.
- Dependencies/integration: `v_exp_special_case_inline.h`.
- Risks/study notes: `expm1` is cancellation-sensitive; polynomial assembly and `scale-1` composition are core to ulp target.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/expm1_sve.c`
- Purpose: SVE double `expm1` using `FEXPA`.
- Key symbols/config: polynomial in reduced `r`, `expm1_data[32]` lookup for better `scale-1` near zero, `special_m1`.
- Dependencies/integration: `sv_exp_special_inline.h`.
- Risks/study notes: Hybrid (`FEXPA` + lookup) path must keep index/sign conventions exact.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/expm1f_advsimd.c`
- Purpose: AdvSIMD float `expm1f`.
- Key symbols/config: reduction via `inv_ln2`, polynomial for `expm1(r)`, final `(scale-1)+poly*scale`.
- Dependencies/integration: `v_expf_special_inline.h`.
- Risks/study notes: Uses mixed lane constants and `ln2_hi/lo`; accuracy hinges on this split.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/expm1f_sve.c`
- Purpose: SVE float `expm1f`.
- Key symbols/config: lane-packed constants, reduction and polynomial with `svscale_x`, special fallback with shared helper.
- Dependencies/integration: `sv_expf_special_inline.h`.
- Risks/study notes: Struct field ordering is intentional for `svld1rq` lane layout.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fclrexcpt.c`
- Purpose: Implements `feclearexcept`.
- Key symbols/config: reads/writes FPSR via `_FPU_GETFPSR/_FPU_SETFPSR`; masks with `FE_ALL_EXCEPT`.
- Dependencies/integration: `<fenv.h>`, `<fpu_control.h>`; exported with weak/libm hidden aliases.
- Risks/study notes: Only updates register when changed, minimizing unnecessary system-register writes.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fedisblxcpt.c`
- Purpose: Implements GNU `fedisableexcept`.
- Key symbols/config: clears enable bits in FPCR using `FE_EXCEPT_SHIFT`; returns previous enabled set.
- Dependencies/integration: `fpu_control.h` FPCR access macros.
- Risks/study notes: Behavior depends on AArch64 trap-bit semantics; masking must track `FE_ALL_EXCEPT`.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/feenablxcpt.c`
- Purpose: Implements GNU `feenableexcept`.
- Key symbols/config: sets FPCR exception-enable bits, then readbacks FPCR to detect unsupported trap bits (RES0).
- Dependencies/integration: `<fenv.h>`, `<fpu_control.h>`.
- Risks/study notes: Returns `-1` when hardware ignores requested enables; portability caveat explicitly handled.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fegetenv.c`
- Purpose: Saves full FP environment.
- Key symbols/config: `__fegetenv` copies FPCR/FPSR into `fenv_t`.
- Dependencies/integration: aliasing for public `fegetenv`.
- Risks/study notes: Straight snapshot primitive used by higher-level env operations.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fegetexcept.c`
- Purpose: Returns currently enabled exception traps.
- Key symbols/config: `fegetexcept()` extracts FPCR enable field using `FE_EXCEPT_SHIFT`.
- Dependencies/integration: `fpu_control.h`.
- Risks/study notes: Reports requested FPCR bits, not necessarily whether traps are architecturally supported.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fegetmode.c`
- Purpose: Captures floating-point control mode (`femode_t`).
- Key symbols/config: `fegetmode` stores FPCR only.
- Dependencies/integration: `fenv` mode API subset.
- Risks/study notes: Does not include FPSR flags by design (mode vs full environment split).

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fegetround.c`
- Purpose: Implements `fegetround`.
- Key symbols/config: delegates to `get_rounding_mode()` helper.
- Dependencies/integration: `<get-rounding-mode.h>`.
- Risks/study notes: Thin wrapper; correctness lives in helper and FPCR mask constants.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/feholdexcpt.c`
- Purpose: Implements `feholdexcept`.
- Key symbols/config: forwards to `libc_feholdexcept_aarch64`.
- Dependencies/integration: `fenv_private.h` inline backend.
- Risks/study notes: Delegation centralizes behavior across float/double/long-double contexts.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fenv_private.h`
- Purpose: AArch64 internal fenv operations (save/restore env, set round, hold/update exceptions, RM context support).
- Key symbols/config: many `libc_fe*_*_aarch64` inlines, `_FPU_FPCR_RM_MASK`, `HAVE_RM_CTX`.
- Dependencies/integration: foundational private layer used by libm/libc numerical kernels.
- Risks/study notes: This is a high-impact header; bitmask errors or ordering bugs can affect global FP state and signal behavior.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fesetenv.c`
- Purpose: Implements `fesetenv`.
- Key symbols/config: handles explicit env structs and special sentinels `FE_DFL_ENV`/`FE_NOMASK_ENV`; preserves reserved bits.
- Dependencies/integration: FPCR/FPSR access macros; alias exports.
- Risks/study notes: Includes support-detection readback for optional trap bits; return value may encode unsupported requested features.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fesetexcept.c`
- Purpose: Sets exception status flags in FPSR without raising operations directly.
- Key symbols/config: ORs selected `FE_ALL_EXCEPT` bits into FPSR.
- Dependencies/integration: fenv API primitive.
- Risks/study notes: Silent state write only; separate from signaling behavior of `feraiseexcept`.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fesetmode.c`
- Purpose: Installs FP control mode.
- Key symbols/config: `FE_DFL_MODE` path preserves reserved bits then applies `_FPU_DEFAULT`.
- Dependencies/integration: mode API.
- Risks/study notes: Only FPCR touched; caller must use full env APIs if FPSR flags matter.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fesetround.c`
- Purpose: Implements `fesetround`.
- Key symbols/config: validates mask, uses `libc_fesetround_aarch64`.
- Dependencies/integration: private fenv helper + alias exports.
- Risks/study notes: Rejects unsupported bits early; write avoided if no change.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/feupdateenv.c`
- Purpose: Implements `feupdateenv` (restore env + merge/raise pending exceptions).
- Key symbols/config: merges old FPSR flags into target env, reapplies FPCR/FPSR, conditionally calls `__feraiseexcept`.
- Dependencies/integration: interacts with trap enable bits and sentinel envs.
- Risks/study notes: Complex control flow around optional traps; sensitive for standards compliance.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fgetexcptflg.c`
- Purpose: Implements `fegetexceptflag`.
- Key symbols/config: reads via `libc_fetestexcept_aarch64`.
- Dependencies/integration: relies on `fenv_private.h`.
- Risks/study notes: Minimal wrapper; correctness inherited from FPSR read helper.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/finite_pow.h`
- Purpose: Internal finite-`pow` building blocks (`log_inline`, `exp_inline`, special scaling paths).
- Key symbols/config: extensive constants/macros from `v_pow_log_data`/`v_pow_exp_data`; helper `special_case` for under/overflow-safe reconstruction.
- Dependencies/integration: shared by pow implementations in vector math.
- Risks/study notes: Bit-level exponent/table math is delicate; this header is core numerical infrastructure and highly regression-sensitive.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fpu_control.h`
- Purpose: AArch64 FP control/status register access + masks/constants.
- Key symbols/config: `_FPU_GETCW/_SETCW`, `_FPU_GETFPSR/_SETFPSR`, reserved/default masks, trap/rounding masks.
- Dependencies/integration: central dependency for all fenv files and low-level FP-state manipulations.
- Risks/study notes: Any constant/mask error propagates globally; GCC builtin vs asm fallback paths must stay equivalent.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fraiseexcpt.c`
- Purpose: Implements `feraiseexcept` by executing representative FP ops to raise specific exceptions.
- Key symbols/config: ordered raising logic (invalid, div0, overflow, underflow, inexact), FPSR reads to force immediate signaling.
- Dependencies/integration: low-level inline asm on scalar FP registers.
- Risks/study notes: Exception ordering semantics are explicit and standards-relevant; relies on hardware behavior of crafted operations.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/fsetexcptflg.c`
- Purpose: Implements `fesetexceptflag`.
- Key symbols/config: merges user-provided flags into FPSR for selected exception bits.
- Dependencies/integration: standard fenv interface.
- Risks/study notes: Must preserve unselected FPSR bits and avoid writing when unchanged.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/ftestexcept.c`
- Purpose: Implements `fetestexcept`.
- Key symbols/config: direct call to `libc_fetestexcept_aarch64`.
- Dependencies/integration: alias exports for public symbol.
- Risks/study notes: Thin wrapper; behavior defined by FPSR bitmasking helper.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/get-rounding-mode.h`
- Purpose: Inline helper to fetch current rounding mode from FPCR.
- Key symbols/config: `get_rounding_mode()`, `_FPU_FPCR_RM_MASK`.
- Dependencies/integration: used by `fegetround` and internal code.
- Risks/study notes: Must remain trivial and side-effect-free; mask definition in `fpu_control.h` is the single source of truth.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/hypot_advsimd.c`
- Purpose: AdvSIMD double `hypot`.
- Key symbols/config: computes `sqrt(x*x + y*y)` with special-lane detection via exponent-threshold arithmetic.
- Dependencies/integration: `v_call2_f64(hypot,...)` for special fallback.
- Risks/study notes: Threshold constants encode overflow/underflow detection heuristic; fallback ensures correct IEEE edge behavior.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/hypot_sve.c`
- Purpose: SVE double `hypot`.
- Key symbols/config: analogous threshold test and `sv_call2_f64` fallback.
- Dependencies/integration: `sv_math.h` vector predicates.
- Risks/study notes: Predicate-controlled fallback must correctly isolate special lanes.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/hypotf_advsimd.c`
- Purpose: AdvSIMD float `hypotf`.
- Key symbols/config: same structure as double variant with float thresholds and `v_call2_f32`.
- Dependencies/integration: libmvec symbol aliasing present.
- Risks/study notes: Halfword-based special detection is compact but easy to misuse if constants change.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/hypotf_sve.c`
- Purpose: SVE float `hypotf`.
- Key symbols/config: `TinyBound`/`Thres` exponent-domain special detection, fallback via `sv_call2_f32`.
- Dependencies/integration: shared SVE callout framework.
- Risks/study notes: Fast path is minimal; correctness relies on proper special mask formation.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log10_advsimd.c`
- Purpose: AdvSIMD double `log10`.
- Key symbols/config: table-driven log core (`__v_log10_data`), polynomial on `r=z/c-1`, robust special handler for subnormals/zero/neg/inf/nan.
- Dependencies/integration: `v_math.h`, log10 data table layout.
- Risks/study notes: Offset-based bit tricking and special-case recovery are intricate; index and bound constants must stay consistent.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log10_sve.c`
- Purpose: SVE double `log10`.
- Key symbols/config: `v_log10_inline` plus `special_case` that rescales subnormals (`*2^52`) then compensates with `log10_52`.
- Dependencies/integration: `__v_log10_data.table` gathers.
- Risks/study notes: Special-lane correction logic is subtle; wrong thresholding gives silent large errors on subnormals.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log10f_advsimd.c`
- Purpose: AdvSIMD float `log10f`.
- Key symbols/config: offset method (`2/3`), order-9 polynomial for `log10(1+r)`, mixed special handler using sqrt trick for subnormals.
- Dependencies/integration: `v_math.h`; public aliases enabled.
- Risks/study notes: Dual special masks (`u32` and compressed `u16`) are optimization-driven and nontrivial to maintain.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log10f_sve.c`
- Purpose: SVE float `log10f`.
- Key symbols/config: same algorithmic family as AdvSIMD; `special_case` rescales subnormals (`*2^23`) with `log10_23` correction.
- Dependencies/integration: `sv_math.h`.
- Risks/study notes: Accuracy depends on polynomial/offset parity with AdvSIMD constants; drift between variants is a maintenance risk.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log10p1_advsimd.c`
- Purpose: AdvSIMD double `log10p1`.
- Key symbols/config: reduction around sqrt(2)-centered interval, high-degree polynomial (to `c20`), correction term `c/m`, special-case map for `x<=-1`/inf/nan.
- Dependencies/integration: standalone constants, no shared generic helper.
- Risks/study notes: Newer implementation (2025+); dense coefficient path means regeneration needs disciplined tooling and exhaustive testing.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log10p1_sve.c`
- Purpose: SVE double `log10p1`.
- Key symbols/config: same polynomial family as AdvSIMD, SVE lane-packed constant loads.
- Dependencies/integration: `sv_math.h`.
- Risks/study notes: Special predicate uses combined condition (`x<=-1` or non-finite); must preserve NaN semantics.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log10p1f_advsimd.c`
- Purpose: AdvSIMD float `log10p1f`.
- Key symbols/config: exponent-manipulation scaling (`k`) into interval `[-0.25,0.5]`, polynomial to `c12`, `small_log10_2` back-scale.
- Dependencies/integration: vector integer/float bit reinterpretation paths.
- Risks/study notes: Uses bit-level exponent edits heavily; edge behavior around large `x` and `x≈-1` must be watched.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log10p1f_sve.c`
- Purpose: SVE float `log10p1f`.
- Key symbols/config: SVE analog of AdvSIMD scaling/polynomial scheme with signed-exponent mask operations.
- Dependencies/integration: `sv_math.h`.
- Risks/study notes: Signed bit-manipulation with predicates is easy to destabilize; special-case selection must preserve infinities correctly.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/log1p_advsimd.c`
- Purpose: AdvSIMD double `log1p` front-end around shared `log1p_inline`.
- Key symbols/config: `WANT_V_LOG1P_K0_SHORTCUT 0`, `V_LOG1P_CONSTANTS_TABLE`, special-case post-selection for NaN/±Inf/`x=-1`.
- Dependencies/integration: `v_log1p_inline.h`; exports alias `logp1`.
- Risks/study notes: Special-case mask includes negative-NaN handling (`OR-NOT` pattern); this wrapper’s semantics should track scalar `log1p` edge cases closely.

