# Research: sources/base-system/glibc/sysdeps/x86_64/multiarch/strncpy-or-cat-overflow-def.h

Source group: `group-003259-7d55e49c2716`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncpy-evex.S`
- Purpose: EVEX (256/512-bit) implementation template for `strncpy`-family and wide-char variants (`wcsncpy`, `wcpncpy`, `stpcpy`-style return variants).
- Important symbols/configuration: `ISA_SHOULD_BUILD(4)`, `USE_AS_WCSCPY`, `USE_AS_STPCPY`, `CHAR_SIZE`, `CHAR_PER_VEC`, `USE_EVEX_MASKED_STORE` (currently `0`), overflow fallback via `OVERFLOW_STRCPY`.
- Dependencies: `x86-evex256-vecs.h`/`reg-macros.h`, `strncpy-or-cat-overflow-def.h`, glibc asm macros (`ENTRY`, `KMOV`, `VPTESTN`, `REP_MOVS`, `REP_STOS`).
- Integration role: Core high-performance implementation used by multiple public symbols through thin wrappers and IFUNC dispatch.
- Risks: Very branch-dense control flow, page-cross handling complexity, heavy macro specialization, and subtle return-pointer semantics for `stp` variants; easy regression surface for edge lengths and zero-fill correctness.
- Study notes: Track execution by phases: first-vector probe, multi-vector copy loop, zero-fill tail, page-cross slow path, overflow fallback; verify `rdx` is length-1 in many branches.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncpy-or-cat-overflow-def.h`
- Purpose: Macro machinery to generate correct overflow fallback symbol names for `{str,wcs}{cpy,cat}` and `stp` forms across ISA variants.
- Important symbols/configuration: `UNDERSCORES`, `ISA_EXT`, `STRCPY_PREFIX/POSTFIX`, `STRCAT_PREFIX/POSTFIX`, `OVERFLOW_STRCPY`, `OVERFLOW_STRCAT`.
- Dependencies: Build-time flags (`USE_MULTIARCH`, `USE_WITH_SSE2/AVX2/EVEX*`, `USE_AS_WCSCPY`, `USE_AS_STPCPY`).
- Integration role: Ensures assembly templates jump to the right fallback implementation name when pathological lengths/overflow path is taken.
- Risks: Misconfigured macros can silently bind wrong fallback symbol variant.
- Study notes: Check consistency against `ifunc-impl-list.c` (not shown) as header comment requires all names listed there.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncpy-sse2-unaligned.S`
- Purpose: Defines `__strncpy_sse2_unaligned` by reusing `strcpy-sse2-unaligned.S` template in strncpy mode.
- Important symbols/configuration: `STRNCPY`, `USE_AS_STRNCPY`, `STRCPY`.
- Dependencies: `strcpy-sse2-unaligned.S`.
- Integration role: SSE2 fallback/selection target for `strncpy`.
- Risks: Behavior inherits template flags; incorrect macro combinations would alter semantics.
- Study notes: Treat as a thin alias/config layer, not standalone logic.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncpy.c`
- Purpose: IFUNC redirection unit for `strncpy`.
- Important symbols/configuration: `__redirect_strncpy`, `SYMBOL_NAME strncpy`, `IFUNC_SELECTOR()`, `libc_ifunc_redirected`, hidden symbol export for shared libc.
- Dependencies: `<string.h>`, `ifunc-strncpy.h`.
- Integration role: Chooses best CPU-specific `strncpy` implementation at runtime.
- Risks: Selector/file-list mismatch can leave optimized variants unreachable.
- Study notes: Central entry for runtime dispatch; actual implementations live in asm files.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strnlen-avx2-rtm.S`
- Purpose: RTM-specialized `strnlen` wrapper.
- Important symbols/configuration: `STRLEN __strnlen_avx2_rtm`, `USE_AS_STRNLEN`.
- Dependencies: `strlen-avx2-rtm.S`.
- Integration role: AVX2+RTM dispatch target.
- Risks: RTM section/ABI assumptions must match selector logic.
- Study notes: Pure macro binding; logic resides in included file.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strnlen-avx2.S`
- Purpose: AVX2 `strnlen` wrapper.
- Important symbols/configuration: `STRNLEN __strnlen_avx2`, `USE_AS_STRNLEN`, `STRLEN STRNLEN`.
- Dependencies: `strlen-avx2.S`.
- Integration role: Main AVX2 `strnlen` candidate for IFUNC.
- Risks: None beyond template coupling.
- Study notes: Alias/config only.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strnlen-evex-base.S`
- Purpose: Shared EVEX core for `strnlen`/`wcsnlen` (256/512-bit).
- Important symbols/configuration: `CHAR_SIZE`, `CHAR_PER_VEC`, `VPCMPEQ/VPTESTN/VPMINU`, `P2ALIGN` tuning split by narrow/wide char, `ENTRY_P2ALIGN`.
- Dependencies: `isa-level.h`, `sysdep.h`, vector config headers set `VEC_SIZE` and register macros.
- Integration role: Reused by `strnlen-evex.S` and `strnlen-evex512.S`, plus wide-char wrappers through macro mode.
- Risks: Subtle per-`VEC_SIZE` conditional paths, page-boundary logic, and mixed signed/unsigned arithmetic in length accounting.
- Study notes: Understand three regimes: first vector, bounded multi-vector scan, 4x-vector aligned loop with reduction (`VPMINU`) and late exact-lane resolution.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strnlen-evex.S`
- Purpose: Binds EVEX256 config to shared strnlen EVEX base.
- Important symbols/configuration: `STRNLEN __strnlen_evex`.
- Dependencies: `x86-evex256-vecs.h`, `reg-macros.h`, `strnlen-evex-base.S`.
- Integration role: EVEX256 dispatch target.
- Risks: None beyond base/template correctness.
- Study notes: Implementation is in base file.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strnlen-evex512.S`
- Purpose: Binds EVEX512 config to shared strnlen EVEX base.
- Important symbols/configuration: `STRNLEN __strnlen_evex512`.
- Dependencies: `x86-evex512-vecs.h`, `reg-macros.h`, `strnlen-evex-base.S`.
- Integration role: EVEX512 dispatch target.
- Risks: Same as EVEX base; larger masks/lanes.
- Study notes: Wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strnlen-sse2.S`
- Purpose: SSE2 strnlen via existing `strlen-sse2` template.
- Important symbols/configuration: `STRNLEN __strnlen_sse2`, `AS_STRNLEN`, `STRLEN`.
- Dependencies: `strlen-sse2.S`.
- Integration role: Legacy/portable optimized variant.
- Risks: Template flag interactions.
- Study notes: No unique control logic here.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strnlen.c`
- Purpose: IFUNC dispatch unit for `strnlen`/`__strnlen`.
- Important symbols/configuration: `USE_EVEX512 1`, `ifunc-avx2.h`, weak alias `strnlen`.
- Dependencies: `<string.h>`, IFUNC macros.
- Integration role: Runtime selector wiring and symbol visibility/aliases.
- Risks: Hidden/weak alias mapping errors can affect ABI symbol resolution.
- Study notes: Explicitly redirects both public and internal symbol names.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strpbrk-generic.c`
- Purpose: Always-built generic `strpbrk` backend (`__strpbrk_generic`) for fallback.
- Important symbols/configuration: conditional build for libc or ISA>=2; redefines `libc_hidden_builtin_def`.
- Dependencies: `string/strpbrk.c`.
- Integration role: fallback used by SSE4 path and IFUNC selection.
- Risks: If not built, SSE4 fallback contract breaks.
- Study notes: This file is mainly build/link plumbing around generic C implementation.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strpbrk-sse4.c`
- Purpose: SSE4.2 `strpbrk` variant via `strcspn-sse4.c` specialization.
- Important symbols/configuration: `USE_AS_STRPBRK`, `STRCSPN_GENERIC __strpbrk_generic`, `STRCSPN STRPBRK`.
- Dependencies: `strcspn-sse4.c`.
- Integration role: Optimized candidate selected via IFUNC.
- Risks: Shared template between `strcspn`/`strpbrk` can be fragile if assumptions diverge.
- Study notes: Functionality piggybacks on SSE4.2 text-compare instruction flow.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strpbrk.c`
- Purpose: IFUNC redirection for `strpbrk`.
- Important symbols/configuration: `SYMBOL_NAME strpbrk`, includes `ifunc-sse4_2.h`.
- Dependencies: `<string.h>`, IFUNC macros.
- Integration role: Chooses SSE4.2 vs fallback path at runtime.
- Risks: Selector must align with availability of `__strpbrk_generic`.
- Study notes: Standard multiarch dispatch boilerplate.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strrchr-avx2-rtm.S`
- Purpose: RTM-tuned wrapper for AVX2 `strrchr`.
- Important symbols/configuration: `ZERO_UPPER_VEC_REGISTERS_RETURN_XTEST`, custom `SECTION(.avx.rtm)`, `VZEROUPPER_RETURN`.
- Dependencies: `strrchr-avx2.S`.
- Integration role: RTM-specific implementation variant.
- Risks: Correct TSX-aware vzeroupper behavior is critical for transactional regions.
- Study notes: Small config file; real algorithm in included AVX2 source.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strrchr-avx2.S`
- Purpose: AVX2 implementation for `strrchr`/`wcsrchr`.
- Important symbols/configuration: `USE_AS_WCSRCHR`, `CHAR_SIZE`, `VPBROADCAST`, `VPCMPEQ`, `VPMIN`, page-cross path, two-stage loop strategy (find EOS/matches).
- Dependencies: `isa-level.h`, `sysdep.h`, optional macros from RTM wrapper.
- Integration role: Primary AVX2 reverse-search engine for narrow/wide char.
- Risks: Complex “latest match before NUL” logic with delayed match testing; multiple fast paths and bitmask transforms (`blsmsk`) are bug-prone.
- Study notes: Key concept is scanning forward in vectors while preserving last in-bounds match before first NUL.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strrchr-evex-base.S`
- Purpose: Shared EVEX256/512 core for `strrchr`/`wcsrchr`.
- Important symbols/configuration: `VPCMP`+mask regs, `VPTESTN/VPTEST`, `SHIFT_R` abstraction, `CHAR_SIZE`, `CHAR_PER_VEC`, cross-page masked shift handling.
- Dependencies: EVEX vector config headers, `reg-macros.h`, `sysdep.h`.
- Integration role: Base template instantiated by EVEX256/512 wrappers.
- Risks: Mask-register heavy control flow, wide-char/non-wide-char bifurcation, and subtle carry/branch conditions (`KORTEST_M`) raise maintenance risk.
- Study notes: Compare with AVX2 version to understand EVEX-specific improvements (mask ops, avoiding vzeroupper).

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strrchr-evex.S`
- Purpose: EVEX256 binding for `strrchr`.
- Important symbols/configuration: `STRRCHR __strrchr_evex`.
- Dependencies: `x86-evex256-vecs.h`, `reg-macros.h`, `strrchr-evex-base.S`.
- Integration role: EVEX256 IFUNC target.
- Risks: Inherits base complexity.
- Study notes: Wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strrchr-evex512.S`
- Purpose: EVEX512 binding for `strrchr`.
- Important symbols/configuration: `STRRCHR __strrchr_evex512`.
- Dependencies: `x86-evex512-vecs.h`, `reg-macros.h`, `strrchr-evex-base.S`.
- Integration role: EVEX512 IFUNC target.
- Risks: Same as base, with wider masks.
- Study notes: Wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strrchr-sse2.S`
- Purpose: SSE2 implementation for `strrchr`/`wcsrchr`.
- Important symbols/configuration: `CHAR_SIZE`, `PCMPEQ`, `PMINU`, page-cross handling, dual-loop strategy with saved last-match vectors.
- Dependencies: `isa-level.h`, `sysdep.h`.
- Integration role: Baseline vectorized reverse-search implementation for ISA level 2.
- Risks: WCSRCHR path lacks SSE4 `pminud`, so it uses alternate zero-detect logic; correctness around match-vs-NUL ordering is sensitive.
- Study notes: Good reference for pre-AVX bitmask technique (`pmovmskb`, combine 2x16-byte lanes).

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strrchr.c`
- Purpose: IFUNC dispatcher for `strrchr` plus alias `rindex`.
- Important symbols/configuration: `USE_EVEX512 1`, `ifunc-avx2.h`, `weak_alias`.
- Dependencies: `<string.h>`, IFUNC framework.
- Integration role: Public symbol routing to best implementation.
- Risks: Alias and hidden symbol export consistency.
- Study notes: Straightforward dispatch unit.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strspn-generic.c`
- Purpose: Always-built generic fallback for `strspn`.
- Important symbols/configuration: `STRSPN __strspn_generic`, hidden builtin override.
- Dependencies: `string/strspn.c`.
- Integration role: Used by SSE4 implementation fallback and IFUNC.
- Risks: Missing build would break fallback assumptions.
- Study notes: Build-plumbing wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strspn-sse4.c`
- Purpose: SSE4.2 intrinsic implementation of `strspn`.
- Important symbols/configuration: uses `_mm_cmpistri` mode `0x12`, `__m128i_shift_right`, fallback to `__strspn_generic` when accept-set exceeds 16 bytes.
- Dependencies: `nmmintrin.h`, `varshift.h`, `__strspn_generic`.
- Integration role: Fast path for short accept-set tables with SSE4.2 string instructions.
- Risks: SSE4.2 control-flag semantics are subtle; if `a` has no NUL in first 16 and length>16, explicit fallback prevents wrong/slow behavior.
- Study notes: Critical idea is “accept-set must fit one XMM for this algorithm to be profitable/correct.”

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strspn.c`
- Purpose: IFUNC redirection for `strspn`.
- Important symbols/configuration: `SYMBOL_NAME strspn`, `ifunc-sse4_2.h`.
- Dependencies: `<string.h>`.
- Integration role: Runtime choose SSE4.2 or generic.
- Risks: Selector must match compiled variants.
- Study notes: Standard dispatcher.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strstr-sse2-unaligned.S`
- Purpose: SSE2 unaligned-load optimized `strstr`.
- Important symbols/configuration: probes first two needle bytes, large candidate bitmap scanning, fallback threshold branch to `__strstr_generic`, single-byte needle uses `DEFAULT_STRCHR`.
- Dependencies: `sysdep.h`, `strchr-isa-default-impl.h`, `__strstr_generic`.
- Integration role: Fast path used when CPU has fast unaligned loads.
- Risks: Extremely complex assembly with many candidate verification loops; high regression risk for boundary/cross-page handling.
- Study notes: Understand it as two-stage filter: vector candidate generation on first bytes, then scalar confirmation of remaining needle.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strstr.c`
- Purpose: Contains generic `strstr`, IFUNC selector, and exported alias wiring.
- Important symbols/configuration: includes `string/strstr.c`, selector checks `Fast_Unaligned_Load`, picks `__strstr_sse2_unaligned` or generic.
- Dependencies: `init-arch.h`, external symbols `__strstr_sse2_unaligned` and `__strstr_generic`.
- Integration role: Runtime dispatch and symbol exposure (`__libc_strstr`/`strstr`).
- Risks: Selector tied to architecture flag quality.
- Study notes: Unlike many wrappers, this file also compiles the generic implementation inline.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/varshift.c`
- Purpose: Defines lookup table used for variable byte-shift of XMM registers.
- Important symbols/configuration: `___m128i_shift_right[31]`, aligned 32.
- Dependencies: `stdint.h`, ISA-level build guard.
- Integration role: Data dependency for `varshift.h` helper used by SSE4 string routines.
- Risks: Table corruption/order bugs would silently mis-shift data.
- Study notes: First 16 entries are 0..15, remainder -1 to zero-fill via `pshufb` mask behavior.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/varshift.h`
- Purpose: Inline helper `__m128i_shift_right` using `pshufb` + lookup table.
- Important symbols/configuration: `extern ___m128i_shift_right`, `_mm_shuffle_epi8`.
- Dependencies: `tmmintrin.h`, `varshift.c` table symbol.
- Integration role: Utility used by SSE4.2 implementations needing variable alignment without scalar loads.
- Risks: Requires SSSE3 (`pshufb`); consumers must ensure ISA compatibility.
- Study notes: Mechanically performs logical right byte shift within 128-bit lane.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcpcpy-avx2.S`
- Purpose: Wide-char pointer-returning copy (`wcpcpy`) via AVX2 strcpy template.
- Important symbols/configuration: `USE_AS_STPCPY`, `USE_AS_WCSCPY`, `STRCPY WCPCPY`.
- Dependencies: `strcpy-avx2.S`.
- Integration role: AVX2 specialization target.
- Risks: Template-mode coupling.
- Study notes: Thin wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcpcpy-evex.S`
- Purpose: EVEX `wcpcpy` wrapper.
- Important symbols/configuration: same mode flags as AVX2 wrapper.
- Dependencies: `strcpy-evex.S`.
- Integration role: EVEX specialization target.
- Risks: None beyond base template.
- Study notes: Thin wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcpcpy-generic.c`
- Purpose: Generic `wcpcpy` implementation binding.
- Important symbols/configuration: `WCPCPY __wcpcpy_generic`.
- Dependencies: `wcsmbs/wcpcpy.c`.
- Integration role: Fallback implementation compiled for ISA>=2 path.
- Risks: Comment references `strspn-sse4` fallback pattern; likely copy-paste comment noise.
- Study notes: Generic behavior comes entirely from included C file.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcpcpy.c`
- Purpose: IFUNC dispatcher for `wcpcpy`.
- Important symbols/configuration: `SYMBOL_NAME wcpcpy`, `ifunc-wcs.h`, weak alias to public `wcpcpy`.
- Dependencies: `<wchar.h>`, `init-arch.h`.
- Integration role: Runtime wide-char copy variant selection.
- Risks: Internal/public alias consistency.
- Study notes: Standard wide-char dispatch unit.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcpncpy-avx2.S`
- Purpose: AVX2 wrapper for `wcpncpy`.
- Important symbols/configuration: `USE_AS_WCSCPY`, `USE_AS_STPCPY`, `STRNCPY WCPNCPY`.
- Dependencies: `strncpy-avx2.S`.
- Integration role: AVX2 bounded wide-char copy with end-pointer return.
- Risks: Inherited from shared template.
- Study notes: Wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcpncpy-evex.S`
- Purpose: EVEX wrapper for `wcpncpy`.
- Important symbols/configuration: same as AVX2 wrapper.
- Dependencies: `strncpy-evex.S`.
- Integration role: EVEX bounded wide-char copy end-pointer variant.
- Risks: Same inherited complexity as `strncpy-evex`.
- Study notes: Wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcpncpy-generic.c`
- Purpose: Generic `wcpncpy` binding.
- Important symbols/configuration: `WCPNCPY __wcpncpy_generic`.
- Dependencies: `wcsmbs/wcpncpy.c`.
- Integration role: Fallback.
- Risks: None obvious.
- Study notes: Included C implementation provides logic.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcpncpy.c`
- Purpose: IFUNC dispatch for `wcpncpy`.
- Important symbols/configuration: `SYMBOL_NAME wcpncpy`, `ifunc-wcs.h`, weak alias.
- Dependencies: `<wchar.h>`, `init-arch.h`.
- Integration role: Runtime selector glue.
- Risks: Standard selector/list alignment.
- Study notes: Boilerplate.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscat-avx2.S`
- Purpose: AVX2 `wcscat` wrapper using strcpy template in concat mode.
- Important symbols/configuration: `USE_AS_WCSCPY`, `USE_AS_STRCAT`, `STRCPY WCSCAT`.
- Dependencies: `strcpy-avx2.S`.
- Integration role: AVX2 concat variant.
- Risks: Concat mode depends on template’s scan-for-end correctness.
- Study notes: Wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscat-evex.S`
- Purpose: EVEX `wcscat` wrapper.
- Important symbols/configuration: same mode flags as AVX2.
- Dependencies: `strcpy-evex.S`.
- Integration role: EVEX concat variant.
- Risks: Inherited from template.
- Study notes: Wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscat-generic.c`
- Purpose: Generic `wcscat` fallback binding.
- Important symbols/configuration: `WCSCAT __wcscat_generic`.
- Dependencies: `wcsmbs/wcscat.c`.
- Integration role: Baseline implementation.
- Risks: None notable.
- Study notes: Simple include wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscat.c`
- Purpose: IFUNC dispatcher for `wcscat`.
- Important symbols/configuration: `SYMBOL_NAME wcscat`, `ifunc-wcs.h`, weak alias.
- Dependencies: `<wchar.h>`, `init-arch.h`.
- Integration role: Runtime selection across generic/AVX2/EVEX.
- Risks: Same as other dispatch units.
- Study notes: Standard pattern.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcschr-avx2-rtm.S`
- Purpose: RTM AVX2 wrapper for `wcschr`.
- Important symbols/configuration: `STRCHR __wcschr_avx2_rtm`, `USE_AS_WCSCHR`.
- Dependencies: `strchr-avx2-rtm.S`.
- Integration role: RTM wide-char search variant.
- Risks: Selector and section compatibility.
- Study notes: Wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcschr-avx2.S`
- Purpose: AVX2 wrapper for `wcschr`.
- Important symbols/configuration: `STRCHR WCSCHR`, `USE_AS_WCSCHR`.
- Dependencies: `strchr-avx2.S`.
- Integration role: Main AVX2 wide-char search variant.
- Risks: Inherited template complexity.
- Study notes: Wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcschr-evex.S`
- Purpose: EVEX wrapper for `wcschr`.
- Important symbols/configuration: `STRCHR WCSCHR`, `USE_AS_WCSCHR`.
- Dependencies: `strchr-evex.S`.
- Integration role: EVEX wide-char search variant.
- Risks: None beyond template.
- Study notes: Wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcschr-evex512.S`
- Purpose: EVEX512 wrapper for `wcschr`.
- Important symbols/configuration: `USE_WIDE_CHAR 1`, `STRCHR WCSCHR`.
- Dependencies: `strchr-evex512.S`.
- Integration role: EVEX512 specialized wide-char search.
- Risks: Wide-char mode correctness relies on template macros.
- Study notes: Wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcschr-sse2.S`
- Purpose: SSE2 implementation for `wcschr`.
- Important symbols/configuration: probes cache-line crossing, uses `pcmpeqd`/`pmovmskb`, loop unrolled by 4 loads.
- Dependencies: `isa-level.h`, `sysdep.h`.
- Integration role: baseline vectorized wide-char `strchr`.
- Risks: Cache-line/page assumptions and shifted masks in unaligned path are subtle.
- Study notes: Returns first of either target char or NUL; if NUL comes earlier, returns null pointer.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcschr.c`
- Purpose: IFUNC dispatcher for `wcschr`/`__wcschr`.
- Important symbols/configuration: `ifunc-avx2.h`, weak aliases and hidden internal versions.
- Dependencies: `<wchar.h>`.
- Integration role: runtime wide-char char-search selection.
- Risks: dual symbol (`wcschr` and `__wcschr`) mapping complexity.
- Study notes: Normal glibc multi-symbol dispatch pattern.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscmp-avx2-rtm.S`
- Purpose: RTM AVX2 wrapper for `wcscmp`.
- Important symbols/configuration: `USE_AS_WCSCMP 1`.
- Dependencies: `strcmp-avx2-rtm.S`.
- Integration role: RTM optimized wide-char compare variant.
- Risks: Inherited.
- Study notes: Wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscmp-avx2.S`
- Purpose: AVX2 wrapper for `wcscmp`.
- Important symbols/configuration: `USE_AS_WCSCMP 1`.
- Dependencies: `strcmp-avx2.S`.
- Integration role: AVX2 compare variant.
- Risks: Inherited.
- Study notes: Wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscmp-evex.S`
- Purpose: EVEX wrapper for `wcscmp`.
- Important symbols/configuration: `USE_AS_WCSCMP 1`.
- Dependencies: `strcmp-evex.S`.
- Integration role: EVEX compare variant.
- Risks: Inherited.
- Study notes: Wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscmp-sse2.S`
- Purpose: Large handcrafted SSE2 `wcscmp` implementation.
- Important symbols/configuration: many alignment-pair entry paths (`continue_*` labels), compares 64-byte chunks, detects NUL with `pcmpeqd`, signed compare result handling.
- Dependencies: `isa-level.h`, `sysdep.h`, `strcmp-naming.h`.
- Integration role: non-AVX baseline optimized `wcscmp`.
- Risks: Extremely complex alignment matrix and duplicated blocks; high maintainability risk, potential edge-case bugs difficult to reason about.
- Study notes: Performance design favors alignment-specialized hot loops over compactness; use targeted tests for all alignment combinations and first-difference positions.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscmp.c`
- Purpose: IFUNC dispatcher for `wcscmp`.
- Important symbols/configuration: `SYMBOL_NAME wcscmp`, `ifunc-avx2.h`, weak alias.
- Dependencies: `<wchar.h>`.
- Integration role: runtime selection among generic/SSE2/AVX2/EVEX.
- Risks: Usual selector/list consistency.
- Study notes: Boilerplate.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscpy-avx2.S`
- Purpose: AVX2 wrapper for `wcscpy`.
- Important symbols/configuration: `USE_AS_WCSCPY`, `STRCPY WCSCPY`.
- Dependencies: `strcpy-avx2.S`.
- Integration role: AVX2 copy variant.
- Risks: Inherited template risk.
- Study notes: Thin wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscpy-evex.S`
- Purpose: EVEX wrapper for `wcscpy`.
- Important symbols/configuration: `USE_AS_WCSCPY`, `STRCPY WCSCPY`.
- Dependencies: `strcpy-evex.S`.
- Integration role: EVEX copy variant.
- Risks: Inherited.
- Study notes: Wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscpy-generic.c`
- Purpose: Generic `wcscpy` binding.
- Important symbols/configuration: `WCSCPY __wcscpy_generic`.
- Dependencies: `wcsmbs/wcscpy.c`.
- Integration role: fallback.
- Risks: None notable.
- Study notes: Include wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscpy-ssse3.S`
- Purpose: SSSE3 optimized `wcscpy` with alignment-aware palignr pipelines.
- Important symbols/configuration: multiple alignment-specific loops (`Shl4/8/12`, `Align16Both`), 64-byte blocks with zero detection by `pminub`/`pcmpeqd`.
- Dependencies: `isa-level.h`, `sysdep.h`.
- Integration role: mid-tier optimized variant used when AVX2/EVEX not selected.
- Risks: Complex control flow and many copy-exit paths increase bug risk for short tails and misalignment transitions.
- Study notes: Key technique is source/dest alignment reconciliation then streaming aligned stores with periodic NUL detection.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcscpy.c`
- Purpose: Custom IFUNC selector for `wcscpy` choosing evex/avx2/ssse3/generic.
- Important symbols/configuration: explicit feature checks (`AVX2`, `BMI2`, `AVX512VL/BW`, `Prefer_No_VZEROUPPER`, `SSSE3`), `OPTIMIZE(...)` symbols.
- Dependencies: `init-arch.h`, declared optimized symbols.
- Integration role: More nuanced selector than generic `ifunc-wcs.h`.
- Risks: Feature predicate typo risk (notably macro invocation formatting), and architecture preference heuristics may become stale.
- Study notes: Selector intentionally avoids AVX2 on CPUs preferring no-vzeroupper path behavior.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcslen-avx2-rtm.S`
- Purpose: RTM AVX2 `wcslen` wrapper.
- Important symbols/configuration: `STRLEN __wcslen_avx2_rtm`, `USE_AS_WCSLEN`.
- Dependencies: `strlen-avx2-rtm.S`.
- Integration role: RTM variant.
- Risks: Inherited.
- Study notes: Wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcslen-avx2.S`
- Purpose: AVX2 `wcslen` wrapper.
- Important symbols/configuration: `STRLEN WCSLEN`, `USE_AS_WCSLEN`.
- Dependencies: `strlen-avx2.S`.
- Integration role: AVX2 variant.
- Risks: Inherited.
- Study notes: Wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcslen-evex.S`
- Purpose: EVEX `wcslen` wrapper.
- Important symbols/configuration: `STRLEN WCSLEN`, `USE_AS_WCSLEN`.
- Dependencies: `strlen-evex.S`.
- Integration role: EVEX variant.
- Risks: Inherited.
- Study notes: Wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcslen-evex512.S`
- Purpose: EVEX512 `wcslen` wrapper.
- Important symbols/configuration: same as EVEX wrapper with 512-bit include.
- Dependencies: `strlen-evex512.S`.
- Integration role: EVEX512 variant.
- Risks: Inherited.
- Study notes: Wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcslen-sse2.S`
- Purpose: SSE2 vectorized `wcslen`.
- Important symbols/configuration: initial scalar probes for first 8 wchar, then iterative `pcmpeqd` scans with 64-byte loops and masked-exit decoding.
- Dependencies: `isa-level.h`, `sysdep.h`.
- Integration role: baseline optimized wide-char length computation.
- Risks: Exit decoding via mask nibble checks is compact but non-obvious; easy to break with refactors.
- Study notes: Distinct from generic strlen templates; explicitly optimized for 4-byte wchar_t.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcslen-sse4_1.S`
- Purpose: SSE4.1 wrapper for `wcslen` using `strlen-sse2` template machinery.
- Important symbols/configuration: `AS_WCSLEN`, `SECTION .sse4.1`.
- Dependencies: `strlen-sse2.S`.
- Integration role: additional dispatch option.
- Risks: Naming/section consistency with selector.
- Study notes: Template-based, not standalone logic.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcslen.c`
- Purpose: IFUNC dispatcher for `wcslen`.
- Important symbols/configuration: `ifunc-wcslen.h`, weak alias.
- Dependencies: `<wchar.h>`.
- Integration role: runtime selection across wide-char length implementations.
- Risks: standard selector sync.
- Study notes: concise dispatcher.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsncat-avx2.S`
- Purpose: AVX2 wrapper for `wcsncat`.
- Important symbols/configuration: `USE_AS_WCSCPY`, `USE_AS_STRCAT`, `STRNCAT WCSNCAT`.
- Dependencies: `strncat-avx2.S`.
- Integration role: AVX2 bounded concat variant.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsncat-evex.S`
- Purpose: EVEX wrapper for `wcsncat`.
- Important symbols/configuration: same mode flags as AVX2.
- Dependencies: `strncat-evex.S`.
- Integration role: EVEX bounded concat variant.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsncat-generic.c`
- Purpose: Generic `wcsncat` binding.
- Important symbols/configuration: `WCSNCAT __wcsncat_generic`.
- Dependencies: `wcsmbs/wcsncat.c`.
- Integration role: fallback.
- Risks: none notable.
- Study notes: include wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsncat.c`
- Purpose: IFUNC dispatch for `wcsncat`.
- Important symbols/configuration: `SYMBOL_NAME wcsncat`, `ifunc-wcs.h`.
- Dependencies: `<wchar.h>`.
- Integration role: runtime selector.
- Risks: standard.
- Study notes: boilerplate.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsncmp-avx2-rtm.S`
- Purpose: RTM wrapper for `wcsncmp`.
- Important symbols/configuration: `USE_AS_STRNCMP`, `USE_AS_WCSCMP`.
- Dependencies: `strcmp-avx2-rtm.S`.
- Integration role: RTM bounded wide-char compare.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsncmp-avx2.S`
- Purpose: AVX2 wrapper for `wcsncmp`.
- Important symbols/configuration: `USE_AS_STRNCMP`, `USE_AS_WCSCMP`.
- Dependencies: `strcmp-avx2.S`.
- Integration role: AVX2 bounded compare variant.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsncmp-evex.S`
- Purpose: EVEX wrapper for `wcsncmp`.
- Important symbols/configuration: same mode flags.
- Dependencies: `strcmp-evex.S`.
- Integration role: EVEX bounded compare.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsncmp-generic.c`
- Purpose: Generic `wcsncmp` binding.
- Important symbols/configuration: `WCSNCMP __wcsncmp_generic`.
- Dependencies: `wcsmbs/wcsncmp.c`.
- Integration role: fallback implementation.
- Risks: none visible.
- Study notes: include wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsncmp.c`
- Purpose: IFUNC dispatch unit for `wcsncmp`.
- Important symbols/configuration: redirects both `wcsncmp` and `__wcsncmp`, sets `GENERIC generic`, includes `ifunc-avx2.h`.
- Dependencies: `<wchar.h>`.
- Integration role: runtime selection.
- Risks: fewer aliases/hiding than some peers; ensure ABI expectations.
- Study notes: no explicit weak alias in this file snippet.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsncpy-avx2.S`
- Purpose: AVX2 wrapper for `wcsncpy`.
- Important symbols/configuration: `USE_AS_WCSCPY`, `STRNCPY WCSNCPY`.
- Dependencies: `strncpy-avx2.S`.
- Integration role: AVX2 bounded wide-char copy.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsncpy-evex.S`
- Purpose: EVEX wrapper for `wcsncpy`.
- Important symbols/configuration: same as AVX2 wrapper.
- Dependencies: `strncpy-evex.S`.
- Integration role: EVEX bounded copy variant.
- Risks: inherited, especially zero-fill semantics.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsncpy-generic.c`
- Purpose: Generic `wcsncpy` binding.
- Important symbols/configuration: `WCSNCPY __wcsncpy_generic`.
- Dependencies: `wcsmbs/wcsncpy.c`.
- Integration role: fallback.
- Risks: none notable.
- Study notes: include wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsncpy.c`
- Purpose: IFUNC dispatcher for `wcsncpy`.
- Important symbols/configuration: `SYMBOL_NAME wcsncpy`, `ifunc-wcs.h`, weak alias.
- Dependencies: `<wchar.h>`, `init-arch.h`.
- Integration role: runtime selection.
- Risks: standard.
- Study notes: boilerplate.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsnlen-avx2-rtm.S`
- Purpose: RTM AVX2 wrapper for `wcsnlen`.
- Important symbols/configuration: `USE_AS_WCSLEN`, `USE_AS_STRNLEN`.
- Dependencies: `strlen-avx2-rtm.S`.
- Integration role: RTM bounded wide-length variant.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsnlen-avx2.S`
- Purpose: AVX2 wrapper for `wcsnlen`.
- Important symbols/configuration: `STRLEN WCSNLEN`, dual mode defines.
- Dependencies: `strlen-avx2.S`.
- Integration role: AVX2 bounded wide-length variant.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsnlen-evex.S`
- Purpose: EVEX wrapper for `wcsnlen`.
- Important symbols/configuration: `STRNLEN WCSNLEN`, `USE_AS_WCSLEN`.
- Dependencies: `strnlen-evex.S`.
- Integration role: EVEX bounded wide-length variant.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsnlen-evex512.S`
- Purpose: EVEX512 wrapper for `wcsnlen`.
- Important symbols/configuration: same macro mode as EVEX wrapper.
- Dependencies: `strnlen-evex512.S`.
- Integration role: EVEX512 bounded wide-length variant.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsnlen-generic.c`
- Purpose: Generic `wcsnlen` implementation binding.
- Important symbols/configuration: `WCSNLEN __wcsnlen_generic`, includes `wcsmbs/wcsnlen.c`.
- Dependencies: `<wchar.h>`.
- Integration role: baseline bounded wide-length.
- Risks: `extern __wcsnlen_generic` self-reference pattern is unusual but standard in glibc include model.
- Study notes: logic in included C source, not here.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsnlen-sse4_1.S`
- Purpose: SSE4.1 wrapper for `wcsnlen` using `strlen-sse2` template.
- Important symbols/configuration: `AS_WCSLEN`, `AS_STRNLEN`, `OVERFLOW_STRLEN __wcslen_sse4_1`.
- Dependencies: `strlen-sse2.S`.
- Integration role: bounded length variant with shared core.
- Risks: overflow fallback symbol must stay valid.
- Study notes: wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsnlen.c`
- Purpose: IFUNC dispatcher for `wcsnlen`.
- Important symbols/configuration: `GENERIC generic`, `ifunc-wcslen.h`, weak alias.
- Dependencies: `<wchar.h>`.
- Integration role: runtime variant selection.
- Risks: selector/list alignment.
- Study notes: standard.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsrchr-avx2-rtm.S`
- Purpose: RTM AVX2 wrapper for `wcsrchr`.
- Important symbols/configuration: `USE_AS_WCSRCHR`.
- Dependencies: `strrchr-avx2-rtm.S`.
- Integration role: RTM wide reverse-char search.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsrchr-avx2.S`
- Purpose: AVX2 wrapper for `wcsrchr`.
- Important symbols/configuration: `STRRCHR WCSRCHR`, `USE_AS_WCSRCHR`.
- Dependencies: `strrchr-avx2.S`.
- Integration role: AVX2 wide reverse-char search.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsrchr-evex.S`
- Purpose: EVEX wrapper for `wcsrchr`.
- Important symbols/configuration: `USE_AS_WCSRCHR`, `USE_WIDE_CHAR`.
- Dependencies: `strrchr-evex.S`.
- Integration role: EVEX wide reverse-char search.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsrchr-evex512.S`
- Purpose: EVEX512 wrapper path for `wcsrchr`.
- Important symbols/configuration: sets `USE_AS_WCSRCHR`, `USE_WIDE_CHAR`, includes evex512 vec/reg headers then `strrchr-evex512.S`.
- Dependencies: `x86-evex512-vecs.h`, `reg-macros.h`, `strrchr-evex512.S`.
- Integration role: 512-bit wide reverse-char search target.
- Risks: Slightly unusual include stack could confuse audit/tracing.
- Study notes: Final logic still originates from shared EVEX base.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsrchr-sse2.S`
- Purpose: SSE2 wrapper for `wcsrchr` using generic `strrchr-sse2` core.
- Important symbols/configuration: `NO_PMINU 1`, `USE_AS_WCSRCHR`.
- Dependencies: `strrchr-sse2.S`.
- Integration role: baseline wide reverse-char search.
- Risks: `NO_PMINU` path may have different performance/logic behavior.
- Study notes: Wrapper-only configuration.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wcsrchr.c`
- Purpose: IFUNC dispatcher for `wcsrchr`.
- Important symbols/configuration: `SYMBOL_NAME wcsrchr`, `ifunc-avx2.h`.
- Dependencies: `<wchar.h>`.
- Integration role: runtime selection.
- Risks: no weak alias here in snippet; ensure expected exported symbols elsewhere.
- Study notes: standard dispatcher.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemchr-avx2-rtm.S`
- Purpose: RTM AVX2 wrapper for `wmemchr`.
- Important symbols/configuration: `MEMCHR __wmemchr_avx2_rtm`, `USE_AS_WMEMCHR`.
- Dependencies: `memchr-avx2-rtm.S`.
- Integration role: RTM variant.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemchr-avx2.S`
- Purpose: AVX2 wrapper for `wmemchr`.
- Important symbols/configuration: `MEMCHR WMEMCHR`, `USE_AS_WMEMCHR`.
- Dependencies: `memchr-avx2.S`.
- Integration role: AVX2 wide-memory search.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemchr-evex-rtm.S`
- Purpose: RTM EVEX wrapper for `wmemchr`.
- Important symbols/configuration: `MEMCHR __wmemchr_evex_rtm`, `USE_AS_WMEMCHR`.
- Dependencies: `memchr-evex-rtm.S`.
- Integration role: EVEX+RTM variant.
- Risks: selector compatibility.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemchr-evex.S`
- Purpose: EVEX wrapper for `wmemchr`.
- Important symbols/configuration: `MEMCHR WMEMCHR`, `USE_AS_WMEMCHR`.
- Dependencies: `memchr-evex.S`.
- Integration role: EVEX wide-memory search.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemchr-evex512.S`
- Purpose: EVEX512 wrapper for `wmemchr`.
- Important symbols/configuration: `USE_WIDE_CHAR 1`.
- Dependencies: `memchr-evex512.S`.
- Integration role: 512-bit wide-memory search.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemchr-sse2.S`
- Purpose: SSE2 wrapper for `wmemchr`.
- Important symbols/configuration: `USE_AS_WMEMCHR`.
- Dependencies: `memchr-sse2.S`.
- Integration role: baseline wide-memory search variant.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemchr.c`
- Purpose: IFUNC dispatcher for `wmemchr`/`__wmemchr`.
- Important symbols/configuration: uses `ifunc-evex.h`, weak alias and hidden symbols for both internal/public.
- Dependencies: `<wchar.h>`.
- Integration role: runtime selection with EVEX-aware policy.
- Risks: dual hidden symbol exports increase ABI bookkeeping complexity.
- Study notes: differs from AVX2-based selectors by using EVEX-specific header.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemcmp-avx2-movbe-rtm.S`
- Purpose: RTM AVX2+MOVBE wrapper for `wmemcmp`.
- Important symbols/configuration: `MEMCMP __wmemcmp_avx2_movbe_rtm`, `USE_AS_WMEMCMP`.
- Dependencies: `memcmp-avx2-movbe-rtm.S`.
- Integration role: RTM variant for wide-memory compare.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemcmp-avx2-movbe.S`
- Purpose: AVX2+MOVBE wrapper for `wmemcmp`.
- Important symbols/configuration: `MEMCMP WMEMCMP`, `USE_AS_WMEMCMP`.
- Dependencies: `memcmp-avx2-movbe.S`.
- Integration role: main optimized wide-memory compare on AVX2 class CPUs.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemcmp-evex-movbe.S`
- Purpose: EVEX+MOVBE wrapper for `wmemcmp`.
- Important symbols/configuration: `MEMCMP WMEMCMP`, `USE_AS_WMEMCMP`.
- Dependencies: `memcmp-evex-movbe.S`.
- Integration role: EVEX wide-memory compare target.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemcmp-sse2.S`
- Purpose: SSE2 wrapper for `wmemcmp`.
- Important symbols/configuration: `MEMCMP WMEMCMP`, `USE_AS_WMEMCMP`.
- Dependencies: `memcmp-sse2.S`.
- Integration role: baseline optimized variant.
- Risks: inherited.
- Study notes: wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemcmp.c`
- Purpose: IFUNC dispatcher for `wmemcmp`.
- Important symbols/configuration: `SYMBOL_NAME wmemcmp`, `ifunc-memcmp.h`, weak alias.
- Dependencies: `<wchar.h>`.
- Integration role: runtime selection across compare variants.
- Risks: ensure `__wmemcmp` symbol provided by selected implementation set.
- Study notes: concise dispatcher.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemset.c`
- Purpose: IFUNC dispatcher for `wmemset`/`__wmemset`.
- Important symbols/configuration: `SYMBOL_NAME wmemset`, `ifunc-wmemset.h`, weak alias, hidden exports for shared libc.
- Dependencies: `<wchar.h>`.
- Integration role: runtime selection for wide-memory set.
- Risks: ABI exposure for both `__wmemset` and `wmemset` must remain consistent.
- Study notes: selector logic is external in header.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemset_chk-nonshared.S`
- Purpose: Non-shared fallback inclusion for fortified `wmemset_chk`.
- Important symbols/configuration: guarded by `IS_IN(libc) && !SHARED`.
- Dependencies: `sysdeps/x86_64/wmemset_chk.S`.
- Integration role: provides non-DSO build path implementation.
- Risks: build-configuration dependent behavior; missing include would break static/nonshared builds.
- Study notes: tiny build glue.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/wmemset_chk.c`
- Purpose: Shared-lib IFUNC dispatcher for `__wmemset_chk`.
- Important symbols/configuration: `SYMBOL_NAME wmemset_chk`, `ifunc-wmemset.h`, hidden alias export.
- Dependencies: `<wchar.h>`.
- Integration role: fortified variant runtime dispatch in shared libc.
- Risks: split shared/nonshared logic across two files can drift.
- Study notes: only active when `SHARED` is defined.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/x86-avx-rtm-vecs.h`
- Purpose: Common AVX+RTM vector macro config.
- Important symbols/configuration: `COND_VZEROUPPER_XTEST`, `ZERO_UPPER_VEC_REGISTERS_RETURN_XTEST`, `USE_WITH_RTM`, section suffix `.avx.rtm`.
- Dependencies: `x86-avx-vecs.h`.
- Integration role: Enables RTM-safe behavior across AVX asm templates.
- Risks: wrong vzeroupper policy can hurt TSX transactions or correctness with state transitions.
- Study notes: extends AVX config rather than redefining full vector model.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/x86-avx-vecs.h`
- Purpose: Common AVX2 vector config macros for templates.
- Important symbols/configuration: `VEC_SIZE 32`, `USE_WITH_AVX2`, `MOV_SIZE 4`, `RET_SIZE 4`, `VZEROUPPER vzeroupper`, `VMOVU/VMOVA/VMOVNT`.
- Dependencies: `x86-vec-macros.h`.
- Integration role: foundational include for AVX2 string/memory asm files.
- Risks: Macro contract changes ripple across many implementations.
- Study notes: defines register family mapping (`VMM_any_ymm`) and section suffix `.avx`.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/x86-evex-vecs-common.h`
- Purpose: Shared EVEX macro config for both 256 and 512-bit variants.
- Important symbols/configuration: `MOV_SIZE 6`, no `vzeroupper`, `VMOVU vmovdqu64`, high-register mappings (`xmm16+`, `ymm16+`, `zmm16+`).
- Dependencies: `x86-vec-macros.h`.
- Integration role: base for EVEX vector specialization headers.
- Risks: EVEX encoding assumptions and register usage must match assembler/toolchain support.
- Study notes: centralizes EVEX-specific instruction and register conventions.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/x86-evex256-vecs.h`
- Purpose: EVEX256 specialization header.
- Important symbols/configuration: `VEC_SIZE 32`, `USE_WITH_EVEX256`, default section `.evex`, `VMM VMM_256`.
- Dependencies: `x86-evex-vecs-common.h`.
- Integration role: selected by EVEX256 implementation wrappers.
- Risks: multiple vec-config include guard (`#error`) prevents accidental double config.
- Study notes: thin specialization layer.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/x86-evex512-vecs.h`
- Purpose: EVEX512 specialization header.
- Important symbols/configuration: `VEC_SIZE 64`, `USE_WITH_EVEX512`, section `.evex512`, `VMM VMM_512`.
- Dependencies: `x86-evex-vecs-common.h`.
- Integration role: selected by EVEX512 wrappers.
- Risks: wider vector assumptions affect mask widths and shift handling in templates.
- Study notes: thin specialization layer.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/x86-sse2-vecs.h`
- Purpose: SSE2 vector config macros.
- Important symbols/configuration: `VEC_SIZE 16`, `USE_WITH_SSE2`, `MOV_SIZE 3`, no `vzeroupper`, `VMOVU movups`, `VMOVA movaps`.
- Dependencies: `x86-vec-macros.h`.
- Integration role: base config for SSE2 template implementations.
- Risks: section defaults to plain `.text`; must align with dispatch expectations.
- Study notes: baseline vector model for legacy SIMD paths.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/x86-vec-macros.h`
- Purpose: Shared register-name macro indirection across SSE/AVX/EVEX templates.
- Important symbols/configuration: `VMM_any_{xmm,ymm,zmm}`, `VMM_hi_*` mappings to high registers (`xmm16..xmm31`, etc.), `PRIMITIVE_VMM`.
- Dependencies: requires `VEC_SIZE` defined by a vector config header.
- Integration role: Enables one template to target different encodings/register banks via macros.
- Risks: Mis-mapping here would globally break assembled code generation.
- Study notes: foundational metaprogramming layer for multiarch asm reuse.

