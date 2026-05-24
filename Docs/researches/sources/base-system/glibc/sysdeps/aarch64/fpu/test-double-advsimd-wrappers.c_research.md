# Research: sources/base-system/glibc/sysdeps/aarch64/fpu/test-double-advsimd-wrappers.c

Source group: `group-002627-e1ce14c59a56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/tanh_advsimd.c`
- **Purpose:** AdvSIMD `float64x2` implementation of vector `tanh`, using `tanh(x)=(e^{2x}-1)/(e^{2x}+1)`.
- **Key symbols/config:** `data` polynomial/argument-reduction constants; `special_bound` (~18.8); `e2xm1_inline`; `special_case`; exported `V_NAME_D1(tanh)`.
- **Dependencies:** `v_math.h` intrinsics/macros (`VPCS_ATTR`, `v_any_u64`, `ptr_barrier`, lane FMA helpers).
- **Integration role:** Fast-path SIMD core plus lane-wise mask fallback for large magnitudes; part of libmvec AArch64 AdvSIMD ABI symbol set.
- **Risks/study notes:** Accuracy target ~2.7 ULP; bit-level exponent synthesis and `scale-1` subtraction can be sensitive; special handling avoids overflow and forces correctly signed `±1`.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/tanh_sve.c`
- **Purpose:** SVE `float64` vector `tanh` using modified FEXPA-based `e^{2x}-1`.
- **Key symbols/config:** `data` includes Remez coeffs, `fexpa_bound`, `large_bound`, `e2xm1_data` lookup table for `scale-1`; `e2xm1_inline`; `SV_NAME_D1(tanh)`.
- **Dependencies:** `sv_math.h`, SVE intrinsics (`svexpa`, predication, gather lookup).
- **Integration role:** Scalable-vector counterpart of AdvSIMD `tanh`, preserving sign after computing on `|x|`.
- **Risks/study notes:** Uses hybrid `scale-1` path to reduce cancellation near 1; branchless predicated selection is correctness-critical; documented max error ~2.79+0.5 ULP.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/tanhf_advsimd.c`
- **Purpose:** AdvSIMD `float32x4` vector `tanhf`.
- **Key symbols/config:** `data` with fpminimax coeffs and `special_bound` (~9.01); `e2xm1f_inline`; `special_case`; `V_NAME_F1(tanh)` plus `libmvec_hidden_def` and `HALF_WIDTH_ALIAS_F1`.
- **Dependencies:** `v_math.h`.
- **Integration role:** Single-precision fast SIMD tanh for `_ZGVnN4v_tanhf` and 2-lane alias.
- **Risks/study notes:** Special mask avoids expm1 overflow; sign-bit composition for `±1` must stay exact; max error ~2.08+0.5 ULP.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/tanhf_sve.c`
- **Purpose:** SVE `float32` vector `tanhf`.
- **Key symbols/config:** `SpecialBound`; packed lane constants (`c2,c4,ln2_hi,ln2_lo`) for `svmla/svmls_lane`; `e2xm1f_inline`; `special_case`; `SV_NAME_F1(tanh)`.
- **Dependencies:** `sv_math.h` and predication APIs.
- **Integration role:** Scalable-width single-precision tanhf implementation.
- **Risks/study notes:** Data-layout dependency for lane loads is explicit; special-path sign restore must match lane masks; max error ~2.06+0.5 ULP.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/tanpi_advsimd.c`
- **Purpose:** AdvSIMD `float64x2` vector `tanpi(x)=tan(πx)`.
- **Key symbols/config:** `tanpi_data` order-14 polynomial coeffs; range reduction via nearest integer and `flip` around `|r|>0.25`; reciprocal branch for cotangent identity.
- **Dependencies:** `v_math.h`.
- **Integration role:** Vector trigpi kernel for `_ZGVnN2v_tanpi`.
- **Risks/study notes:** Behavior near half-integers is numerically stiff; `inf -> nan` propagation relies on subtraction semantics; max error ~3.06 ULP.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/tanpi_sve.c`
- **Purpose:** SVE double-precision `tanpi`.
- **Key symbols/config:** Same polynomial/range-fold strategy as AdvSIMD, expressed with SVE predication and lane ops.
- **Dependencies:** `sv_math.h`.
- **Integration role:** Scalable-vector sibling of AdvSIMD tanpi with ABI symbol `_ZGVsMxv_tanpi`.
- **Risks/study notes:** Reciprocal path under `flip` and sign recombination must preserve odd symmetry; same stated ~3.06 ULP envelope.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/tanpif_advsimd.c`
- **Purpose:** AdvSIMD `float32x4` vector `tanpif`.
- **Key symbols/config:** `tanpif_data` order-7 polynomial; `flip` for reduced interval and reciprocal transform; sign reconstruction from `(x-n)` and `|x-n|`.
- **Dependencies:** `v_math.h`.
- **Integration role:** Single-precision trigpi vector routine with hidden def and half-width alias.
- **Risks/study notes:** Float polynomial has tighter dynamic-range limits near poles; max error ~3.34 ULP.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/tanpif_sve.c`
- **Purpose:** SVE single-precision `tanpif`.
- **Key symbols/config:** Same order-7 pairwise Horner using SVE lane FMAs; predicated `flip`/reciprocal.
- **Dependencies:** `sv_math.h`.
- **Integration role:** Scalable single-precision trigpi kernel.
- **Risks/study notes:** Correct mask-based lane select is key near singular regions; same reported ~3.34 ULP.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/test-double-advsimd-wrappers.c`
- **Purpose:** Generates scalar wrappers for double AdvSIMD vector entry points for testing.
- **Key symbols/config:** `VPCS_VECTOR_WRAPPER`/`_ff` invocations for many functions including `tanh`, `tanpi`.
- **Dependencies:** `<arm_neon.h>`, `test-double-advsimd.h`, `test-vpcs-vector-wrapper.h`.
- **Integration role:** Bridges scalar test harness to vector ABI symbols.
- **Risks/study notes:** Wrapper list must stay in sync with exported vector symbols.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/test-double-advsimd.h`
- **Purpose:** Test config header for double AdvSIMD suite.
- **Key symbols/config:** `VEC_SUFF _advsimd`, `VEC_LEN 2`; includes shared test macros.
- **Dependencies:** `test-double.h`, `test-math-vector.h`, `test-vpcs-vector-wrapper.h`.
- **Integration role:** Parameterizes generic test templates for 2-lane double vectors.
- **Risks/study notes:** Wrong `VEC_LEN`/suffix breaks wrapper/test consistency.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/test-double-sve-wrappers.c`
- **Purpose:** Scalar wrappers for double SVE vector functions (predicated).
- **Key symbols/config:** `SVE_VECTOR_WRAPPER` macros duplicate scalar into vector with `svptrue_b64()`, return `svlastb_f64`.
- **Dependencies:** `<arm_sve.h>`, `test-double-sve.h`.
- **Integration role:** Enables scalar-style validation of SVE math symbols.
- **Risks/study notes:** Uses full-true predicate; only last lane is observed but all lanes are identical by construction.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/test-double-sve.h`
- **Purpose:** Test config for double SVE suite.
- **Key symbols/config:** `REQUIRE_SVE`, `VEC_LEN svcntd()`, `VEC_TYPE svfloat64_t`.
- **Dependencies:** `test-double.h`, `test-math-vector.h`.
- **Integration role:** Declares runtime vector length for scalable tests.
- **Risks/study notes:** Tests require SVE-capable runtime.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/test-float-advsimd-wrappers.c`
- **Purpose:** Scalar wrappers for single-precision AdvSIMD vector math symbols.
- **Key symbols/config:** `VPCS_VECTOR_WRAPPER`/`_ff` list includes `tanhf`, `tanpif`.
- **Dependencies:** `<arm_neon.h>`, `test-float-advsimd.h`.
- **Integration role:** Connects scalar test driver to `_ZGVnN4v_*f` functions.
- **Risks/study notes:** Symbol naming must match mangled vector ABI names exactly.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/test-float-advsimd.h`
- **Purpose:** Test config for float AdvSIMD.
- **Key symbols/config:** `VEC_SUFF _advsimd`, `VEC_LEN 4`.
- **Dependencies:** `test-float.h`, `test-math-vector.h`, `test-vpcs-vector-wrapper.h`.
- **Integration role:** Configures generic test macros for 4-lane float vectors.
- **Risks/study notes:** Header comment typo (“singlex-precision”) is cosmetic.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/test-float-sve-wrappers.c`
- **Purpose:** Scalar wrappers for float SVE vector functions.
- **Key symbols/config:** `SVE_VECTOR_WRAPPER` macros use `svdup_n_f32`, `svptrue_b32`, `svlastb_f32`.
- **Dependencies:** `<arm_sve.h>`, `test-float-sve.h`.
- **Integration role:** Allows scalar harness reuse for SVE float math.
- **Risks/study notes:** Predication model differs from AdvSIMD wrapper model; must keep signatures aligned.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/test-float-sve.h`
- **Purpose:** Test config for float SVE suite.
- **Key symbols/config:** `REQUIRE_SVE`, `VEC_LEN svcntw()`, `VEC_TYPE svfloat32_t`.
- **Dependencies:** `test-float.h`, `test-math-vector.h`.
- **Integration role:** Sets scalable-width test parameters.
- **Risks/study notes:** Runtime vector length affects test iteration assumptions.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/test-vpcs-vector-wrapper.h`
- **Purpose:** Generic scalar wrapper macros for AdvSIMD VPCS symbols.
- **Key symbols/config:** `VPCS_VECTOR_WRAPPER` and `_ff`; declares extern vector functions with `aarch64_vector_pcs`.
- **Dependencies:** Requires `VEC_TYPE`, `FLOAT`, `VEC_LEN`, `INIT_VEC_LOOP`, `TEST_VEC_LOOP` from included test framework.
- **Integration role:** Core wrapper generator used by AdvSIMD wrapper C files.
- **Risks/study notes:** ABI attribute is mandatory; missing it can call wrong convention.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_exp_data.c`
- **Purpose:** Shared table `__v_exp_data` for double vector `exp/exp2` scale values.
- **Key symbols/config:** 128-entry `uint64_t` table (`V_EXP_TABLE_BITS=7`) of bit patterns for exponential reconstruction.
- **Dependencies:** `vecmath_config.h` extern contract.
- **Integration role:** Data-only object consumed by exp-family kernels.
- **Risks/study notes:** Table integrity/order must match index derivation math exactly.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_exp_special_case_inline.h`
- **Purpose:** Inline helper for AdvSIMD double exp special overflow/underflow handling.
- **Key symbols/config:** `V_EXP_SPECIAL_DATA` biases/offsets; `exp_special()` splits `2^n` into factors (`s1*s2`) and selects overflow result.
- **Dependencies:** `v_math.h`.
- **Integration role:** Reusable special-case path for exp-like routines.
- **Risks/study notes:** Bit-manipulation constants are architecture/format-sensitive; wrong thresholds can mis-handle subnormals/overflow.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_exp_tail_data.c`
- **Purpose:** High-resolution table `__v_exp_tail_data` for exp-with-tail computations.
- **Key symbols/config:** 256-entry table (`V_EXP_TAIL_TABLE_BITS=8`) for `2^(j/N)`.
- **Dependencies:** `vecmath_config.h`.
- **Integration role:** Supports higher-precision exp decomposition paths.
- **Risks/study notes:** Must stay coherent with algorithms assuming `N=256`.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_expf_inline.h`
- **Purpose:** Inline core for single-precision AdvSIMD `expf` without special-case handling.
- **Key symbols/config:** `struct v_expf_data`, `V_EXPF_DATA` constants; `v_expf_inline()` does abs-based reduction, exponent synthesis, order-4 Estrin-like poly.
- **Dependencies:** `v_math.h`.
- **Integration role:** Building block reused by functions depending on expf behavior.
- **Risks/study notes:** Caller must handle NaN/Inf/overflow; helper explicitly strips special-case logic.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_expf_special_inline.h`
- **Purpose:** Special-case helper for AdvSIMD `expf` overflow/underflow edges.
- **Key symbols/config:** `V_EXPF_SPECIAL_DATA`; `expf_special()` computes split scale and selects among normal/special/subnormal-safe paths.
- **Dependencies:** `v_math.h`.
- **Integration role:** Complements `v_expf_inline` in full expf implementations.
- **Risks/study notes:** `cmp1/cmp2` logic and subnormal rounding path (`r0`) are easy regression points.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_expm1_inline.h`
- **Purpose:** Inline AdvSIMD double `expm1` core.
- **Key symbols/config:** `v_expm1_data`, `V_EXPM1_DATA`; `expm1_inline()` uses ln2 reduction, degree-10-ish pairwise polynomial assembly, exact power-of-two scaling.
- **Dependencies:** `v_math.h`.
- **Integration role:** Reusable primitive used directly and by tanh-style kernels.
- **Risks/study notes:** `t-1` cancellation and exponent-bit construction can amplify edge errors if constants/layout drift.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_expm1f_inline.h`
- **Purpose:** Inline AdvSIMD float `expm1f` core.
- **Key symbols/config:** `v_expm1f_data`, `V_EXPM1F_DATA`; range reduction to `[-ln2/2, ln2/2]`, polynomial, exponent synthesis from integer `i`.
- **Dependencies:** `v_math.h`.
- **Integration role:** Shared helper for float expm1-dependent vector routines.
- **Risks/study notes:** Caller is responsible for special inputs and overflow lane policy.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_log10_data.c`
- **Purpose:** Coefficients and 128-entry lookup table for vector double `log10`.
- **Key symbols/config:** `__v_log10_data` with `poly`, `invln10`, `log10_2`, and `table[i]={invc,log10c}`.
- **Dependencies:** `vecmath_config.h`.
- **Integration role:** Data backbone for log10 kernels and possibly log10-derived functions.
- **Risks/study notes:** Comments note `invc` optimized for `log(c)` not `log10(c)`; this is a known approximation tradeoff.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_log1p_inline.h`
- **Purpose:** Inline AdvSIMD double `log1p` helper for dependent routines.
- **Key symbols/config:** `v_log1p_data`, `V_LOG1P_CONSTANTS_TABLE`; `eval_poly`; `log1p_inline`; compile-time flag `WANT_V_LOG1P_K0_SHORTCUT`.
- **Dependencies:** `v_math.h`.
- **Integration role:** Shared kernel with optional near-zero shortcut behavior controlled by includer.
- **Risks/study notes:** Caller must define shortcut macro explicitly (hard error otherwise); no special-case handling inside.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_log1pf_inline.h`
- **Purpose:** Inline AdvSIMD float `log1pf` helper.
- **Key symbols/config:** `v_log1pf_data`, `V_LOG1PF_CONSTANTS_TABLE`; exponent-manipulation scaling trick (`s=4*k*ln2`) and polynomial `eval_poly`.
- **Dependencies:** `v_math.h`, `poly_advsimd_f32.h`.
- **Integration role:** Reusable fast core for float log1p-dependent functions.
- **Risks/study notes:** Bit-level exponent arithmetic assumes IEEE-754 binary32 layout; caller must handle special values separately.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_log2_data.c`
- **Purpose:** Coefficients/table for double vector `log2`.
- **Key symbols/config:** `__v_log2_data` with 5-term poly, `invln2`, 128-entry `{invc,log2c}` table.
- **Dependencies:** `vecmath_config.h` (`V_LOG2_TABLE_BITS`).
- **Integration role:** Shared data object for log2 kernels and log2-based transforms.
- **Risks/study notes:** Table derived from log tables by scaling; coherence with index/range partitioning is critical.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_log_data.c`
- **Purpose:** Base coefficients/table for double vector natural `log`.
- **Key symbols/config:** `__v_log_data` 5-term poly, `ln2`, 128-entry `{invc,logc}`.
- **Dependencies:** `vecmath_config.h`.
- **Integration role:** Foundational dataset reused by log and log-derived routines.
- **Risks/study notes:** Near-1 cancellation mitigation is baked into table generation choices; changing table generation affects many dependents.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_math.h`
- **Purpose:** Core AdvSIMD vector-math utility header and ABI naming helpers.
- **Key symbols/config:** `VPCS_ATTR`; symbol-name macros (`V_NAME_*`); half-width alias macros; literal constructors (`V2/V4/V8`); helpers (`v_any_*`, `v_call_*`, lookup helpers).
- **Dependencies:** `<arm_neon.h>`, `vecmath_config.h`, `advsimd_f32_protos.h`.
- **Integration role:** Central glue used by most AdvSIMD vector kernels.
- **Risks/study notes:** Assumes compare masks are all-0/all-1 in reduction helpers; ABI naming/macros must match exported symbols.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_pow_exp_data.c`
- **Purpose:** Shared exp-side data for vector `exp/exp2/pow`.
- **Key symbols/config:** `__v_pow_exp_data` includes exp polynomial, `n_over_ln2`, split `ln2/N`, rounding `shift`, and 256-entry `sbits`.
- **Dependencies:** `vecmath_config.h` (`V_POW_EXP_TABLE_BITS=8`).
- **Integration role:** Common constants for pow exponential reconstruction paths (AdvSIMD/SVE users).
- **Risks/study notes:** Extremely sensitive coupling between table index math and stored bit patterns.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_pow_inline.h`
- **Purpose:** AdvSIMD double `pow` inline implementation (`v_pow_inline`) plus internal log/exp helpers.
- **Key symbols/config:** local `data`; `v_log_inline`; `v_exp_inline`; `exp_special_case` (scalar fallback via `exp_inline`); uses `__v_pow_log_data` and `SBits`.
- **Dependencies:** `finite_pow.h`, `vecmath_config.h` extern datasets, `v_math` intrinsics.
- **Integration role:** Core compute path for positive-normalized vector pow in libmvec.
- **Risks/study notes:** Mixed vector/scalar fallback on extreme `x`; comments acknowledge differences vs scalar AOR pow (double-rounding/tail differences).

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_pow_log_data.c`
- **Purpose:** Log-part tables/coeffs for pow algorithm.
- **Key symbols/config:** `__v_pow_log_data` includes 7-coeff poly, `ln2_hi/lo`, and arrays `invc`, `logc`, `logctail`.
- **Dependencies:** `vecmath_config.h` (`V_POW_LOG_TABLE_BITS=7`).
- **Integration role:** Supplies accurate `log(x)` decomposition for pow implementations.
- **Risks/study notes:** Design ensures `z/c-1` exactness and reduced cancellation near 1; tail precision assumptions are important for final pow accuracy.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_powf_data.c`
- **Purpose:** Data object for single-precision vector `powf` internals (especially SVE paths).
- **Key symbols/config:** `__v_powf_data` arrays `invc`, `logc`, `scale` (32 entries each).
- **Dependencies:** `vecmath_config.h` (`V_POWF_*_TABLE_BITS=5`).
- **Integration role:** Shared compact lookup tables for log2/exp2 decomposition in powf.
- **Risks/study notes:** Table size/perf/accuracy tradeoff is fixed by 5-bit indexing.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_powf_inline.h`
- **Purpose:** AdvSIMD float `powf` helper layer built on `v_powrf_inline.h`.
- **Key symbols/config:** `exp2_core_with_sbias`, `powf_core`, `v_powf_core`; sign-bias handling for negative bases; underflow/overflow lane clamping.
- **Dependencies:** includes `v_powrf_inline.h`, uses `MantissaMask`, table bits, and common data struct.
- **Integration role:** Implements full powf semantics on top of powr-like core and sign logic.
- **Risks/study notes:** Correct sign-bias propagation and overflow masks are critical; conversion between float and double lanes is a precision/throughput compromise.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/v_powrf_inline.h`
- **Purpose:** AdvSIMD float `powr` (positive-base model) helper implementation and shared powf data struct.
- **Key symbols/config:** static `data` with log2/exp2 tables/polys and bounds; helpers `v_zeroinfnan`, `ylogx_core`, lookup helpers, `exp2_core`, `powrf_core`, `v_powrf_core`.
- **Dependencies:** `powf_common.h`, `vecmath_config.h`, NEON intrinsics.
- **Integration role:** Reusable numeric core for powr and as substrate for powf.
- **Risks/study notes:** Special-value detection is separate from core path; arithmetic-shift/index logic depends on exact IEEE layout and table-bit constants.

### `sources/base-system/glibc/sysdeps/aarch64/fpu/vecmath_config.h`
- **Purpose:** Central config/ABI contract header for AArch64 vector math data and table sizes.
- **Key symbols/config:** `ptr_barrier`; table-bit macros (`V_LOG_TABLE_BITS`, `V_EXP_*`, `V_POW_*`, etc.); extern declarations for all shared data structs/tables.
- **Dependencies:** `math_private.h`.
- **Integration role:** Single source of truth linking data objects (`v_*_data.c`) and kernels/inline helpers.
- **Risks/study notes:** Any macro/table-size change requires synchronized regeneration of data arrays and all index logic across kernels.

