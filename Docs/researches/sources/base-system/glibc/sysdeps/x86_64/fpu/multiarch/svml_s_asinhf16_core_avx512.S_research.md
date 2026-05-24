# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinhf16_core_avx512.S

Source group: `group-003247-e2addae92837`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tanh4_core_avx2.S`
- **Purpose:** AVX2 4-lane FP64 `tanh` core (`_ZGVdN4v_tanh_avx2`) using piecewise polynomial/table approximation on `|x|`, then restores sign.
- **Key symbols/config:** `_dbP`, mask offsets (`_dbSignMask`, `_dbAbsMask`, `_iExpMantMask`, `_iExpMask`, index min/max masks), large coefficient table `__svml_dtanh_data_internal`.
- **Dependencies/integration:** `sysdep.h`, vector ABI symbol naming, scalar fallback via `tanh@PLT` for special lanes (NaN/Inf/huge).
- **Risks/study notes:** Dense hand-written lane unpack/indexing logic is brittle; correctness depends on mask/index constants matching table layout; fallback loop can dominate for many exceptional lanes.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tanh8_core-avx2.S`
- **Purpose:** AVX2 wrapper symbol for 8-lane FP64 `tanh`.
- **Key symbols/config:** `#define _ZGVeN8v_tanh _ZGVeN8v_tanh_avx2_wrapper`.
- **Dependencies/integration:** Includes shared implementation `../svml_d_tanh8_core.S`; this file is glue, not algorithm.
- **Risks/study notes:** Mostly symbol-plumbing risk (wrong alias/include path).

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tanh8_core.c`
- **Purpose:** IFUNC dispatcher for `_ZGVeN8v_tanh`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN8v_tanh`, `libc_ifunc_redirected`, hidden alias under `SHARED`.
- **Dependencies/integration:** `ifunc-mathvec-avx512-skx.h` selects best backend at runtime (e.g., AVX-512 vs wrapper path).
- **Risks/study notes:** Dispatch/header mismatch can silently pick wrong implementation.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_tanh8_core_avx512.S`
- **Purpose:** AVX-512 8-lane FP64 `tanh` core (`_ZGVeN8v_tanh_skx`) using table-driven interval reduction + high-degree polynomial.
- **Key symbols/config:** Table blocks `_dC`, `_dP0.._dP17`, UISA index masks, sign/abs masks, exponent masks; lane permutes via `vpermt2pd`.
- **Dependencies/integration:** `sysdep.h`; special-lane scalar fallback via `tanh@PLT`; selected through IFUNC.
- **Risks/study notes:** Large constant set and many permute/FMA stages increase maintenance/verification burden; precision behavior tied tightly to table integrity.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acosf16_core-avx2.S`
- **Purpose:** AVX2 wrapper for 16-lane FP32 `acosf`.
- **Key symbols/config:** `#define _ZGVeN16v_acosf _ZGVeN16v_acosf_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_acosf16_core.S`.
- **Risks/study notes:** Wrapper-level symbol consistency only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acosf16_core.c`
- **Purpose:** IFUNC dispatch for `_ZGVeN16v_acosf`.
- **Key symbols/config:** `SYMBOL_NAME`, `libc_ifunc_redirected`, hidden version alias.
- **Dependencies/integration:** `ifunc-mathvec-avx512-skx.h`.
- **Risks/study notes:** Runtime selection correctness is central.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acosf16_core_avx512.S`
- **Purpose:** AVX-512 16-lane FP32 `acosf` core using split formula (`|x|<0.5` polynomial vs transformed `sqrt` path).
- **Key symbols/config:** `SgnBit`, `OneHalf`, `SmallNorm`, `sqrt_coeff_*`, `poly_coeff_*`, `Pi2H`, `PiH`.
- **Dependencies/integration:** `sysdep.h`; scalar special-lane fallback via `acosf@PLT`.
- **Risks/study notes:** Domain-edge handling (`|x|>1`, NaN, ±1) depends on mask logic; rsqrt-based path is approximation-sensitive.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acosf4_core-sse2.S`
- **Purpose:** SSE2 wrapper for 4-lane FP32 `acosf`.
- **Key symbols/config:** `#define _ZGVbN4v_acosf _ZGVbN4v_acosf_sse2`.
- **Dependencies/integration:** Includes `../svml_s_acosf4_core.S`.
- **Risks/study notes:** Pure entry-point aliasing.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acosf4_core.c`
- **Purpose:** IFUNC dispatcher for `_ZGVbN4v_acosf`.
- **Key symbols/config:** Uses `ifunc-mathvec-sse4_1.h`.
- **Dependencies/integration:** Redirect symbol + hidden alias for shared libc.
- **Risks/study notes:** Selector must align with available SSE4 implementation.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acosf4_core_sse4.S`
- **Purpose:** SSE4 4-lane FP32 `acosf` core with branchless region selection and polynomial/sqrt combination.
- **Key symbols/config:** `SgnBit`, `OneHalf`, `SmallNorm`, `MOne`, `Two`, `sqrt_coeff`, `poly_coeff`, `Pi2H`, `PiH`.
- **Dependencies/integration:** `sysdep.h`; exceptional lanes handled by scalar `acosf@PLT`.
- **Risks/study notes:** Older ISA path uses many mask idioms (`andnps`, `cmp*ps`) that are error-prone to modify.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acosf8_core-sse.S`
- **Purpose:** SSE-wrapper symbol for 8-lane FP32 `acosf`.
- **Key symbols/config:** `#define _ZGVdN8v_acosf _ZGVdN8v_acosf_sse_wrapper`.
- **Dependencies/integration:** Includes shared core `../svml_s_acosf8_core.S`.
- **Risks/study notes:** Glue-only; risks are naming/ABI mismatch.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acosf8_core.c`
- **Purpose:** IFUNC dispatch for `_ZGVdN8v_acosf`.
- **Key symbols/config:** Uses AVX2 selector header.
- **Dependencies/integration:** `ifunc-mathvec-avx2.h`; hidden symbol mapping in shared builds.
- **Risks/study notes:** Wrong selector policy could regress performance on mixed CPUs.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acosf8_core_avx2.S`
- **Purpose:** AVX2 8-lane FP32 `acosf` implementation.
- **Key symbols/config:** Same acos decomposition constants as SSE4, widened to YMM.
- **Dependencies/integration:** `sysdep.h`; scalar fallback `acosf@PLT` per flagged lane.
- **Risks/study notes:** Vector/scalar handoff loop and mask extraction (`vmovmskps`) are key correctness points.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acoshf16_core-avx2.S`
- **Purpose:** AVX2 wrapper for 16-lane FP32 `acoshf`.
- **Key symbols/config:** `_ZGVeN16v_acoshf_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_acoshf16_core.S`.
- **Risks/study notes:** Wrapper-only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acoshf16_core.c`
- **Purpose:** IFUNC dispatcher for `_ZGVeN16v_acoshf`.
- **Key symbols/config:** `ifunc-mathvec-avx512-skx.h`, hidden alias.
- **Dependencies/integration:** Runtime CPU-path binding.
- **Risks/study notes:** Dispatch correctness impacts both ISA choice and ABI symbol export.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acoshf16_core_avx512.S`
- **Purpose:** AVX-512 16-lane FP32 `acoshf` (`log(x + sqrt(x*x-1))`) with hybrid sqrt/log-table path.
- **Key symbols/config:** Log tables (`Log_tbl_H/L`), thresholds (`SmallThreshold`, `Threshold`, `LargeThreshold`), reciprocal quantization masks, polynomial coefficients.
- **Dependencies/integration:** `sysdep.h`; special-lane scalar fallback via `acoshf@PLT`.
- **Risks/study notes:** Domain constraints (`x>=1`) and huge-input fixups are subtle; table/threshold mismatches can break both accuracy and exceptions.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acoshf4_core-sse2.S`
- **Purpose:** SSE2 wrapper for 4-lane FP32 `acoshf`.
- **Key symbols/config:** `_ZGVbN4v_acoshf_sse2`.
- **Dependencies/integration:** Includes shared core file.
- **Risks/study notes:** Symbol glue only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acoshf4_core.c`
- **Purpose:** IFUNC dispatcher for `_ZGVbN4v_acoshf`.
- **Key symbols/config:** Uses `ifunc-mathvec-sse4_1.h`.
- **Dependencies/integration:** Redirect and hidden-version plumbing.
- **Risks/study notes:** Selection and versioning consistency.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acoshf4_core_sse4.S`
- **Purpose:** SSE4 4-lane FP32 `acoshf` with compensated arithmetic and log-polynomial backend.
- **Key symbols/config:** Rich constant block (`sPoly`, break/exponent masks, thresholds, `XScale`, `sLn2`).
- **Dependencies/integration:** Calls scalar `acoshf@PLT` for exceptional lanes.
- **Risks/study notes:** Complex compensation/reduction stages are fragile to edits; callout required for `x<=1`, infinities, NaNs.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acoshf8_core-sse.S`
- **Purpose:** SSE wrapper for 8-lane FP32 `acoshf`.
- **Key symbols/config:** `_ZGVdN8v_acoshf_sse_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_acoshf8_core.S`.
- **Risks/study notes:** Glue-only risk surface.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acoshf8_core.c`
- **Purpose:** IFUNC dispatcher for `_ZGVdN8v_acoshf`.
- **Key symbols/config:** AVX2 selector header.
- **Dependencies/integration:** Runtime backend selection + hidden symbol export.
- **Risks/study notes:** Mis-selection can reduce throughput or ISA compatibility.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_acoshf8_core_avx2.S`
- **Purpose:** AVX2 8-lane FP32 `acoshf` with log1p-like reduction and large-input scaling path.
- **Key symbols/config:** `sPoly`, exponent masks, `sBigThreshold`, correction coefficients `sC2/sC3`, `XScale`, `sLn2`.
- **Dependencies/integration:** Scalar `acoshf@PLT` fallback for exceptional lanes.
- **Risks/study notes:** Overflow-avoidance path (`XScale`, exponent tweak) is critical and easy to regress.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinf16_core-avx2.S`
- **Purpose:** AVX2 wrapper for 16-lane FP32 `asinf`.
- **Key symbols/config:** `_ZGVeN16v_asinf_avx2_wrapper`.
- **Dependencies/integration:** Includes shared core.
- **Risks/study notes:** Symbol wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinf16_core.c`
- **Purpose:** IFUNC dispatcher for `_ZGVeN16v_asinf`.
- **Key symbols/config:** `ifunc-mathvec-avx512-skx.h`, hidden alias.
- **Dependencies/integration:** Runtime ISA dispatch.
- **Risks/study notes:** Dispatch wiring correctness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinf16_core_avx512.S`
- **Purpose:** AVX-512 16-lane FP32 `asinf` using `|x|<0.5` polynomial and transformed sqrt branch.
- **Key symbols/config:** `AbsMask`, `OneHalf`, `SmallNorm`, `sqrt_coeff_*`, `poly_coeff_*`, `Pi2H`.
- **Dependencies/integration:** `sysdep.h`; special lanes via `asinf@PLT`.
- **Risks/study notes:** Domain guard (`|x|<=1`) and sign restoration via XOR are key to correctness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinf4_core-sse2.S`
- **Purpose:** SSE2 wrapper for 4-lane FP32 `asinf`.
- **Key symbols/config:** `_ZGVbN4v_asinf_sse2`.
- **Dependencies/integration:** Includes `../svml_s_asinf4_core.S`.
- **Risks/study notes:** Wrapper aliasing only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinf4_core.c`
- **Purpose:** IFUNC dispatcher for `_ZGVbN4v_asinf`.
- **Key symbols/config:** SSE4.1 selector header.
- **Dependencies/integration:** Redirect + hidden symbol version.
- **Risks/study notes:** Wrong selector can break expected minimum ISA pathing.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinf4_core_sse4.S`
- **Purpose:** SSE4 4-lane FP32 `asinf` implementation with branchless select between direct polynomial and transformed branch.
- **Key symbols/config:** `AbsMask`, `sqrt_coeff`, `poly_coeff`, `Pi2H`; sign restored with XOR.
- **Dependencies/integration:** Scalar `asinf@PLT` for exceptional inputs.
- **Risks/study notes:** Heavy dependence on compare-mask semantics and cancellation-sensitive sqrt correction.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinf8_core-sse.S`
- **Purpose:** SSE wrapper for 8-lane FP32 `asinf`.
- **Key symbols/config:** `_ZGVdN8v_asinf_sse_wrapper`.
- **Dependencies/integration:** Includes shared core source.
- **Risks/study notes:** Entry-point mapping only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinf8_core.c`
- **Purpose:** IFUNC dispatcher for `_ZGVdN8v_asinf`.
- **Key symbols/config:** `ifunc-mathvec-avx2.h`.
- **Dependencies/integration:** Runtime selection and hidden aliasing.
- **Risks/study notes:** Dispatch-policy correctness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinf8_core_avx2.S`
- **Purpose:** AVX2 8-lane FP32 `asinf`.
- **Key symbols/config:** Same asin constants/structure as SSE4/AVX-512 variants, vectorized for YMM.
- **Dependencies/integration:** Scalar fallback `asinf@PLT` for out-of-domain/special lanes.
- **Risks/study notes:** Accuracy hinges on polynomial coefficients and rsqrt correction quality near branch boundary.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinhf16_core-avx2.S`
- **Purpose:** AVX2 wrapper for 16-lane FP32 `asinhf`.
- **Key symbols/config:** `_ZGVeN16v_asinhf_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_asinhf16_core.S`.
- **Risks/study notes:** Wrapper-only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinhf16_core.c`
- **Purpose:** IFUNC dispatcher for `_ZGVeN16v_asinhf`.
- **Key symbols/config:** AVX-512 SKX selector header.
- **Dependencies/integration:** Redirect/hidden symbol infrastructure.
- **Risks/study notes:** Runtime dispatch wiring.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinhf16_core_avx512.S`
- **Purpose:** AVX-512 16-lane FP32 `asinhf` (`log(x + sqrt(x*x+1))`) with log-table reduction and sign reapplication.
- **Key symbols/config:** `AbsMask`, log tables, small/large thresholds, reciprocal rounding masks, poly coeffs, `L2H/L2L`.
- **Dependencies/integration:** Scalar fallback via `asinhf@PLT`; `sysdep.h`.
- **Risks/study notes:** Multiple fixup regimes (tiny/large) make edge behavior complex; sign handling must preserve `±0`.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinhf4_core-sse2.S`
- **Purpose:** SSE2 wrapper for 4-lane FP32 `asinhf`.
- **Key symbols/config:** `_ZGVbN4v_asinhf_sse2`.
- **Dependencies/integration:** Includes shared core.
- **Risks/study notes:** Symbol-level only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinhf4_core.c`
- **Purpose:** IFUNC dispatcher for `_ZGVbN4v_asinhf`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`.
- **Dependencies/integration:** Runtime dispatch and hidden alias.
- **Risks/study notes:** Must match actual installed SSE4 backend symbol.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinhf4_core_sse4.S`
- **Purpose:** SSE4 4-lane FP32 `asinhf` core with compensated `sqrt(1+x^2)` and log-polynomial reconstruction.
- **Key symbols/config:** Extensive constants (`SgnMask`, `sPoly`, `sLittleThreshold`, `sTopMask11/sTopMask8`, `XScale`, `sLn2`).
- **Dependencies/integration:** Scalar fallback `asinhf@PLT` for NaN/Inf and other flagged lanes.
- **Risks/study notes:** Most mathematically intricate path in this batch; many compensated-sum steps are precision-critical.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinhf8_core-sse.S`
- **Purpose:** SSE wrapper for 8-lane FP32 `asinhf`.
- **Key symbols/config:** `_ZGVdN8v_asinhf_sse_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_asinhf8_core.S`.
- **Risks/study notes:** Wrapper alias only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinhf8_core.c`
- **Purpose:** IFUNC dispatcher for `_ZGVdN8v_asinhf`.
- **Key symbols/config:** AVX2 selector include.
- **Dependencies/integration:** `libc_ifunc_redirected` + hidden alias.
- **Risks/study notes:** Dispatch regression risk if selector logic changes.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_asinhf8_core_avx2.S`
- **Purpose:** AVX2 8-lane FP32 `asinhf` implementation; FMA-enabled variant avoids some split-X complexity.
- **Key symbols/config:** `SgnMask`, `sPoly`, threshold constants, `sTopMask8`, `XScale`, `sLn2`, sign reapply mask.
- **Dependencies/integration:** Scalar special-lane fallback `asinhf@PLT`.
- **Risks/study notes:** Mixed tiny-input and huge-input correction paths are sensitive; must preserve odd symmetry and IEEE special cases.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atan2f16_core-avx2.S`
- **Purpose:** AVX2 wrapper for 16-lane FP32 `atan2f` (2-argument vector ABI).
- **Key symbols/config:** `_ZGVeN16vv_atan2f_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_atan2f16_core.S`.
- **Risks/study notes:** Two-argument vector symbol naming (`vv`) must stay aligned with ABI expectations.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atan2f16_core.c`
- **Purpose:** IFUNC dispatcher for `_ZGVeN16vv_atan2f`.
- **Key symbols/config:** AVX-512 SKX IFUNC selector + hidden version alias.
- **Dependencies/integration:** Runtime binding between AVX-512 and wrapper/backend variants.
- **Risks/study notes:** Incorrect redirection here affects all vector `atan2f` call sites due central symbol dispatch.

