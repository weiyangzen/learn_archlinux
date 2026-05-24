# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sincosf16_core_avx512.S

Source group: `group-003250-86dac80d5497`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_hypotf4_core_sse4.S`
- **Purpose:** SSE4 4-lane `hypotf` core (`_ZGVbN4vv_hypotf_sse4`), computing `sqrt(x*x+y*y)` via `rsqrtps` + two Newton-Raphson refinements.
- **Key symbols/config:** `_sHalf`, `_LowBoundary`, `_HighBoundary`, local table `__svml_shypot_data_internal`; range mask via `pcmpgtd`/`movmskps`.
- **Dependencies/integration:** Uses `hypotf@PLT` scalar fallback per flagged lane; SVML ABI entry/exit and special-value loop.
- **Risks/study notes:** “legacy algorithm” comments mention multiprecision branch, but this file is LA-style native-precision path with scalar callouts for hard cases.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_hypotf8_core-sse.S`
- **Purpose:** Thin wrapper selecting SSE symbol name for 8-lane hypotf.
- **Key symbols/config:** `#define _ZGVdN8vv_hypotf _ZGVdN8vv_hypotf_sse_wrapper`.
- **Dependencies/integration:** Includes shared body `../svml_s_hypotf8_core.S`.
- **Risks/study notes:** Logic lives in included file; this unit mainly controls symbol aliasing/build variant.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_hypotf8_core.c`
- **Purpose:** IFUNC dispatcher for vector `hypotf` width-8 symbol.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN8vv_hypotf`, `ifunc-mathvec-avx2.h`, `libc_ifunc_redirected`.
- **Dependencies/integration:** Runtime CPU feature selection between implementations.
- **Risks/study notes:** Shared-library hidden alias wiring is critical for internal calls.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_hypotf8_core_avx2.S`
- **Purpose:** AVX2 8-lane `hypotf` core (`_ZGVdN8vv_hypotf_avx2`) using `vrsqrtps` + NR refinement.
- **Key symbols/config:** Data table `__svml_shypot_data_internal`, boundary masks, FMA-heavy sequence.
- **Dependencies/integration:** Scalar per-lane fallback to `hypotf@PLT` on range/special mask; `vzeroupper` before scalar call path.
- **Risks/study notes:** Accuracy/behavior for underflow/overflow/infinities intentionally delegated to scalar fallback for flagged lanes.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log10f16_core-avx2.S`
- **Purpose:** Wrapper mapping 16-lane `log10f` symbol to AVX2 wrapper name.
- **Key symbols/config:** `_ZGVeN16v_log10f -> _ZGVeN16v_log10f_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_log10f16_core.S`.
- **Risks/study notes:** No math logic here; naming glue only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log10f16_core.c`
- **Purpose:** IFUNC selection for 16-lane `log10f`.
- **Key symbols/config:** `ifunc-mathvec-avx512-skx.h`, hidden alias in `SHARED`.
- **Dependencies/integration:** Redirect symbol to best CPU implementation.
- **Risks/study notes:** Correct selector mapping matters for SKX vs fallback performance.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log10f16_core_avx512.S`
- **Purpose:** AVX-512 SKX 16-lane `log10f` implementation.
- **Key symbols/config:** Uses `vgetmantps/vgetexpps`, table-indexed coeff sets (`coeff1..4`), `L2` constant; `vfpclassps $94` for `x<=0`/special handling.
- **Dependencies/integration:** Scalar fallback `log10f@PLT` for masked lanes.
- **Risks/study notes:** Table-driven polynomial + exponent decomposition is sensitive to table integrity and mask classification.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log10f4_core-sse2.S`
- **Purpose:** SSE2 wrapper for 4-lane `log10f`.
- **Key symbols/config:** `_ZGVbN4v_log10f _ZGVbN4v_log10f_sse2`.
- **Dependencies/integration:** Includes common `../svml_s_log10f4_core.S`.
- **Risks/study notes:** Variant-selection shim only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log10f4_core.c`
- **Purpose:** IFUNC dispatcher for width-4 `log10f`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`.
- **Dependencies/integration:** Runtime routing to SSE4.1-capable implementation.
- **Risks/study notes:** Hidden versioning/redirect macros are linkage-critical.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log10f4_core_sse4.S`
- **Purpose:** SSE4 4-lane `log10f` core with exponent/mantissa reduction and polynomial.
- **Key symbols/config:** `MinNorm/MaxNorm`, `iBrkValue`, `iOffExpoMask`, split `L2H/L2L`, `sPoly` coeff block.
- **Dependencies/integration:** Builds range mask via comparisons; special lanes call scalar `log10f@PLT`.
- **Risks/study notes:** Subnormal/NaN/Inf handling is intentionally diverted; correctness depends on boundary constants.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log10f8_core-sse.S`
- **Purpose:** SSE wrapper naming for 8-lane `log10f`.
- **Key symbols/config:** `_ZGVdN8v_log10f _ZGVdN8v_log10f_sse_wrapper`.
- **Dependencies/integration:** Includes shared `../svml_s_log10f8_core.S`.
- **Risks/study notes:** Symbol glue only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log10f8_core.c`
- **Purpose:** IFUNC dispatcher for width-8 `log10f`.
- **Key symbols/config:** `ifunc-mathvec-avx2.h`.
- **Dependencies/integration:** Chooses AVX2/SSE-family targets.
- **Risks/study notes:** Dispatch correctness affects both speed and ABI path.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log10f8_core_avx2.S`
- **Purpose:** AVX2 8-lane `log10f` core using mantissa reduction + FMA polynomial.
- **Key symbols/config:** `MinNorm/MaxNorm`, `iBrkValue`, `iOffExpoMask`, `L2H/L2L`, 9-coefficient `sPoly`.
- **Dependencies/integration:** `vmovmskps` mask triggers per-lane scalar `log10f@PLT`.
- **Risks/study notes:** Mixed integer/FP bit manipulations are fragile to constant mismatch.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log1pf16_core-avx2.S`
- **Purpose:** Wrapper for 16-lane `log1pf` AVX2 symbol naming.
- **Key symbols/config:** `_ZGVeN16v_log1pf _ZGVeN16v_log1pf_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_log1pf16_core.S`.
- **Risks/study notes:** Build-time alias only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log1pf16_core.c`
- **Purpose:** IFUNC dispatch for 16-lane `log1pf`.
- **Key symbols/config:** `ifunc-mathvec-avx512-skx.h`.
- **Dependencies/integration:** Redirect with hidden alias for shared builds.
- **Risks/study notes:** Same standard multiarch dispatch pattern.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log1pf16_core_avx512.S`
- **Purpose:** AVX-512 SKX 16-lane `log1pf` core; computes `1+x` high/low parts then polynomial.
- **Key symbols/config:** `SgnMask`, `sOne`, `sPoly_1..8`, `iHiDelta/iLoRange/iBrkValue`, `sLn2`.
- **Dependencies/integration:** Masked special lanes call scalar `log1pf@PLT`.
- **Risks/study notes:** Domain edge near `x=-1`, denormals, and sign propagation are primary correctness hotspots.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log1pf4_core-sse2.S`
- **Purpose:** SSE2 wrapper for 4-lane `log1pf`.
- **Key symbols/config:** `_ZGVbN4v_log1pf _ZGVbN4v_log1pf_sse2`.
- **Dependencies/integration:** Includes shared `../svml_s_log1pf4_core.S`.
- **Risks/study notes:** No compute logic here.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log1pf4_core.c`
- **Purpose:** IFUNC dispatcher for width-4 `log1pf`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`.
- **Dependencies/integration:** Runtime dispatch + hidden alias.
- **Risks/study notes:** Standard selector glue.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log1pf4_core_sse4.S`
- **Purpose:** SSE4 4-lane `log1pf` core using `1+x` compensation and polynomial.
- **Key symbols/config:** `SgnMask`, `sOne`, `sPoly`, `iHiDelta/iLoRange/iBrkValue/iOffExpoMask`, `sLn2`.
- **Dependencies/integration:** Range mask via integer compares; scalar `log1pf@PLT` for exceptions.
- **Risks/study notes:** Correct branch for tiny/near-`-1` inputs is key; sign-mask merging is nontrivial.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log1pf8_core-sse.S`
- **Purpose:** SSE wrapper for 8-lane `log1pf`.
- **Key symbols/config:** `_ZGVdN8v_log1pf _ZGVdN8v_log1pf_sse_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_log1pf8_core.S`.
- **Risks/study notes:** Wrapper-only file.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log1pf8_core.c`
- **Purpose:** IFUNC dispatcher for width-8 `log1pf`.
- **Key symbols/config:** `ifunc-mathvec-avx2.h`.
- **Dependencies/integration:** Redirects to AVX2/SSE backends.
- **Risks/study notes:** Standard libmvec multiarch plumbing.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log1pf8_core_avx2.S`
- **Purpose:** AVX2 8-lane `log1pf` core with compensated `1+x`, reduction, and FMA polynomial.
- **Key symbols/config:** Same constant families as SSE4 variant scaled to 8 lanes.
- **Dependencies/integration:** Special lanes use scalar `log1pf@PLT`; `vzeroupper` before scalar path.
- **Risks/study notes:** Table/constant consistency across lane widths is important to match numerics.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log2f16_core-avx2.S`
- **Purpose:** Wrapper mapping 16-lane `log2f` to AVX2 wrapper symbol.
- **Key symbols/config:** `_ZGVeN16v_log2f _ZGVeN16v_log2f_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_log2f16_core.S`.
- **Risks/study notes:** Symbol indirection only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log2f16_core.c`
- **Purpose:** IFUNC dispatcher for 16-lane `log2f`.
- **Key symbols/config:** `ifunc-mathvec-avx512-skx.h`.
- **Dependencies/integration:** Redirect + hidden shared alias.
- **Risks/study notes:** Standard dispatch concerns.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log2f16_core_avx512.S`
- **Purpose:** AVX-512 SKX 16-lane `log2f` core.
- **Key symbols/config:** `vgetmantps/vgetexpps`, table coeffs (`coeff1..4`), `vfpclassps` for `x<=0` classification.
- **Dependencies/integration:** Scalar fallback to `log2f@PLT`.
- **Risks/study notes:** Correct mask semantics for zero/negative/NaN are critical.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log2f4_core-sse2.S`
- **Purpose:** SSE2 wrapper for width-4 `log2f`.
- **Key symbols/config:** `_ZGVbN4v_log2f _ZGVbN4v_log2f_sse2`.
- **Dependencies/integration:** Includes `../svml_s_log2f4_core.S`.
- **Risks/study notes:** Wrapper-only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log2f4_core.c`
- **Purpose:** IFUNC dispatcher for width-4 `log2f`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`.
- **Dependencies/integration:** Runtime CPU path choice.
- **Risks/study notes:** Standard hidden alias/redirect layer.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log2f4_core_sse4.S`
- **Purpose:** SSE4 4-lane `log2f` core via mantissa/exponent reduction + polynomial.
- **Key symbols/config:** `MinNorm/MaxNorm`, `iBrkValue`, `iOffExpoMask`, `sPoly`.
- **Dependencies/integration:** Masked scalar fallback `log2f@PLT`.
- **Risks/study notes:** Domain handling and constant tuning define error profile.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log2f8_core-sse.S`
- **Purpose:** SSE wrapper alias for width-8 `log2f`.
- **Key symbols/config:** `_ZGVdN8v_log2f _ZGVdN8v_log2f_sse_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_log2f8_core.S`.
- **Risks/study notes:** No algorithmic content.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log2f8_core.c`
- **Purpose:** IFUNC dispatcher for width-8 `log2f`.
- **Key symbols/config:** `ifunc-mathvec-avx2.h`.
- **Dependencies/integration:** Multiarch runtime symbol redirection.
- **Risks/study notes:** Standard.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_log2f8_core_avx2.S`
- **Purpose:** AVX2 8-lane `log2f` core (reduction + FMA polynomial).
- **Key symbols/config:** Same constant families as SSE4 log2 path; vectorized mask extraction.
- **Dependencies/integration:** Special lanes call scalar `log2f@PLT`.
- **Risks/study notes:** AVX2 mask/compare flavor differs from SSE4 but serves same classification role.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_logf16_core-avx2.S`
- **Purpose:** Wrapper mapping 16-lane `logf` to AVX2 wrapper symbol.
- **Key symbols/config:** `_ZGVeN16v_logf _ZGVeN16v_logf_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_logf16_core.S`.
- **Risks/study notes:** Alias shim only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_logf16_core.c`
- **Purpose:** IFUNC dispatcher for width-16 `logf`.
- **Key symbols/config:** `ifunc-mathvec-avx512.h`.
- **Dependencies/integration:** Redirect to AVX-512 variant(s) with hidden aliasing.
- **Risks/study notes:** Comment/version years differ from some sibling files, but plumbing pattern is same.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_logf16_core_avx512.S`
- **Purpose:** Full AVX-512 `logf` implementation with both KNL and SKX entries.
- **Key symbols/config:** Includes `svml_s_logf_data.h` + `svml_s_wrapper_impl.h`; polynomial on reduced mantissa with exponent reconstruction.
- **Dependencies/integration:** Extensive scalar fallback loops call `JUMPTARGET(logf)` for flagged lanes; saves/restores wide register state.
- **Risks/study notes:** Most complex in set: dual-architecture paths, heavy ABI/register management, and large stack frames make maintenance/error-prone.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_logf4_core-sse2.S`
- **Purpose:** SSE2 wrapper for width-4 `logf`.
- **Key symbols/config:** `_ZGVbN4v_logf _ZGVbN4v_logf_sse2`.
- **Dependencies/integration:** Includes `../svml_s_logf4_core.S`.
- **Risks/study notes:** Thin renaming layer.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_logf4_core.c`
- **Purpose:** IFUNC dispatch for width-4 `logf`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`.
- **Dependencies/integration:** Redirect and hidden symbol definitions.
- **Risks/study notes:** Standard multiarch C glue.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_logf4_core_sse4.S`
- **Purpose:** SSE4 4-lane `logf` core with reduction and polynomial evaluation.
- **Key symbols/config:** Uses external `__svml_slog_data` table (`_iBrkValue`, `_iOffExpoMask`, `_sPoly_*`, `_sLn2`).
- **Dependencies/integration:** Range-mask loop falls back to scalar `JUMPTARGET(logf)` per lane.
- **Risks/study notes:** Contains a larger manual spill/restore sequence than newer compact kernels.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_logf8_core-sse.S`
- **Purpose:** SSE wrapper naming for width-8 `logf`.
- **Key symbols/config:** `_ZGVdN8v_logf _ZGVdN8v_logf_sse_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_logf8_core.S`.
- **Risks/study notes:** Symbol indirection file.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_logf8_core.c`
- **Purpose:** IFUNC dispatcher for width-8 `logf`.
- **Key symbols/config:** `ifunc-mathvec-avx2.h`.
- **Dependencies/integration:** Standard redirected symbol definition.
- **Risks/study notes:** Routine multiarch glue.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_logf8_core_avx2.S`
- **Purpose:** AVX2 8-lane `logf` kernel (`_ZGVdN8v_logf_avx2`).
- **Key symbols/config:** Uses `svml_s_logf_data.h` constants; FMA polynomial and exponent recomposition.
- **Dependencies/integration:** Per-lane scalar fallback through `JUMPTARGET(logf)`; `vzeroupper` before scalar calls.
- **Risks/study notes:** Mixed vector/scalar path with large spill area is a common bug surface.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_powf16_core-avx2.S`
- **Purpose:** Wrapper mapping width-16 `powf` to AVX2 wrapper symbol.
- **Key symbols/config:** `_ZGVeN16vv_powf _ZGVeN16vv_powf_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_powf16_core.S`.
- **Risks/study notes:** No arithmetic logic.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_powf16_core.c`
- **Purpose:** IFUNC dispatcher for width-16 vector `powf`.
- **Key symbols/config:** `ifunc-mathvec-avx512.h`.
- **Dependencies/integration:** Redirect/hidden alias for shared objects.
- **Risks/study notes:** Standard.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_powf16_core_avx512.S`
- **Purpose:** Full AVX-512 `powf` (KNL+SKX), implementing `pow(x,y)=2^(y*log2(x))` with multi-stage reciprocal/table/polynomial pipeline.
- **Key symbols/config:** Includes `svml_s_powf_data.h`, `svml_s_wrapper_impl.h`; uses large lookup tables (`_Log2Rcp_lookup`, exp2 tables) and high/low decomposition.
- **Dependencies/integration:** Scalar fallback lane loop via `JUMPTARGET(powf)`; very large stack/register save machinery.
- **Risks/study notes:** Highest complexity in this batch; correctness depends on tight coupling of table formats, bit slicing, and reconstruction math.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_powf4_core-sse2.S`
- **Purpose:** SSE2 wrapper for width-4 `powf`.
- **Key symbols/config:** `_ZGVbN4vv_powf _ZGVbN4vv_powf_sse2`.
- **Dependencies/integration:** Includes `../svml_s_powf4_core.S`.
- **Risks/study notes:** Alias-only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_powf4_core.c`
- **Purpose:** IFUNC dispatcher for width-4 `powf`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`.
- **Dependencies/integration:** Runtime implementation selection.
- **Risks/study notes:** Standard glue.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_powf4_core_sse4.S`
- **Purpose:** SSE4 4-lane `powf` core using log2 + exp2 decomposition and table-driven reconstruction.
- **Key symbols/config:** `svml_s_powf_data.h` tables/constants, reciprocal approximation (`rcpps`), split exponent/mantissa flow.
- **Dependencies/integration:** Scalar fallback loop calls `JUMPTARGET(powf)` per flagged lane.
- **Risks/study notes:** Dense DP/SP conversions and manual packing/unpacking make it fragile to refactors.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_powf8_core-sse.S`
- **Purpose:** SSE wrapper alias for width-8 `powf`.
- **Key symbols/config:** `_ZGVdN8vv_powf _ZGVdN8vv_powf_sse_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_powf8_core.S`.
- **Risks/study notes:** No compute path inside.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_powf8_core.c`
- **Purpose:** IFUNC dispatcher for width-8 `powf`.
- **Key symbols/config:** `ifunc-mathvec-avx2.h`.
- **Dependencies/integration:** Redirect layer.
- **Risks/study notes:** File header comment says “sinf” (copy/paste typo); symbol and include clearly indicate powf.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_powf8_core_avx2.S`
- **Purpose:** AVX2 8-lane `powf` kernel with staged `log2` approximation and `exp2` reconstruction.
- **Key symbols/config:** `svml_s_powf_data.h`, local odd-index packing tables `__VPACK_ODD_ind.*`.
- **Dependencies/integration:** Range mask drives scalar fallback to `JUMPTARGET(powf)`; wrapper-compatible ABI.
- **Risks/study notes:** Uses gather + cross-lane pack/permute patterns; easy place for subtle lane-order bugs.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sincosf16_core-avx2.S`
- **Purpose:** Wrapper mapping width-16 `sincosf` to AVX2 wrapper symbol.
- **Key symbols/config:** `_ZGVeN16vvv_sincosf _ZGVeN16vvv_sincosf_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_sincosf16_core.S`.
- **Risks/study notes:** Build alias only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sincosf16_core.c`
- **Purpose:** IFUNC dispatcher for 16-lane `sincosf`.
- **Key symbols/config:** `ifunc-mathvec-avx512.h`.
- **Dependencies/integration:** Symbol redirect + hidden aliasing.
- **Risks/study notes:** Standard dispatcher.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sincosf16_core_avx512.S`
- **Purpose:** AVX-512 sincosf implementation (KNL/SKX), plus wrapper adapting `vvv` ABI to `vl4l4` internal form.
- **Key symbols/config:** Uses trig data tables (`__sInvPI`, `__sPI*`, `__sA*`, masks), and macro `WRAPPER_AVX512_vvv_vl4l4`.
- **Dependencies/integration:** Special-lane scalar fallbacks call `JUMPTARGET(sinf)` + `JUMPTARGET(cosf)`; hidden defs for internal symbols.
- **Risks/study notes:** ABI wrapper code is long and mechanically sensitive (especially ILP32 branch).

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sincosf4_core-sse2.S`
- **Purpose:** SSE2 wrapper for width-4 `sincosf`.
- **Key symbols/config:** `_ZGVbN4vvv_sincosf _ZGVbN4vvv_sincosf_sse2`.
- **Dependencies/integration:** Includes `../svml_s_sincosf4_core.S`.
- **Risks/study notes:** Wrapper-only unit.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sincosf4_core.c`
- **Purpose:** IFUNC dispatcher for width-4 `sincosf`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`.
- **Dependencies/integration:** Redirect and hidden version setup.
- **Risks/study notes:** Standard.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sincosf4_core_sse4.S`
- **Purpose:** SSE4 4-lane `sincosf` core (`vl4l4`) plus wrapper implementing `vvv` ABI.
- **Key symbols/config:** Range reduction with `__sInvPI`, `__sRShifter`, split PI constants; dual polynomial for sin/cos; sign/octant handling.
- **Dependencies/integration:** Fallback calls both scalar `sinf` and `cosf` per masked lane.
- **Risks/study notes:** Two-entry design (`vl4l4` core + `vvv` wrapper) is integration-critical for call ABI correctness.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sincosf8_core-sse.S`
- **Purpose:** SSE wrapper alias for width-8 `sincosf`.
- **Key symbols/config:** `_ZGVdN8vvv_sincosf _ZGVdN8vvv_sincosf_sse_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_sincosf8_core.S`.
- **Risks/study notes:** Name-routing shim only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sincosf8_core.c`
- **Purpose:** IFUNC dispatcher for width-8 `sincosf`.
- **Key symbols/config:** `ifunc-mathvec-avx2.h`.
- **Dependencies/integration:** Runtime backend selection.
- **Risks/study notes:** Standard C dispatch glue.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sincosf8_core_avx2.S`
- **Purpose:** AVX2 8-lane `sincosf` core (`vl4l4`) plus `vvv` wrapper.
- **Key symbols/config:** `svml_s_trig_data.h` constants, polynomial chains, sign correction, wrapper marshalling outputs.
- **Dependencies/integration:** Scalar fallback for special lanes calls `sinf` and `cosf`; wrapper writes scattered outputs from temporary stack buffers.
- **Risks/study notes:** Complex pointer scatter in wrapper path is a likely maintenance hazard.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinf16_core-avx2.S`
- **Purpose:** Wrapper mapping width-16 `sinf` to AVX2 wrapper symbol.
- **Key symbols/config:** `_ZGVeN16v_sinf _ZGVeN16v_sinf_avx2_wrapper`.
- **Dependencies/integration:** Includes `../svml_s_sinf16_core.S`.
- **Risks/study notes:** Alias file only.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinf16_core.c`
- **Purpose:** IFUNC dispatcher for width-16 `sinf`.
- **Key symbols/config:** `ifunc-mathvec-avx512.h`.
- **Dependencies/integration:** Redirect + hidden alias.
- **Risks/study notes:** Standard dispatch plumbing.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinf16_core_avx512.S`
- **Purpose:** AVX-512 `sinf` implementation with KNL and SKX entries.
- **Key symbols/config:** Range reduction using `1/pi` + shifter, split PI constants, minimax odd polynomial (`A3/A5/A7/A9`), sign folding.
- **Dependencies/integration:** Special lanes call scalar `JUMPTARGET(sinf)` after state spill; `svml_s_wrapper_impl.h` integration.
- **Risks/study notes:** Large/special argument mask logic (`__sRangeReductionVal`) is key to correctness and scalar fallback coverage.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinf4_core-sse2.S`
- **Purpose:** SSE2 wrapper alias for width-4 `sinf`.
- **Key symbols/config:** `_ZGVbN4v_sinf _ZGVbN4v_sinf_sse2`.
- **Dependencies/integration:** Includes `../svml_s_sinf4_core.S`.
- **Risks/study notes:** Thin wrapper.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinf4_core.c`
- **Purpose:** IFUNC dispatcher for width-4 `sinf`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`.
- **Dependencies/integration:** Runtime backend redirection and hidden aliasing.
- **Risks/study notes:** Standard multiarch C integration layer.

