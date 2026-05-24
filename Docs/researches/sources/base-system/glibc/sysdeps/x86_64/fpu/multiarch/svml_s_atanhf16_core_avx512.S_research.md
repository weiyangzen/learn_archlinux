# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanhf16_core_avx512.S

Source group: `group-003248-a3b83c8f2d8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atan2f16_core_avx512.S`
- **Purpose:** AVX-512 (16-lane float) vector `atan2f`, with fast polynomial path and scalar fallback for exceptional lanes.
- **Key symbols/config:** Entry `_ZGVeN16vv_atan2f_skx`; table `__svml_satan2_data_internal`; constants `sPIO2/sPI`, `sPC0..sPC8`, `iCHK_WORK_*`; branches `AUX_BRANCH` and per-lane `atan2f@PLT` call loop.
- **Dependencies:** `sysdep.h`; SVML calling convention/macros; scalar libm `atan2f`.
- **Integration role:** Main SKX implementation used by ifunc-selected wrappers for `_ZGVeN16vv_atan2f`.
- **Risks/study notes:** Complex mask logic for zero/NaN/sign quadrants is correctness-critical; verify lane mask handoff (`edx`) and stack/CFI paths around special-value loop.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atan2f4_core-sse2.S`
- **Purpose:** SSE2 wrapper alias for 4-lane `atan2f`.
- **Key symbols/config:** `#define _ZGVbN4vv_atan2f _ZGVbN4vv_atan2f_sse2`; includes shared core source.
- **Dependencies:** `../svml_s_atan2f4_core.S`.
- **Integration role:** Exposes SSE2 symbol for ifunc fallback chain.
- **Risks/study notes:** Logic lives in included core; wrapper must stay name-consistent with dispatcher.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atan2f4_core.c`
- **Purpose:** ifunc dispatcher glue for 4-lane vector `atan2f`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVbN4vv_atan2f`; `ifunc-mathvec-sse4_1.h`; `libc_ifunc_redirected`; hidden alias under `SHARED`.
- **Dependencies:** glibc ifunc machinery/macros.
- **Integration role:** Runtime CPU feature selection between SSE4.1 path and fallback.
- **Risks/study notes:** Dispatcher symbol names must match asm exports exactly.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atan2f4_core_sse4.S`
- **Purpose:** SSE4 4-lane vector `atan2f` implementation.
- **Key symbols/config:** Entry `_ZGVbN4vv_atan2f_sse4`; argument reduction + polynomial (`sPC0..sPC8`); range mask via `iCHK_WORK_*`; auxiliary zero/NaN handling; scalar `atan2f@PLT` per-lane fallback.
- **Dependencies:** `sysdep.h`, local constant table.
- **Integration role:** Fast path for 4-lane atan2f on SSE4-capable CPUs.
- **Risks/study notes:** Division (`divps`) and mask-based special path can diverge numerically from AVX/AVX-512 variants; CFI/save-restore path should be regression-tested.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atan2f8_core-sse.S`
- **Purpose:** SSE wrapper alias for 8-lane `atan2f` wrapper symbol.
- **Key symbols/config:** Defines `_ZGVdN8vv_atan2f` as `_ZGVdN8vv_atan2f_sse_wrapper`; includes shared 8-lane core.
- **Dependencies:** `../svml_s_atan2f8_core.S`.
- **Integration role:** Keeps ABI symbol available for non-AVX2 pathing.
- **Risks/study notes:** Pure rename/include shim; correctness depends on included file.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atan2f8_core.c`
- **Purpose:** ifunc dispatcher for 8-lane `atan2f`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN8vv_atan2f`; `ifunc-mathvec-avx2.h`.
- **Dependencies:** AVX2 ifunc selector macros.
- **Integration role:** Routes calls to AVX2 implementation or fallback wrapper.
- **Risks/study notes:** File header says “sinf” (comment typo); implementation target is `atan2f`.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atan2f8_core_avx2.S`
- **Purpose:** AVX2 8-lane vector `atan2f`.
- **Key symbols/config:** Entry `_ZGVdN8vv_atan2f_avx2`; region-based atan polynomial; sign/quadrant reconstruction; `AUX_BRANCH` for zero/NaN; scalar `atan2f@PLT` loop for masked lanes.
- **Dependencies:** `sysdep.h`, internal coefficient table.
- **Integration role:** Primary 8-lane optimized path selected by ifunc on AVX2 CPUs.
- **Risks/study notes:** Uses `vdivps` (latency/precision tradeoff) and complex lane-mask fallback; verify edge behavior around signed zero and infinities.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanf16_core-avx2.S`
- **Purpose:** AVX2 wrapper alias for 16-lane `atanf`.
- **Key symbols/config:** Defines `_ZGVeN16v_atanf` as `_ZGVeN16v_atanf_avx2_wrapper`; includes generic core.
- **Dependencies:** `../svml_s_atanf16_core.S`.
- **Integration role:** Provides fallback/compat symbol in multiarch build.
- **Risks/study notes:** Include-based wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanf16_core.c`
- **Purpose:** ifunc dispatcher for 16-lane `atanf`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN16v_atanf`; `ifunc-mathvec-avx512-skx.h`.
- **Dependencies:** AVX-512 SKX selector macros.
- **Integration role:** Selects AVX-512 implementation at runtime.
- **Risks/study notes:** Ensure wrapper symbol names map to selected implementation symbols.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanf16_core_avx512.S`
- **Purpose:** AVX-512 16-lane `atanf` using table-assisted reduction + low-order polynomial.
- **Key symbols/config:** Entry `_ZGVeN16v_atanf_skx`; constants/table `__svml_satan_data_internal_avx512` (`Tbl_H`, `Pi2`, `coeff_*`, thresholds); uses `vreduceps`, `vgetmantps/vgetexpps`, reciprocal refinement.
- **Dependencies:** `sysdep.h`.
- **Integration role:** High-throughput `atanf` backend for SKX-class CPUs.
- **Risks/study notes:** No explicit scalar callout path here; special-value correctness relies on data-path masking/blending and instruction semantics.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanf4_core-sse2.S`
- **Purpose:** SSE2 alias wrapper for 4-lane `atanf`.
- **Key symbols/config:** `_ZGVbN4v_atanf -> _ZGVbN4v_atanf_sse2`; includes shared core.
- **Dependencies:** `../svml_s_atanf4_core.S`.
- **Integration role:** SSE2 fallback symbol.
- **Risks/study notes:** Rename shim only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanf4_core.c`
- **Purpose:** ifunc dispatcher for 4-lane `atanf`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`, `libc_ifunc_redirected`, hidden version alias.
- **Dependencies:** glibc ifunc macros.
- **Integration role:** Runtime SSE4.1 vs fallback selection.
- **Risks/study notes:** Symbol consistency with asm exports is key.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanf4_core_sse4.S`
- **Purpose:** SSE4 4-lane `atanf`.
- **Key symbols/config:** Entry `_ZGVbN4v_atanf_sse4`; branchless `|x|` reduction around 1.0; `PIO2` correction and odd polynomial (`_sPC0.._sPC8`).
- **Dependencies:** `sysdep.h`, local const table.
- **Integration role:** Core 4-wide optimized implementation.
- **Risks/study notes:** No explicit per-lane scalar callout; special values handled algebraically, so NaN/inf/sign-zero behavior deserves directed tests.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanf8_core-sse.S`
- **Purpose:** SSE wrapper alias for 8-lane `atanf`.
- **Key symbols/config:** `_ZGVdN8v_atanf -> _ZGVdN8v_atanf_sse_wrapper`; includes shared core.
- **Dependencies:** `../svml_s_atanf8_core.S`.
- **Integration role:** Non-AVX2 wrapper endpoint.
- **Risks/study notes:** Include-only shim.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanf8_core.c`
- **Purpose:** ifunc dispatcher for 8-lane `atanf`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN8v_atanf`; `ifunc-mathvec-avx2.h`.
- **Dependencies:** AVX2 selector infra.
- **Integration role:** Chooses AVX2 path when available.
- **Risks/study notes:** Standard dispatcher glue; low direct risk.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanf8_core_avx2.S`
- **Purpose:** AVX2 8-lane `atanf`.
- **Key symbols/config:** Entry `_ZGVdN8v_atanf_avx2`; min/max reduction to `[-1,1]`-like core; polynomial `_sPC*`; `PIO2` sign reconstruction.
- **Dependencies:** `sysdep.h`, const table.
- **Integration role:** Main 8-wide atanf backend.
- **Risks/study notes:** Fast path only; check overflow/NaN semantics and bitwise sign folding.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanhf16_core-avx2.S`
- **Purpose:** AVX2 alias wrapper for 16-lane `atanhf`.
- **Key symbols/config:** `_ZGVeN16v_atanhf -> _ZGVeN16v_atanhf_avx2_wrapper`; includes shared core.
- **Dependencies:** `../svml_s_atanhf16_core.S`.
- **Integration role:** Wrapper symbol in multiarch matrix.
- **Risks/study notes:** Include wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanhf16_core.c`
- **Purpose:** ifunc dispatcher for 16-lane `atanhf`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN16v_atanhf`; `ifunc-mathvec-avx512-skx.h`.
- **Dependencies:** SKX ifunc selector.
- **Integration role:** Runtime dispatch to AVX-512 core.
- **Risks/study notes:** Ensure target symbol names align with asm entry.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanhf16_core_avx512.S`
- **Purpose:** AVX-512 16-lane `atanhf` via `0.5*log((1+x)/(1-x))` with reciprocal quantization + log tables.
- **Key symbols/config:** Entry `_ZGVeN16v_atanhf_skx`; tables `Log_tbl_*`, `L2H/L2L`, `poly_coeff*`; `SPECIAL_VALUES_BRANCH` does lane-wise `atanhf@PLT`.
- **Dependencies:** `sysdep.h`; scalar `atanhf`.
- **Integration role:** High-performance wide-path with robust fallback for out-of-domain/special inputs.
- **Risks/study notes:** Domain mask (`|x|>=1`/NaN/INF) correctness is crucial; note explicit store-forwarding comment in special loop.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanhf4_core-sse2.S`
- **Purpose:** SSE2 alias wrapper for 4-lane `atanhf`.
- **Key symbols/config:** `_ZGVbN4v_atanhf -> _ZGVbN4v_atanhf_sse2`; include core.
- **Dependencies:** `../svml_s_atanhf4_core.S`.
- **Integration role:** SSE2 fallback symbol.
- **Risks/study notes:** Rename/include only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanhf4_core.c`
- **Purpose:** ifunc dispatcher for 4-lane `atanhf`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h` + hidden alias block.
- **Dependencies:** glibc ifunc macros.
- **Integration role:** Dispatches to SSE4 impl or fallback.
- **Risks/study notes:** Standard dispatcher glue.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanhf4_core_sse4.S`
- **Purpose:** SSE4 4-lane `atanhf` with log1p-style reduction and polynomial.
- **Key symbols/config:** Entry `_ZGVbN4v_atanhf_sse4`; constants `sTopMask12`, `iBrkValue`, `sPoly`, `TinyRange`; per-lane scalar `atanhf@PLT` callout for special lanes.
- **Dependencies:** `sysdep.h`; scalar `atanhf`.
- **Integration role:** 4-wide core implementation.
- **Risks/study notes:** Multiple compensated-sum steps make numerical stability good but brittle to refactors; special-mask accuracy matters for domain/NaN.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanhf8_core-sse.S`
- **Purpose:** SSE wrapper alias for 8-lane `atanhf`.
- **Key symbols/config:** `_ZGVdN8v_atanhf -> _ZGVdN8v_atanhf_sse_wrapper`.
- **Dependencies:** `../svml_s_atanhf8_core.S`.
- **Integration role:** Fallback wrapper in 8-lane family.
- **Risks/study notes:** Include-only shim.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanhf8_core.c`
- **Purpose:** ifunc dispatcher for 8-lane `atanhf`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN8v_atanhf`; `ifunc-mathvec-avx2.h`.
- **Dependencies:** AVX2 selector framework.
- **Integration role:** Runtime dispatch.
- **Risks/study notes:** Low risk; verify symbol names.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_atanhf8_core_avx2.S`
- **Purpose:** AVX2 8-lane `atanhf` using reciprocal-assisted log1p reduction and polynomial.
- **Key symbols/config:** Entry `_ZGVdN8v_atanhf_avx2`; constants `TinyRange`, `iBrkValue`, `sPoly`, `sHalf`; masked special-lane loop calling `atanhf@PLT`.
- **Dependencies:** `sysdep.h`; scalar `atanhf`.
- **Integration role:** Main AVX2 backend for 8-wide atanhf.
- **Risks/study notes:** Domain handling (`|x|>=1`) and tiny-range shortcut blending are key correctness hotspots.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cbrtf16_core-avx2.S`
- **Purpose:** AVX2 alias wrapper for 16-lane `cbrtf`.
- **Key symbols/config:** `_ZGVeN16v_cbrtf -> _ZGVeN16v_cbrtf_avx2_wrapper`.
- **Dependencies:** `../svml_s_cbrtf16_core.S`.
- **Integration role:** Wrapper symbol for multiarch.
- **Risks/study notes:** Include-only alias.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cbrtf16_core.c`
- **Purpose:** ifunc dispatcher for 16-lane `cbrtf`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN16v_cbrtf`; `ifunc-mathvec-avx512-skx.h`.
- **Dependencies:** ifunc selector macros.
- **Integration role:** Runtime AVX-512 selection.
- **Risks/study notes:** Standard multiarch glue.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cbrtf16_core_avx512.S`
- **Purpose:** AVX-512 16-lane `cbrtf` via exponent decomposition (`3k+j`), reciprocal table reduction, and low-order polynomial.
- **Key symbols/config:** Entry `_ZGVeN16v_cbrtf_skx`; tables `etbl_*`, `cbrt_tbl_H`; constants `OneThird`, `Bias3`, `poly_coeff*`; branch-free sign reinsertion.
- **Dependencies:** `sysdep.h`.
- **Integration role:** High-throughput vector cube-root backend.
- **Risks/study notes:** Table index generation (`vpsrld/vperm`) and exponent splitting are precision-sensitive; no explicit scalar special-case callout shown.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cbrtf4_core-sse2.S`
- **Purpose:** SSE2 alias wrapper for 4-lane `cbrtf`.
- **Key symbols/config:** `_ZGVbN4v_cbrtf -> _ZGVbN4v_cbrtf_sse2`.
- **Dependencies:** `../svml_s_cbrtf4_core.S`.
- **Integration role:** SSE2 fallback symbol.
- **Risks/study notes:** Include-only wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cbrtf4_core.c`
- **Purpose:** ifunc dispatcher for 4-lane `cbrtf`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`, hidden alias in shared builds.
- **Dependencies:** ifunc macros.
- **Integration role:** Runtime selection to SSE4 path.
- **Risks/study notes:** Symbol matching with asm is key.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cbrtf4_core_sse4.S`
- **Purpose:** SSE4 4-lane `cbrtf` using reciprocal/table reduction, exponent split, and polynomial correction.
- **Key symbols/config:** Entry `_ZGVbN4v_cbrtf_sse4`; tables `_sRcp`, `_sCbrtHL`; bit constants for exponent/mantissa masks; scalar `cbrtf@PLT` fallback for flagged lanes.
- **Dependencies:** `sysdep.h`; scalar `cbrtf`.
- **Integration role:** 4-wide optimized cbrt implementation.
- **Risks/study notes:** Heavy scalar index extraction and table loads are maintenance-heavy; fallback mask constants (`_iSubConst/_iCmpConst`) govern special-case safety.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cbrtf8_core-sse.S`
- **Purpose:** SSE wrapper alias for 8-lane `cbrtf`.
- **Key symbols/config:** `_ZGVdN8v_cbrtf -> _ZGVdN8v_cbrtf_sse_wrapper`.
- **Dependencies:** `../svml_s_cbrtf8_core.S`.
- **Integration role:** Fallback wrapper symbol.
- **Risks/study notes:** Include-only shim.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cbrtf8_core.c`
- **Purpose:** ifunc dispatcher for 8-lane `cbrtf`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN8v_cbrtf`; `ifunc-mathvec-avx2.h`.
- **Dependencies:** AVX2 selector macros.
- **Integration role:** Runtime dispatch to AVX2 backend.
- **Risks/study notes:** Low complexity glue.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cbrtf8_core_avx2.S`
- **Purpose:** AVX2 8-lane `cbrtf` with table-driven reciprocal/cuberoot and polynomial correction.
- **Key symbols/config:** Entry `_ZGVdN8v_cbrtf_avx2`; large `_sRcp/_sCbrtHL` tables; bit-manipulation for exponent partition; scalar `cbrtf@PLT` for special lanes.
- **Dependencies:** `sysdep.h`; scalar `cbrtf`.
- **Integration role:** Primary AVX2 8-wide cbrt path.
- **Risks/study notes:** Many scalar register index extractions and gather-by-scalar-load patterns are fragile and costly; special-mask path should be stress-tested.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cosf16_core-avx2.S`
- **Purpose:** AVX2 wrapper alias for 16-lane `cosf`.
- **Key symbols/config:** `_ZGVeN16v_cosf -> _ZGVeN16v_cosf_avx2_wrapper`.
- **Dependencies:** `../svml_s_cosf16_core.S`.
- **Integration role:** AVX2 wrapper endpoint.
- **Risks/study notes:** Alias/include only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cosf16_core.c`
- **Purpose:** ifunc dispatcher for 16-lane `cosf`.
- **Key symbols/config:** `ifunc-mathvec-avx512.h`; hidden alias block.
- **Dependencies:** AVX-512-capable selector header.
- **Integration role:** Dispatches between KNL/SKX AVX-512 variants and fallback.
- **Risks/study notes:** Must match dual-symbol asm exports (`_knl`, `_skx`) via selector logic.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cosf16_core_avx512.S`
- **Purpose:** AVX-512 vector `cosf` (KNL and SKX entries) via sin-transform (`x+pi/2`), range reduction, and minimax polynomial.
- **Key symbols/config:** Entries `_ZGVeN16v_cosf_knl` and `_ZGVeN16v_cosf_skx`; includes `svml_s_trig_data.h` and `svml_s_wrapper_impl.h`; masked special-lane scalar `cosf` callout loops.
- **Dependencies:** trig constant block `__svml_s_trig_data`, `JUMPTARGET(cosf)`.
- **Integration role:** Core 16-wide trig backend for AVX-512 targets.
- **Risks/study notes:** Very large save/restore frames for special path; duplicated KNL/SKX logic increases divergence risk.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cosf4_core-sse2.S`
- **Purpose:** SSE2 alias wrapper for 4-lane `cosf`.
- **Key symbols/config:** `_ZGVbN4v_cosf -> _ZGVbN4v_cosf_sse2`.
- **Dependencies:** `../svml_s_cosf4_core.S`.
- **Integration role:** SSE2 fallback symbol.
- **Risks/study notes:** Include-only wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cosf4_core.c`
- **Purpose:** ifunc dispatcher for 4-lane `cosf`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`, `libc_ifunc_redirected`.
- **Dependencies:** glibc ifunc macros.
- **Integration role:** Runtime dispatch to SSE4 core.
- **Risks/study notes:** Low complexity, name consistency required.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cosf4_core_sse4.S`
- **Purpose:** SSE4 4-lane `cosf` implementation with explicit 4-part PI reduction and polynomial.
- **Key symbols/config:** Entry `_ZGVbN4v_cosf_sse4`; depends on `__svml_s_trig_data`; scalar `cosf` callout for masked special arguments.
- **Dependencies:** `sysdep.h`, `svml_s_trig_data.h`, `JUMPTARGET(cosf)`.
- **Integration role:** 4-wide trig backend for SSE4 CPUs.
- **Risks/study notes:** Special-lane loop indexes lanes as paired slots (`%r15,8` stride); important to preserve lane mapping when modifying stack layout.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cosf8_core-sse.S`
- **Purpose:** SSE wrapper alias for 8-lane `cosf`.
- **Key symbols/config:** `_ZGVdN8v_cosf -> _ZGVdN8v_cosf_sse_wrapper`.
- **Dependencies:** `../svml_s_cosf8_core.S`.
- **Integration role:** wrapper symbol for fallback chain.
- **Risks/study notes:** Include-only file.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cosf8_core.c`
- **Purpose:** ifunc dispatcher for 8-lane `cosf`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN8v_cosf`; `ifunc-mathvec-avx2.h`.
- **Dependencies:** AVX2 selector.
- **Integration role:** Runtime selection to AVX2 implementation.
- **Risks/study notes:** Standard ifunc glue.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_cosf8_core_avx2.S`
- **Purpose:** AVX2 8-lane `cosf` with FMA range reduction and polynomial.
- **Key symbols/config:** Entry `_ZGVdN8v_cosf_avx2`; uses `__svml_s_trig_data`; special-lane scalar callout loop with `vzeroupper`.
- **Dependencies:** `sysdep.h`, `svml_s_trig_data.h`, scalar `cosf`.
- **Integration role:** Main 8-wide trig implementation on AVX2.
- **Risks/study notes:** Special-path save/restore is long and error-prone; range-reduction threshold mask controls both correctness and exceptions.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_coshf16_core-avx2.S`
- **Purpose:** AVX2 alias wrapper for 16-lane `coshf`.
- **Key symbols/config:** `_ZGVeN16v_coshf -> _ZGVeN16v_coshf_avx2_wrapper`.
- **Dependencies:** `../svml_s_coshf16_core.S`.
- **Integration role:** fallback/wrapper symbol in dispatch chain.
- **Risks/study notes:** Include-only alias.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_coshf16_core.c`
- **Purpose:** ifunc dispatcher for 16-lane `coshf`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN16v_coshf`; `ifunc-mathvec-avx512-skx.h`.
- **Dependencies:** SKX ifunc selector.
- **Integration role:** runtime dispatch to AVX-512 backend.
- **Risks/study notes:** Symbol/selector cohesion required.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_coshf16_core_avx512.S`
- **Purpose:** AVX-512 16-lane `coshf` via paired `exp(+x)`/`exp(-x)` reconstruction around `N*ln2 + r`.
- **Key symbols/config:** Entry `_ZGVeN16v_coshf_skx`; exp lookup tables `_sExp_tbl_PH/NH`; polynomial `_sPC*`; special-lane fallback loop calling `coshf@PLT`.
- **Dependencies:** `sysdep.h`, scalar `coshf`.
- **Integration role:** high-throughput hyperbolic cosine backend for SKX.
- **Risks/study notes:** exponent/mantissa bit manipulation and domain mask are key; overflow/NaN paths routed via scalar callout.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_coshf4_core-sse2.S`
- **Purpose:** SSE2 alias wrapper for 4-lane `coshf`.
- **Key symbols/config:** `_ZGVbN4v_coshf -> _ZGVbN4v_coshf_sse2`.
- **Dependencies:** `../svml_s_coshf4_core.S`.
- **Integration role:** SSE2 fallback symbol.
- **Risks/study notes:** Include-only shim.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_coshf4_core.c`
- **Purpose:** ifunc dispatcher for 4-lane `coshf`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`; hidden alias block.
- **Dependencies:** glibc ifunc macros.
- **Integration role:** dispatch to SSE4 core/fallback.
- **Risks/study notes:** minimal; ensure symbol synchronization.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_coshf4_core_sse4.S`
- **Purpose:** SSE4 4-lane `coshf` using log2-based exponent decomposition and low-order polynomial terms.
- **Key symbols/config:** Entry `_ZGVbN4v_coshf_sse4`; constants `_sInvLn2`, `_sLn2*`, `_sPC1.._sPC6`, `_iHalf`; per-lane scalar `coshf@PLT` fallback.
- **Dependencies:** `sysdep.h`, scalar `coshf`.
- **Integration role:** 4-wide hyperbolic cosine implementation.
- **Risks/study notes:** bitwise exponent packing (`pslld` + add/sub half exponent) and range masks must stay aligned with table/constant semantics.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_coshf8_core-sse.S`
- **Purpose:** SSE wrapper alias for 8-lane `coshf`.
- **Key symbols/config:** `_ZGVdN8v_coshf -> _ZGVdN8v_coshf_sse_wrapper`.
- **Dependencies:** `../svml_s_coshf8_core.S`.
- **Integration role:** non-AVX2 wrapper endpoint.
- **Risks/study notes:** include-only file.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_coshf8_core.c`
- **Purpose:** ifunc dispatcher for 8-lane `coshf`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVdN8v_coshf`; `ifunc-mathvec-avx2.h`.
- **Dependencies:** AVX2 selector infra.
- **Integration role:** runtime dispatch to AVX2 backend.
- **Risks/study notes:** standard glue.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_coshf8_core_avx2.S`
- **Purpose:** AVX2 8-lane `coshf` using `N*ln2+r` expansion and reconstructed `2^(N-1) ± 2^(-N-1)`.
- **Key symbols/config:** Entry `_ZGVdN8v_coshf_avx2`; constants `_sPC2.._sPC6`; mask-based special-lane scalar `coshf@PLT`.
- **Dependencies:** `sysdep.h`, scalar `coshf`.
- **Integration role:** primary AVX2 backend for 8-wide coshf.
- **Risks/study notes:** fallback mask from integer compares on abs(x) is critical; vzeroupper + stack layout in callout loop should be kept intact.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_erfcf16_core-avx2.S`
- **Purpose:** AVX2 alias wrapper for 16-lane `erfcf`.
- **Key symbols/config:** `_ZGVeN16v_erfcf -> _ZGVeN16v_erfcf_avx2_wrapper`.
- **Dependencies:** `../svml_s_erfcf16_core.S`.
- **Integration role:** wrapper symbol in multiarch set.
- **Risks/study notes:** include-only alias.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_erfcf16_core.c`
- **Purpose:** ifunc dispatcher for 16-lane `erfcf`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVeN16v_erfcf`; `ifunc-mathvec-avx512-skx.h`.
- **Dependencies:** SKX ifunc selector macros.
- **Integration role:** routes to AVX-512 core at runtime.
- **Risks/study notes:** low complexity; name matching required.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_erfcf16_core_avx512.S`
- **Purpose:** AVX-512 16-lane `erfcf` using table lookup at quantized `x0` and polynomial in `D=x-x0`.
- **Key symbols/config:** Entry `_ZGVeN16v_erfcf_skx`; huge table `_erfc_tbl`; constants `_MaxThreshold`, `_UF_Threshold`, `_poly1_*`, `_poly3_*`; `vgatherdps`-based lookup; special-lane scalar `erfcf@PLT`.
- **Dependencies:** `sysdep.h`; scalar `erfcf`.
- **Integration role:** high-performance erfc backend with explicit underflow/exception handling.
- **Risks/study notes:** table indexing (`Table_Lookup_Bias`, shifted rounded argument) is fragile; any constant misalignment breaks correctness silently.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_erfcf4_core-sse2.S`
- **Purpose:** SSE2 alias wrapper for 4-lane `erfcf`.
- **Key symbols/config:** `_ZGVbN4v_erfcf -> _ZGVbN4v_erfcf_sse2`.
- **Dependencies:** `../svml_s_erfcf4_core.S`.
- **Integration role:** fallback symbol wrapper.
- **Risks/study notes:** include-only file.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_erfcf4_core.c`
- **Purpose:** ifunc dispatcher for 4-lane `erfcf`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVbN4v_erfcf`; `ifunc-mathvec-sse4_1.h`; hidden alias.
- **Dependencies:** glibc ifunc framework.
- **Integration role:** runtime SSE4.1 selection/fallback for 4-lane erfcf.
- **Risks/study notes:** straightforward glue; verify symbol binding in shared builds.

