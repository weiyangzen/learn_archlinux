# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_hypotf16_core_avx512.S

Source group: `group-003249-c03c15ab0855`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `svml_s_erfcf4_core_sse4.S`
- Purpose/integration: SSE4 4-lane core for `_ZGVbN4v_erfcf_sse4`; does fast-path vector `erfcf` with scalar `erfcf@PLT` per-lane fallback for flagged specials.
- Key symbols/config/deps: table-driven approximation (`__svml_serfc_data_internal`), masks/thresholds (`_AbsMask`, `_MaxThreshold`, `_UF_Threshold`), lookup bias, polynomial coeff blocks, `sysdep.h`, SVML vector ABI entry/exit macros.
- Risks/study notes: heavy manual gather/index math and bit tricks make offset drift dangerous; special-value mask path is correctness-critical (flags, NaN/INF handling).

### `svml_s_erfcf8_core-sse.S`
- Purpose/integration: symbol wrapper binding `_ZGVdN8v_erfcf` to `_ZGVdN8v_erfcf_sse_wrapper` and including shared 8-lane core source.
- Key symbols/config/deps: one macro redefine + `#include "../svml_s_erfcf8_core.S"`.
- Risks/study notes: no local algorithmic logic; correctness depends on macro name staying aligned with IFUNC dispatch symbol names.

### `svml_s_erfcf8_core.c`
- Purpose/integration: IFUNC dispatcher unit for `_ZGVdN8v_erfcf`, selecting best ISA at runtime.
- Key symbols/config/deps: `SYMBOL_NAME`, `ifunc-mathvec-avx2.h`, `libc_ifunc_redirected`, hidden aliasing via `__hidden_ver1`.
- Risks/study notes: wrong selector header or aliasing breaks runtime dispatch/visibility without obvious compile-time failure.

### `svml_s_erfcf8_core_avx2.S`
- Purpose/integration: AVX2 8-lane vector `erfcf` core (`_ZGVdN8v_erfcf_avx2`) with FMA polynomial path and scalar fallback loop.
- Key symbols/config/deps: same table model as SSE4 variant plus `_One`; uses FMA (`vfmadd*`), explicit lane index extraction, `vzeroupper` before scalar calls.
- Risks/study notes: many scalarized gather loads and CFI expressions; fragile for maintenance and unwind/debug correctness.

### `svml_s_erff16_core-avx2.S`
- Purpose/integration: wrapper mapping `_ZGVeN16v_erff` to AVX2 wrapper symbol and including shared core.
- Key symbols/config/deps: macro rename + `../svml_s_erff16_core.S`.
- Risks/study notes: thin glue; main risk is symbol mismatch with IFUNC/export names.

### `svml_s_erff16_core.c`
- Purpose/integration: IFUNC redirection for 16-lane `erff` symbol.
- Key symbols/config/deps: uses `ifunc-mathvec-avx512-skx.h` selector and hidden symbol versioning macros.
- Risks/study notes: dispatch policy tied to AVX-512 SKX capability assumptions.

### `svml_s_erff16_core_avx512.S`
- Purpose/integration: AVX-512 16-lane `erff` implementation using polynomial-only method (no lookup table in main formula).
- Key symbols/config/deps: converts lanes to FP64 for higher-precision polynomial accumulation (`vcvtps2pd`/`vfmaddpd` chain), threshold mask `_gf_MaxThreshold_LA`, sign reconstruction.
- Risks/study notes: mixed-precision pipeline is numerically intentional but harder to reason about; masked final overwrite for large/special lanes is key to correctness.

### `svml_s_erff4_core-sse2.S`
- Purpose/integration: wrapper exporting SSE2 variant symbol for 4-lane `erff` via shared core include.
- Key symbols/config/deps: `_ZGVbN4v_erff` define + include.
- Risks/study notes: glue-only; dispatch/ABI naming consistency is the main concern.

### `svml_s_erff4_core.c`
- Purpose/integration: IFUNC entry for 4-lane `erff`.
- Key symbols/config/deps: `ifunc-mathvec-sse4_1.h`, redirected symbol + hidden alias.
- Risks/study notes: minimal logic; correctness depends on selector choosing implementations matching CPU feature checks.

### `svml_s_erff4_core_sse4.S`
- Purpose/integration: SSE4 4-lane `erff` core using table-based `x0` rounding + compact polynomial correction.
- Key symbols/config/deps: `_erf_tbl`, `_SRound`, `_U2Threshold`, `_poly3_0`, lookup bias, sign-strip/restore flow, NaN fixup path.
- Risks/study notes: packed table encoding (high/low bits) and bias-indexing are non-obvious; easy place for subtle regression during refactors.

### `svml_s_erff8_core-sse.S`
- Purpose/integration: SSE wrapper binding for 8-lane `erff`.
- Key symbols/config/deps: macro alias + shared core include.
- Risks/study notes: purely structural; symbol contract must stay synchronized with dispatcher.

### `svml_s_erff8_core.c`
- Purpose/integration: IFUNC dispatch unit for `_ZGVdN8v_erff`.
- Key symbols/config/deps: AVX2 selector header, redirect + hidden version symbols.
- Risks/study notes: dispatch/header coupling is the primary maintenance point.

### `svml_s_erff8_core_avx2.S`
- Purpose/integration: AVX2 8-lane `erff` implementation mirroring SSE4 algorithm with FMA and vectorized gather assembly.
- Key symbols/config/deps: same table layout as 4-lane version, `_SRound`, `_U2Threshold`, `_poly3_0`, lane index extraction and reconstruction, sign merge.
- Risks/study notes: manual gather choreography (`vmovq`/`vunpck*`/`vinsertf128`) is dense and error-prone.

### `svml_s_exp10f16_core-avx2.S`
- Purpose/integration: wrapper mapping `_ZGVeN16v_exp10f` to AVX2 wrapper over shared 16-lane core.
- Key symbols/config/deps: symbol macro + include.
- Risks/study notes: integration-only file.

### `svml_s_exp10f16_core.c`
- Purpose/integration: IFUNC redirector for 16-lane `exp10f`.
- Key symbols/config/deps: AVX-512 SKX selector header, redirect and hidden-version glue.
- Risks/study notes: dispatch policy is externalized; this file is ABI plumbing.

### `svml_s_exp10f16_core_avx512.S`
- Purpose/integration: AVX-512 core for `exp10f`; branch-free main path with `vscalefps` and masked scalar fallback.
- Key symbols/config/deps: split table H/L, `L2E`, shifter, `L2H/L2L`, reduction mask (`EMask`), polynomial coeffs, threshold check for fallback lanes.
- Risks/study notes: relies on specific rounding modes (`rz-sae`/`rn-sae`) for stability and exception behavior; changing instruction forms can break edge semantics.

### `svml_s_exp10f4_core-sse2.S`
- Purpose/integration: SSE2 wrapper for 4-lane `exp10f`.
- Key symbols/config/deps: symbol macro + include shared core.
- Risks/study notes: no algorithm here; naming alignment matters.

### `svml_s_exp10f4_core.c`
- Purpose/integration: IFUNC dispatch glue for 4-lane `exp10f`.
- Key symbols/config/deps: `ifunc-mathvec-sse4_1.h`, redirect macros.
- Risks/study notes: small ABI/visibility plumbing unit.

### `svml_s_exp10f4_core_sse4.S`
- Purpose/integration: SSE4 4-lane `exp10f` core using `x -> m,n,j` decomposition with 32-entry `2^(j/32)` table and polynomial.
- Key symbols/config/deps: `_sT`, scaled `log2(10)` constants, shifter, hi/lo inverse log2 parts, coeffs `_sPC*`, index/abs/domain masks, scalar fallback loop.
- Risks/study notes: integer-bit reconstruction path (`paddd` exponent scaling) is fast but brittle; domain mask governs IEEE special handling.

### `svml_s_exp10f8_core-sse.S`
- Purpose/integration: SSE wrapper alias for 8-lane `exp10f`.
- Key symbols/config/deps: macro remap + include.
- Risks/study notes: wrapper-only.

### `svml_s_exp10f8_core.c`
- Purpose/integration: IFUNC selector glue for `_ZGVdN8v_exp10f`.
- Key symbols/config/deps: AVX2 selector header + hidden alias machinery.
- Risks/study notes: selector/header mismatch would mis-dispatch.

### `svml_s_exp10f8_core_avx2.S`
- Purpose/integration: AVX2 8-lane `exp10f` core implementing same table/polynomial decomposition as SSE4 with FMA.
- Key symbols/config/deps: table `_sT`, shifter/index masks, `_sInvLg2_10hi/lo`, coeffs `_sPC0..2`, fallback to `exp10f@PLT`.
- Risks/study notes: many extracted scalar indices for table loads; correctness sensitive to offset constants and lane packing.

### `svml_s_exp2f16_core-avx2.S`
- Purpose/integration: wrapper alias for 16-lane `exp2f` AVX2 wrapper.
- Key symbols/config/deps: macro define + shared include.
- Risks/study notes: integration-only.

### `svml_s_exp2f16_core.c`
- Purpose/integration: IFUNC redirection unit for `_ZGVeN16v_exp2f`.
- Key symbols/config/deps: `ifunc-mathvec-avx512-skx.h`, hidden version export.
- Risks/study notes: runtime selection correctness depends on selector policy.

### `svml_s_exp2f16_core_avx512.S`
- Purpose/integration: AVX-512 16-lane `exp2f` via reduced argument (`vreduceps`), 16-entry fractional-power table, polynomial, and final `vscalefps`.
- Key symbols/config/deps: table `Frac_PowerS0`, coeffs 1..3, add_const/shifter, threshold mask for fallback.
- Risks/study notes: behavior is tightly linked to AVX-512 reduction/scaling semantics; special-mask fallback preserves IEEE behavior for extreme lanes.

### `svml_s_exp2f4_core-sse2.S`
- Purpose/integration: SSE2 wrapper for 4-lane `exp2f`.
- Key symbols/config/deps: symbol rename + include.
- Risks/study notes: glue-only.

### `svml_s_exp2f4_core.c`
- Purpose/integration: IFUNC dispatch shim for `_ZGVbN4v_exp2f`.
- Key symbols/config/deps: SSE4.1 selector header and redirect macros.
- Risks/study notes: small dispatch plumbing.

### `svml_s_exp2f4_core_sse4.S`
- Purpose/integration: SSE4 4-lane `exp2f` with shifter-based integer extraction and degree-6 polynomial reconstruction.
- Key symbols/config/deps: `_sShifter`, coeffs `_sPC0..6`, abs/domain masks, exponent bit scaling (`pslld 23`), scalar fallback for specials.
- Risks/study notes: fast path avoids table lookup but relies on polynomial tuning and strict bit manipulation.

### `svml_s_exp2f8_core-sse.S`
- Purpose/integration: SSE wrapper alias for 8-lane `exp2f`.
- Key symbols/config/deps: macro + include.
- Risks/study notes: integration stub only.

### `svml_s_exp2f8_core.c`
- Purpose/integration: IFUNC selector file for 8-lane `exp2f`.
- Key symbols/config/deps: AVX2 selector include, redirect and hidden export.
- Risks/study notes: dispatch ABI glue.

### `svml_s_exp2f8_core_avx2.S`
- Purpose/integration: AVX2 8-lane `exp2f` core; same polynomial family as SSE4 with vector FMA and exponent-bit reconstruction.
- Key symbols/config/deps: `_sShifter`, `_sPC0..6`, masks, overflow/underflow bitmask gate to scalar fallback.
- Risks/study notes: straightforward but still sensitive to constants and domain checks for edge IEEE behavior.

### `svml_s_expf16_core-avx2.S`
- Purpose/integration: AVX2 wrapper symbol definition for 16-lane `expf`, including shared core.
- Key symbols/config/deps: `_ZGVeN16v_expf` macro + `../svml_s_expf16_core.S`.
- Risks/study notes: wrapper-only; must match IFUNC symbol naming.

### `svml_s_expf16_core.c`
- Purpose/integration: IFUNC dispatch for `_ZGVeN16v_expf`.
- Key symbols/config/deps: `ifunc-mathvec-avx512.h` selector, redirect macros, hidden alias.
- Risks/study notes: dispatch header differs from `-skx` specialized headers; this controls available implementations.

### `svml_s_expf16_core_avx512.S`
- Purpose/integration: full AVX-512 `expf` implementation with two entrypoints (`_knl`, `_skx`), shared SVML tables, polynomial exp core, and scalar lane fallback.
- Key symbols/config/deps: includes `svml_s_expf_data.h` and wrapper helpers; uses GOT-based table access, high-order polynomial, manual 2^N scaling, extensive save/restore for callouts.
- Risks/study notes: very complex control flow and state spills (zmm/k-mask registers + CFI); high maintenance risk and prime target for unwind/callout regressions.

### `svml_s_expf4_core-sse2.S`
- Purpose/integration: SSE2 wrapper alias for 4-lane `expf`.
- Key symbols/config/deps: macro remap + shared core include.
- Risks/study notes: minimal wrapper logic.

### `svml_s_expf4_core.c`
- Purpose/integration: IFUNC dispatch unit for `_ZGVbN4v_expf`.
- Key symbols/config/deps: SSE4.1 selector include + redirect/hidden macros.
- Risks/study notes: ABI/dispatch glue only.

### `svml_s_expf4_core_sse4.S`
- Purpose/integration: SSE4 4-lane `expf` core using classic `x*invln2 + shifter` reduction, polynomial, and scalar fallback.
- Key symbols/config/deps: consumes shared table block `svml_s_expf_data.h`; explicit stack spills of XMM temps in special-lane path.
- Risks/study notes: correctness hinges on constants in shared data and fallback mask handling; good file for studying baseline SVML exp algorithm structure.

### `svml_s_expf8_core-sse.S`
- Purpose/integration: SSE wrapper alias for 8-lane `expf`.
- Key symbols/config/deps: macro define + include.
- Risks/study notes: integration-only file.

### `svml_s_expf8_core.c`
- Purpose/integration: IFUNC redirector for `_ZGVdN8v_expf`.
- Key symbols/config/deps: AVX2 selector include + hidden versioning.
- Risks/study notes: dispatch plumbing.

### `svml_s_expf8_core_avx2.S`
- Purpose/integration: AVX2 8-lane `expf` core, same mathematical decomposition as SSE4/AVX512 variants with FMA and per-lane scalar callouts.
- Key symbols/config/deps: shared `svml_s_expf_data.h`, polynomial coeff chain, domain mask and extensive ymm spill/restore around scalar fallback.
- Risks/study notes: `vzeroupper` placement around scalar calls is important for ABI/perf; spill block and bitmask loop are maintenance hotspots.

### `svml_s_expm1f16_core-avx2.S`
- Purpose/integration: wrapper alias for 16-lane `expm1f` AVX2 wrapper.
- Key symbols/config/deps: macro remap + include shared core.
- Risks/study notes: wrapper-only.

### `svml_s_expm1f16_core.c`
- Purpose/integration: IFUNC dispatch file for `_ZGVeN16v_expm1f`.
- Key symbols/config/deps: AVX-512 SKX selector + redirected/hidden symbol macros.
- Risks/study notes: dispatch correctness and symbol visibility are the main concerns.

### `svml_s_expm1f16_core_avx512.S`
- Purpose/integration: AVX-512 `expm1f` core computing `exp(x)` high/low then accurate `exp(x)-1` combination; scalar fallback for exceptional lanes.
- Key symbols/config/deps: split exp tables H/L, `L2E`, shifter, `L2H/L2L`, sign/threshold/emask constants, low-degree polynomial for remainder, final sign merge.
- Risks/study notes: numerically delicate cancellation handling (`(Th-1)+Th*(...)`) is central; changing evaluation order can degrade small-`x` accuracy.

### `svml_s_expm1f4_core-sse2.S`
- Purpose/integration: SSE2 wrapper alias for 4-lane `expm1f`.
- Key symbols/config/deps: macro + include shared core.
- Risks/study notes: structural file only.

### `svml_s_expm1f4_core.c`
- Purpose/integration: IFUNC redirection for `_ZGVbN4v_expm1f`.
- Key symbols/config/deps: SSE4.1 selector include + hidden symbol export.
- Risks/study notes: minimal dispatch glue.

### `svml_s_expm1f4_core_sse4.S`
- Purpose/integration: SSE4 4-lane `expm1f` core with explicit high/low table parts and compensated final reconstruction.
- Key symbols/config/deps: `Expm1_HA_table`, reduction constants (`Log2e`, `L2H/L2L`, `ExpAddConst`), bit masks (`IndexMask`, `ExpMask`), polynomial coefficients, threshold gating.
- Risks/study notes: packed high/low table plus exponent-bit assembly is intricate; useful study case for compensated `expm1` vs plain `exp-1` instability.

### `svml_s_expm1f8_core-sse.S`
- Purpose/integration: SSE wrapper alias for 8-lane `expm1f`.
- Key symbols/config/deps: macro mapping + include.
- Risks/study notes: no local numeric logic.

### `svml_s_expm1f8_core.c`
- Purpose/integration: IFUNC dispatcher for `_ZGVdN8v_expm1f`.
- Key symbols/config/deps: AVX2 selector include, redirect and hidden alias macros.
- Risks/study notes: symbol/selector consistency is key.

### `svml_s_expm1f8_core_avx2.S`
- Purpose/integration: AVX2 8-lane `expm1f` core mirroring SSE4 compensated approach with vector FMA and scalar fallback path.
- Key symbols/config/deps: same high/low table + reduction/mask constants as SSE4 but widened/aligned for YMM; manual gather from table by extracted indices.
- Risks/study notes: complex unpack/repack flow for table lanes; fragile if offsets or lane order are changed.

### `svml_s_hypotf16_core-avx2.S`
- Purpose/integration: wrapper alias for 16-lane `hypotf` AVX2 wrapper symbol.
- Key symbols/config/deps: macro define + include shared core.
- Risks/study notes: integration stub.

### `svml_s_hypotf16_core.c`
- Purpose/integration: IFUNC dispatch unit for `_ZGVeN16vv_hypotf`.
- Key symbols/config/deps: `ifunc-mathvec-avx512-skx.h`, redirected symbol and hidden version alias.
- Risks/study notes: dispatch/ABI glue only.

### `svml_s_hypotf16_core_avx512.S`
- Purpose/integration: AVX-512 16-lane `hypotf` core using `x*x+y*y`, reciprocal-sqrt seed, NR refinement, and fallback for exponent-range outliers.
- Key symbols/config/deps: minimal table (`_sAbsMask`, `_sHalf`, `_iExpBound`), exponent extraction (`vgetexpps`), `vrsqrt14ps`, one correction step, scalar `hypotf@PLT` callout loop.
- Risks/study notes: comments mention multi-precision variants but implemented path is concise FMA-based flow; boundary mask choice determines when precise scalar path is used.

### `svml_s_hypotf4_core-sse2.S`
- Purpose/integration: SSE2 wrapper alias for 4-lane `hypotf`.
- Key symbols/config/deps: macro remap + include shared core.
- Risks/study notes: wrapper-only.

### `svml_s_hypotf4_core.c`
- Purpose/integration: IFUNC dispatch file for `_ZGVbN4vv_hypotf`.
- Key symbols/config/deps: SSE4.1 selector include and standard redirect/hidden macros.
- Risks/study notes: no algorithmic code; only runtime selection and symbol-version plumbing.

