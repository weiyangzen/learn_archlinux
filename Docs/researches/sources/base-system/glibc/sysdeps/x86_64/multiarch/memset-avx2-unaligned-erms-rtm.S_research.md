# Research: sources/base-system/glibc/sysdeps/x86_64/multiarch/memset-avx2-unaligned-erms-rtm.S

Source group: `group-003257-fb623ef4dd59`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memrchr-avx2.S`
- **Purpose:** AVX2 `memrchr` implementation scanning backward for last byte match within `len`.
- **Key symbols/config:** `MEMRCHR` (default `__memrchr_avx2`), `VEC_SIZE=32`, `PAGE_SIZE=4096`, `VZEROUPPER`, many hot-path labels (`more_1x_vec`, `more_4x_vec`, `page_cross`).
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`, glibc vector-return macros.
- **Integration role:** One multiarch backend selected by IFUNC for capable CPUs.
- **Risks:** Complex page-cross masking/offset math; tight alignment/code-size tuning makes edits easy to regress.
- **Study notes:** Read by phases: first-vector fast path, 2x/4x expansion, page-cross fallback, then loop exit reconstruction via `lzcnt/bsr`.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memrchr-evex.S`
- **Purpose:** EVEX (256-bit) `memrchr` backend using mask registers.
- **Key symbols/config:** `MEMRCHR=__memrchr_evex`, `VMATCH`, `VEC_SIZE` from `x86-evex256-vecs.h`, `KMOV/KORTEST` via `reg-macros.h`.
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`, `x86-evex256-vecs.h`, `reg-macros.h`.
- **Integration role:** ISA level 4 optimized alternative; similar algorithmic structure to AVX2 but mask-centric.
- **Risks:** Conditional behavior for `VEC_SIZE==32/64` and cross-page shift logic are subtle.
- **Study notes:** Track mask lifecycle (`k0..k4` -> GPR) and how first-hit position is derived for each lane block.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memrchr-sse2.S`
- **Purpose:** SSE2 `memrchr` fallback (16-byte vectors).
- **Key symbols/config:** `MEMRCHR=__memrchr_sse2`, `VEC_SIZE=16`, hot path intentionally permits initial load before zero-length check (except page-cross case).
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`.
- **Integration role:** Baseline vectorized backend for lower ISA tiers.
- **Risks:** Reliance on safe first load assumption and many length-adjusted return paths.
- **Study notes:** Compare with AVX2 version to see same control strategy scaled down to SSE2 ops (`pcmpeqb`/`pmovmskb`).

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memrchr.c`
- **Purpose:** IFUNC redirection unit for `memrchr`.
- **Key symbols/config:** `SYMBOL_NAME memrchr`, includes `ifunc-avx2.h`, defines redirected `__memrchr`.
- **Dependencies:** `<string.h>`, IFUNC helper header.
- **Integration role:** Runtime dispatch glue between public API and ISA-specific implementations.
- **Risks:** IFUNC list/selector drift if new backends are added but not registered.
- **Study notes:** Pair with `ifunc-impl-list.c` and selector headers when auditing dispatch coverage.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memset-avx2-unaligned-erms-rtm.S`
- **Purpose:** RTM-flavored AVX2 `memset` entry wrapper.
- **Key symbols/config:** Sets `MEMSET_SYMBOL/WMEMSET_SYMBOL` suffix `_avx2_*_rtm`, includes RTM vector config.
- **Dependencies:** `x86-avx-rtm-vecs.h`, `memset-avx2-unaligned-erms.S`.
- **Integration role:** Thin specialization layer selecting RTM-safe symbol names/section behavior.
- **Risks:** Wrapper itself low risk; correctness lives in included shared template.
- **Study notes:** Treat as naming/config shim, not algorithm source.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memset-avx2-unaligned-erms.S`
- **Purpose:** AVX2 specialization of generic unaligned+ERMS memset template.
- **Key symbols/config:** `USE_WITH_AVX2`, AVX2 broadcast macros, symbol naming macros, `USE_XMM_LESS_VEC`.
- **Dependencies:** `<isa-level.h>`, `x86-avx-vecs.h`, `memset-vec-unaligned-erms.S`.
- **Integration role:** Configures template for AVX2 instruction forms and symbol suffixing.
- **Risks:** Macro contract mismatch with template can silently alter codegen.
- **Study notes:** Read with template open; this file is mostly policy knobs.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memset-avx512-no-vzeroupper.S`
- **Purpose:** Dedicated AVX512 memset tuned for KNL-style behavior, explicitly no `vzeroupper`.
- **Key symbols/config:** `MEMSET`/`MEMSET_CHK`, size-tiered paths (`<16`, `<64`, `<512`, `>=1024`, large NT loop), thresholds via `__x86_shared_cache_size_half`.
- **Dependencies:** `<sysdep.h>`, `<isa-level.h>`, `asm-syntax.h`.
- **Integration role:** Alternative high-end backend with direct algorithm (not template-based).
- **Risks:** Non-temporal path and alignment assumptions are performance-sensitive; architecture-specific tuning may age.
- **Study notes:** Good reference for explicit size-bucket strategy and NT-store fencing.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memset-avx512-unaligned-erms.S`
- **Purpose:** AVX512 template configuration for unaligned+ERMS memset/wmemset.
- **Key symbols/config:** `USE_WITH_AVX512`, broadcast-to-`VMM(0)` macros, `USE_LESS_VEC_MASK_STORE`.
- **Dependencies:** `<isa-level.h>`, `x86-evex512-vecs.h`, `memset-vec-unaligned-erms.S`.
- **Integration role:** Parameterizes shared template for 512-bit EVEX path.
- **Risks:** Mask-store path near page boundaries is explicitly sensitive.
- **Study notes:** Contrast with EVEX256 variant; both share template but differ in vector width/cost model.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memset-erms.S`
- **Purpose:** ERMS-only `rep stosb` implementation and `_chk` wrapper.
- **Key symbols/config:** `__memset_erms`, zero-length fast return, `__memset_chk_erms` bounds check.
- **Dependencies:** `<sysdep.h>`.
- **Integration role:** Performance baseline and fallback/measurement path for REP STOSB.
- **Risks:** Small, straightforward; main risk is wrong threshold routing from callers/IFUNC.
- **Study notes:** Useful as minimal semantic reference for return/register conventions.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memset-evex-unaligned-erms.S`
- **Purpose:** EVEX256 template configuration for unaligned+ERMS memset/wmemset.
- **Key symbols/config:** `USE_WITH_EVEX`, EVEX symbol suffix `_evex_`, `USE_LESS_VEC_MASK_STORE`.
- **Dependencies:** `<isa-level.h>`, `x86-evex256-vecs.h`, `memset-vec-unaligned-erms.S`.
- **Integration role:** ISA4 EVEX256 backend definition via shared template.
- **Risks:** Same mask-store/page-cross caveats as other EVEX mask variants.
- **Study notes:** Mostly macro wiring; behavior emerges from template.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memset-sse2-unaligned-erms.S`
- **Purpose:** SSE2 template configuration for unaligned+ERMS memset/wmemset.
- **Key symbols/config:** `USE_WITH_SSE2`, explicit byte/dword broadcast sequence in `xmm0`, SSE2 symbol suffix `_sse2_`.
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`, `x86-sse2-vecs.h`, `memset-vec-unaligned-erms.S`.
- **Integration role:** Lower-ISA template instantiation.
- **Risks:** None unique beyond template complexity.
- **Study notes:** Good baseline for understanding template without EVEX mask intricacies.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memset-vec-unaligned-erms.S`
- **Purpose:** Core shared memset/wmemset engine used by SSE2/AVX2/EVEX/AVX512 variants.
- **Key symbols/config:** Large macro surface (`VEC_SIZE`, `USE_WITH_*`, `USE_LESS_VEC_MASK_STORE`, thresholds `__x86_rep_stosb_threshold` and `__x86_memset_non_temporal_threshold`), multi-path logic (small, 2x, 4x, loop, ERMS, NT).
- **Dependencies:** `<sysdep.h>` plus vector/move macros supplied by includers.
- **Integration role:** Central implementation template for most x86_64 multiarch memset variants.
- **Risks:** High: many conditional compile paths, register-role switching, and subtle page-cross handling.
- **Study notes:** Build a path matrix by ISA/macro set first; then follow one concrete instantiation end-to-end.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memset.c`
- **Purpose:** IFUNC redirector for `memset`.
- **Key symbols/config:** `SYMBOL_NAME memset`, includes `ifunc-memset.h`, hidden alias export in shared builds.
- **Dependencies:** `<string.h>`, IFUNC helper.
- **Integration role:** Runtime function selection bridge for public `memset`.
- **Risks:** Dispatch list consistency with available asm backends.
- **Study notes:** Compare with `memset_chk.c` to see shared selector usage.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memset_chk-nonshared.S`
- **Purpose:** Non-shared build hook for `__memset_chk`.
- **Key symbols/config:** Conditional include of `sysdeps/x86_64/memset_chk.S`.
- **Dependencies:** Base x86_64 `memset_chk.S`.
- **Integration role:** Ensures non-DSO libc gets checked memset implementation.
- **Risks:** Very low; include indirection only.
- **Study notes:** Packaging/build-configuration glue, not algorithm logic.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/memset_chk.c`
- **Purpose:** Shared-library IFUNC redirector for `__memset_chk`.
- **Key symbols/config:** `SYMBOL_NAME memset_chk`, uses `ifunc-memset.h`, hidden symbol versioning.
- **Dependencies:** `<string.h>`, IFUNC headers.
- **Integration role:** Runtime selection for fortified memset in shared libc.
- **Risks:** Must stay synchronized with plain memset backends and chk wrappers.
- **Study notes:** Good place to verify `_chk` and non-`_chk` selectors are aligned.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rawmemchr-avx2-rtm.S`
- **Purpose:** RTM-named `rawmemchr` wrapper around AVX2 memchr core.
- **Key symbols/config:** `MEMCHR=__rawmemchr_avx2_rtm`, `USE_AS_RAWMEMCHR`.
- **Dependencies:** `memchr-avx2-rtm.S`.
- **Integration role:** Symbol/config shim.
- **Risks:** Low wrapper risk.
- **Study notes:** Behavior inherited from shared memchr implementation.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rawmemchr-avx2.S`
- **Purpose:** Non-RTM AVX2 `rawmemchr` wrapper.
- **Key symbols/config:** `RAWMEMCHR=__rawmemchr_avx2`, `USE_AS_RAWMEMCHR`, `MEMCHR=RAWMEMCHR`.
- **Dependencies:** `memchr-avx2.S`.
- **Integration role:** Reuses memchr template for rawmemchr semantics.
- **Risks:** Macro mode correctness (`USE_AS_RAWMEMCHR`) is essential.
- **Study notes:** Check included memchr file for divergence between bounded/unbounded search modes.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rawmemchr-evex-rtm.S`
- **Purpose:** RTM EVEX rawmemchr wrapper.
- **Key symbols/config:** `RAWMEMCHR=__rawmemchr_evex_rtm`, `USE_IN_RTM`, section suffix `.evex.rtm`.
- **Dependencies:** `rawmemchr-evex.S`.
- **Integration role:** Enables RTM-safe variant selection.
- **Risks:** Section/symbol mismatch would break dispatch/linkage.
- **Study notes:** Combines RTM policy with shared EVEX algorithm.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rawmemchr-evex.S`
- **Purpose:** Primary EVEX rawmemchr algorithm (unbounded forward search for first match).
- **Key symbols/config:** `RAWMEMCHR=__rawmemchr_evex`, optional `USE_TERN_IN_LOOP`, `COND_VZEROUPPER` handling, register abstraction via `reg-macros.h`.
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`, `x86-evex256-vecs.h`, `reg-macros.h`.
- **Integration role:** High-performance ISA4 backend; also reused by RTM wrapper with altered policy.
- **Risks:** Dual loop implementations (ternary/VEX vs pure EVEX) and `vzeroupper` policy interactions are easy to mis-edit.
- **Study notes:** Understand compile-time branch `USE_IN_RTM || VEC_SIZE==64` first; it changes loop ISA and cleanup semantics.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rawmemchr-evex512.S`
- **Purpose:** EVEX512 rawmemchr wrapper using memchr EVEX512 core.
- **Key symbols/config:** `RAWMEMCHR=__rawmemchr_evex512`, `USE_AS_RAWMEMCHR`, `MEMCHR=RAWMEMCHR`.
- **Dependencies:** `memchr-evex512.S`.
- **Integration role:** Thin symbol adapter.
- **Risks:** Low; relies on included implementation correctness.
- **Study notes:** Another example of heavy code reuse through macro-mode compilation.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rawmemchr-sse2.S`
- **Purpose:** SSE2 rawmemchr implementation scanning forward in 16/64-byte chunks.
- **Key symbols/config:** `RAWMEMCHR=__rawmemchr_sse2`, cross-cache handling, unrolled loop with `pmaxub` reduction.
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`.
- **Integration role:** Lower-ISA backend fallback.
- **Risks:** Assumes match exists (rawmemchr contract); if caller violates, behavior is undefined and can overrun.
- **Study notes:** Good legacy-style SSE2 loop exemplar with staged probing and alignment.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rawmemchr.c`
- **Purpose:** IFUNC redirector for `rawmemchr`/`__rawmemchr`.
- **Key symbols/config:** `SYMBOL_NAME rawmemchr`, includes `ifunc-evex.h`, weak alias to `rawmemchr`.
- **Dependencies:** `<string.h>`, IFUNC helper.
- **Integration role:** Runtime dispatch for rawmemchr family.
- **Risks:** Alias/hidden symbol handling must remain consistent for ABI.
- **Study notes:** Compare selector policy with `memchr`/`strchr` dispatch files.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/reg-macros.h`
- **Purpose:** Generated macro layer abstracting GPR widths and mask instruction variants.
- **Key symbols/config:** `VGPR`, `VKINSN`, `VRAX..`, `KMOV/KORTEST/...`, width derived from `REG_WIDTH` (`VEC_SIZE` or wide-char override).
- **Dependencies:** Generated by `gen-reg-macros.py`; consumed by EVEX asm files.
- **Integration role:** Reduces duplicated width-specific asm and enables same source to target 8/16/32/64-bit mask/GPR use.
- **Risks:** Generated file drift could break many assembly units simultaneously.
- **Study notes:** Essential prerequisite for reading EVEX code; map `VR*` and `KMOV` expansions early.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-memchr.S`
- **Purpose:** rtld-local inclusion wrapper for memchr.
- **Key symbols/config:** Includes `../memchr.S`.
- **Dependencies:** generic x86_64 memchr source.
- **Integration role:** Provides startup-loader-safe copy without multiarch IFUNC.
- **Risks:** Minimal.
- **Study notes:** Same pattern repeats across rtld-* files.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-memcmp.S`
- **Purpose:** rtld wrapper for memcmp.
- **Key symbols/config:** Includes `../memcmp.S`.
- **Dependencies:** base memcmp assembly.
- **Integration role:** Loader runtime copy.
- **Risks:** Low.
- **Study notes:** Build-system plumbing.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-memcmpeq.S`
- **Purpose:** rtld wrapper for memcmpeq.
- **Key symbols/config:** Includes `../memcmpeq.S`.
- **Dependencies:** base memcmpeq.
- **Integration role:** Loader-local symbol.
- **Risks:** Low.
- **Study notes:** Same include-only structure.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-memmove.S`
- **Purpose:** rtld wrapper for memmove.
- **Key symbols/config:** Includes `../memmove.S`.
- **Dependencies:** base memmove.
- **Integration role:** Startup/runtime loader use.
- **Risks:** Low.
- **Study notes:** Include indirection only.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-memset.S`
- **Purpose:** rtld wrapper for memset.
- **Key symbols/config:** Includes `../memset.S`.
- **Dependencies:** base memset.
- **Integration role:** Loader-safe memset path.
- **Risks:** Low.
- **Study notes:** Important for early process init where IFUNC may be unavailable.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-rawmemchr.S`
- **Purpose:** rtld wrapper for rawmemchr.
- **Key symbols/config:** Includes `../rawmemchr.S`.
- **Dependencies:** base rawmemchr.
- **Integration role:** Loader-local implementation.
- **Risks:** Low.
- **Study notes:** Mirrors other rtld wrappers.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-stpcpy.S`
- **Purpose:** rtld wrapper for stpcpy.
- **Key symbols/config:** Includes `../stpcpy.S`.
- **Dependencies:** base stpcpy.
- **Integration role:** Loader use.
- **Risks:** Low.
- **Study notes:** Include-only.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-stpncpy.S`
- **Purpose:** rtld wrapper for stpncpy.
- **Key symbols/config:** Includes `../stpncpy.S`.
- **Dependencies:** base stpncpy.
- **Integration role:** Loader use.
- **Risks:** Low.
- **Study notes:** Include-only.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-strchr.S`
- **Purpose:** rtld wrapper for strchr.
- **Key symbols/config:** Includes `../strchr.S`.
- **Dependencies:** base strchr.
- **Integration role:** Loader startup path.
- **Risks:** Low.
- **Study notes:** Include-only.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-strchrnul.S`
- **Purpose:** rtld wrapper for strchrnul.
- **Key symbols/config:** Includes `../strchrnul.S`.
- **Dependencies:** base strchrnul.
- **Integration role:** Loader-local symbol.
- **Risks:** Low.
- **Study notes:** Include-only.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-strcmp.S`
- **Purpose:** rtld wrapper for strcmp.
- **Key symbols/config:** Includes `../strcmp.S`.
- **Dependencies:** base strcmp.
- **Integration role:** Loader path.
- **Risks:** Low.
- **Study notes:** Include-only.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-strcpy.S`
- **Purpose:** rtld wrapper for strcpy.
- **Key symbols/config:** Includes `../strcpy.S`.
- **Dependencies:** base strcpy.
- **Integration role:** Loader path.
- **Risks:** Low.
- **Study notes:** Include-only.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-strcspn.c`
- **Purpose:** rtld wrapper C unit for strcspn.
- **Key symbols/config:** Includes `../strcspn.c`.
- **Dependencies:** base strcspn C source.
- **Integration role:** Loader-local C implementation.
- **Risks:** Low.
- **Study notes:** Same wrapper pattern but C not asm.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-strlen.S`
- **Purpose:** rtld wrapper for strlen.
- **Key symbols/config:** Includes `../strlen.S`.
- **Dependencies:** base strlen.
- **Integration role:** Loader path.
- **Risks:** Low.
- **Study notes:** Include-only.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-strncmp.S`
- **Purpose:** rtld wrapper for strncmp.
- **Key symbols/config:** Includes `../strncmp.S`.
- **Dependencies:** base strncmp.
- **Integration role:** Loader path.
- **Risks:** Low.
- **Study notes:** Include-only.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-strncpy.S`
- **Purpose:** rtld wrapper for strncpy.
- **Key symbols/config:** Includes `../strncpy.S`.
- **Dependencies:** base strncpy.
- **Integration role:** Loader path.
- **Risks:** Low.
- **Study notes:** Include-only.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/rtld-strnlen.S`
- **Purpose:** rtld wrapper for strnlen.
- **Key symbols/config:** Includes `../strnlen.S`.
- **Dependencies:** base strnlen.
- **Integration role:** Loader path.
- **Risks:** Low.
- **Study notes:** Include-only.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/stpcpy-avx2-rtm.S`
- **Purpose:** RTM AVX2 `stpcpy` wrapper.
- **Key symbols/config:** `STPCPY=__stpcpy_avx2_rtm`, includes RTM vec config then AVX2 body.
- **Dependencies:** `x86-avx-rtm-vecs.h`, `stpcpy-avx2.S`.
- **Integration role:** Symbol/config shim.
- **Risks:** Low wrapper risk.
- **Study notes:** Real logic sits in shared `strcpy-avx2.S` chain.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/stpcpy-avx2.S`
- **Purpose:** AVX2 `stpcpy` wrapper via `strcpy-avx2.S`.
- **Key symbols/config:** `USE_AS_STPCPY`, `STRCPY=STPCPY`.
- **Dependencies:** `strcpy-avx2.S`.
- **Integration role:** Reuses strcpy engine for stpcpy semantics.
- **Risks:** Macro mode must preserve return-pointer-to-terminator contract.
- **Study notes:** Check included file’s mode switches.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/stpcpy-evex.S`
- **Purpose:** EVEX `stpcpy` wrapper via `strcpy-evex.S`.
- **Key symbols/config:** `USE_AS_STPCPY`, `STRCPY=STPCPY`.
- **Dependencies:** `strcpy-evex.S`.
- **Integration role:** ISA4 stpcpy backend adapter.
- **Risks:** Low wrapper risk.
- **Study notes:** Same pattern as AVX2 variant.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/stpcpy-sse2-unaligned.S`
- **Purpose:** SSE2-unaligned `stpcpy` wrapper.
- **Key symbols/config:** `STRCPY=STPCPY`, `USE_AS_STPCPY`.
- **Dependencies:** `strcpy-sse2-unaligned.S`.
- **Integration role:** Lower-ISA backend adapter.
- **Risks:** Low wrapper risk.
- **Study notes:** Include-mode reuse.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/stpcpy-sse2.S`
- **Purpose:** SSE2 `stpcpy` wrapper.
- **Key symbols/config:** `USE_AS_STPCPY`, includes `strcpy-sse2.S`.
- **Dependencies:** `strcpy-sse2.S`.
- **Integration role:** Baseline backend adapter.
- **Risks:** Low.
- **Study notes:** Same macro-template pattern.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/stpcpy.c`
- **Purpose:** IFUNC redirector for `stpcpy`/`__stpcpy`.
- **Key symbols/config:** `SYMBOL_NAME stpcpy`, `ifunc-strcpy.h`, weak aliases and hidden shared aliases.
- **Dependencies:** `<string.h>`, IFUNC header.
- **Integration role:** Runtime dispatch entrypoint for stpcpy family.
- **Risks:** Alias/versioning complexity in shared builds.
- **Study notes:** Verify both `__GI___stpcpy` and `__GI_stpcpy` mappings.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/stpncpy-avx2-rtm.S`
- **Purpose:** RTM AVX2 `stpncpy` wrapper.
- **Key symbols/config:** `STPNCPY=__stpncpy_avx2_rtm`, includes RTM vec header then AVX2 body.
- **Dependencies:** `x86-avx-rtm-vecs.h`, `stpncpy-avx2.S`.
- **Integration role:** Symbol/config wrapper.
- **Risks:** Low.
- **Study notes:** Behavior inherited from underlying strncpy implementation path.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/stpncpy-avx2.S`
- **Purpose:** AVX2 `stpncpy` wrapper using `strncpy-avx2.S`.
- **Key symbols/config:** `USE_AS_STPCPY`, `STRNCPY=STPNCPY`.
- **Dependencies:** `strncpy-avx2.S`.
- **Integration role:** Macro-mode reuse for stpncpy return semantics.
- **Risks:** Correct `USE_AS_STPCPY` behavior is crucial.
- **Study notes:** Confirm included file handles stpncpy-specific pointer return.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/stpncpy-evex.S`
- **Purpose:** EVEX `stpncpy` wrapper.
- **Key symbols/config:** `STRNCPY=STPNCPY`, `USE_AS_STPCPY`.
- **Dependencies:** `strncpy-evex.S`.
- **Integration role:** ISA4 backend adapter.
- **Risks:** Low wrapper risk.
- **Study notes:** Same structure as AVX2 variant.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/stpncpy-sse2-unaligned.S`
- **Purpose:** SSE2 unaligned `stpncpy` wrapper.
- **Key symbols/config:** `USE_AS_STPCPY`, `USE_AS_STRNCPY`, `STRCPY=STPNCPY`.
- **Dependencies:** `strcpy-sse2-unaligned.S`.
- **Integration role:** Reuses strcpy engine in stpncpy/strncpy mode.
- **Risks:** Multi-flag mode (`USE_AS_STPCPY` + `USE_AS_STRNCPY`) can be fragile.
- **Study notes:** Useful case for understanding macro-driven behavioral branching.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/stpncpy.c`
- **Purpose:** IFUNC redirector for `stpncpy`/`__stpncpy`.
- **Key symbols/config:** `SYMBOL_NAME stpncpy`, includes `ifunc-strncpy.h`, weak alias.
- **Dependencies:** `<string.h>`, IFUNC header.
- **Integration role:** Runtime dispatch for stpncpy variants.
- **Risks:** Hidden alias coverage in shared build must track ABI.
- **Study notes:** Similar structure to `stpcpy.c`.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcasecmp.c`
- **Purpose:** IFUNC redirector for `strcasecmp`.
- **Key symbols/config:** `SYMBOL_NAME strcasecmp`, includes `ifunc-strcasecmp.h`.
- **Dependencies:** `<string.h>`, IFUNC header.
- **Integration role:** Dispatches to ISA-specific case-insensitive compare backends.
- **Risks:** Locale/non-ASCII behavior must remain delegated correctly.
- **Study notes:** Pair with `strcasecmp_l.c` and `strcmp-*` casefold paths.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcasecmp_l-avx2-rtm.S`
- **Purpose:** RTM AVX2 `strcasecmp_l` wrapper.
- **Key symbols/config:** `USE_AS_STRCASECMP_L`, includes `strcmp-avx2-rtm.S`.
- **Dependencies:** AVX2 RTM strcmp core.
- **Integration role:** Macro-mode specialization for locale-aware case-insensitive compare.
- **Risks:** Low wrapper risk.
- **Study notes:** Real locale logic in included strcmp core.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcasecmp_l-avx2.S`
- **Purpose:** AVX2 `strcasecmp_l` wrapper.
- **Key symbols/config:** `USE_AS_STRCASECMP_L`, includes `strcmp-avx2.S`.
- **Dependencies:** AVX2 strcmp core.
- **Integration role:** Enables casefold path in shared core.
- **Risks:** Low wrapper risk.
- **Study notes:** Check how `TOLOWER_*` macros activate in core file.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcasecmp_l-evex.S`
- **Purpose:** EVEX `strcasecmp_l` wrapper.
- **Key symbols/config:** `USE_AS_STRCASECMP_L`, includes `strcmp-evex.S`.
- **Dependencies:** EVEX strcmp core.
- **Integration role:** ISA4 locale-aware case-insensitive backend.
- **Risks:** Low wrapper risk.
- **Study notes:** EVEX core has substantial mask-based path differences from AVX2.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcasecmp_l-sse2.S`
- **Purpose:** SSE2 `strcasecmp_l` wrapper.
- **Key symbols/config:** `USE_AS_STRCASECMP_L`, includes `strcmp-sse2.S`.
- **Dependencies:** SSE2 strcmp backend.
- **Integration role:** Lower-ISA locale-aware backend.
- **Risks:** Low.
- **Study notes:** Mostly dispatch wiring.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcasecmp_l-sse4_2.S`
- **Purpose:** SSE4.2 `strcasecmp_l` wrapper.
- **Key symbols/config:** `USE_AS_STRCASECMP_L`, includes `strcmp-sse4_2.S`.
- **Dependencies:** SSE4.2 strcmp backend.
- **Integration role:** Optional ISA path for locale-aware compare.
- **Risks:** CPU-dependent performance variability (known with SSE4.2 compare instructions).
- **Study notes:** Compare with SSE2/AVX2 selector policy.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcasecmp_l.c`
- **Purpose:** IFUNC redirector for `strcasecmp_l`/`__strcasecmp_l`.
- **Key symbols/config:** `SYMBOL_NAME strcasecmp_l`, `ifunc-strcasecmp.h`, weak alias.
- **Dependencies:** `<string.h>`, IFUNC support.
- **Integration role:** Runtime backend selection for locale-sensitive case-insensitive compare.
- **Risks:** Must preserve locale argument ABI and hidden aliases.
- **Study notes:** Structural twin of `strcasecmp.c` with `_l` symbol set.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcat-avx2-rtm.S`
- **Purpose:** RTM AVX2 strcat wrapper.
- **Key symbols/config:** `STRCAT=__strcat_avx2_rtm`, RTM vec include, then `strcat-avx2.S`.
- **Dependencies:** `x86-avx-rtm-vecs.h`, `strcat-avx2.S`.
- **Integration role:** Symbol/config specialization.
- **Risks:** Low wrapper risk.
- **Study notes:** Core logic is shared with AVX2 strcat/strcpy files.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcat-avx2.S`
- **Purpose:** AVX2 strcat wrapper reusing `strcpy-avx2.S`.
- **Key symbols/config:** `USE_AS_STRCAT`, `STRCPY=STRCAT`.
- **Dependencies:** `strcpy-avx2.S`.
- **Integration role:** Implements strcat through shared strcpy framework.
- **Risks:** Relies on included code’s strcat mode correctness.
- **Study notes:** See also dedicated AVX2 strcat-strlen helper header.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcat-evex.S`
- **Purpose:** EVEX strcat wrapper via `strcpy-evex.S`.
- **Key symbols/config:** `USE_AS_STRCAT`, `STRCPY=STRCAT`.
- **Dependencies:** `strcpy-evex.S`.
- **Integration role:** ISA4 strcat backend adapter.
- **Risks:** Low.
- **Study notes:** Macro-mode reuse.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcat-sse2-unaligned.S`
- **Purpose:** SSE2 unaligned strcat with inline strlen pre-pass then strcpy-like copy.
- **Key symbols/config:** `STRCAT=__strcat_sse2_unaligned`, optional strncat hooks (`USE_AS_STRNCAT`), embedded scan labels then includes `strcpy-sse2-unaligned.S`.
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`, included strcpy body.
- **Integration role:** SSE2 backend that fuses destination-end search and copy.
- **Risks:** Large hand-written control flow and partial in-file include boundary are maintenance-heavy.
- **Study notes:** Split reading into two phases: destination NUL search, then copy engine entry (`L(StartStrcpyPart)`).

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcat-sse2.S`
- **Purpose:** Older SSE2/word-at-a-time strcat implementation.
- **Key symbols/config:** `STRCAT=__strcat_sse2`, magic constant `0xfefefefefefefeff` for NUL detection, unrolled loops.
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`.
- **Integration role:** ISA level 1 fallback implementation.
- **Risks:** Legacy complex bit-hack code; easy to break subtle carry-based NUL detection.
- **Study notes:** Distinct from vectorized newer backends; useful historical algorithm reference.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcat-strlen-avx2.h.S`
- **Purpose:** Inline AVX2 helper snippet for finding destination end in str{n}cat.
- **Key symbols/config:** Requires caller to save `%rdi` in `%rax`; ends at `L(strcat_strlen_done)`.
- **Dependencies:** Caller-provided macros (`VEC_SIZE`, `VPCMPEQ`, `VPMIN`, vector registers).
- **Integration role:** Shared prelude included by AVX2 strcat/strncat implementations.
- **Risks:** Non-standalone include contract (register assumptions) is easy to violate.
- **Study notes:** Treat as header-like asm macro block with strict calling context.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcat-strlen-evex.h.S`
- **Purpose:** EVEX 256/512 inline strlen snippet for strcat/strncat.
- **Key symbols/config:** Uses mask registers (`k0..k3`, `KMOV`, `KORTEST`), supports wide-char mode conditionals.
- **Dependencies:** EVEX vector/mask macro environment from includer.
- **Integration role:** Reusable destination-end finder before copy phase.
- **Risks:** Strong dependence on register/macro conventions; mismatch causes silent corruption.
- **Study notes:** Compare to AVX2 helper to see mask-based vs movmsk-based detection.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcat.c`
- **Purpose:** IFUNC redirector for `strcat`.
- **Key symbols/config:** `SYMBOL_NAME strcat`, includes `ifunc-strcpy.h`.
- **Dependencies:** `<string.h>`, IFUNC machinery.
- **Integration role:** Runtime backend selection for strcat.
- **Risks:** Must stay aligned with strcpy-family selector support.
- **Study notes:** Another member of shared strcpy/strcat/stpcpy dispatch family.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchr-avx2-rtm.S`
- **Purpose:** RTM variant wrapper of AVX2 `strchr`/`strchrnul`.
- **Key symbols/config:** RTM-safe zero-upper return macro override, `.avx.rtm` section.
- **Dependencies:** `strchr-avx2.S`.
- **Integration role:** RTM-specific behavior/policy shim.
- **Risks:** Return macro overrides are critical for RTM safety.
- **Study notes:** Wrapper changes cleanup semantics, not search algorithm.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchr-avx2.S`
- **Purpose:** AVX2 implementation for `strchr` and `strchrnul` via macro mode.
- **Key symbols/config:** `USE_AS_STRCHRNUL` switch, `VEC_SIZE=32`, page-cross handling, mixed CHAR/NUL detection with `vpor`.
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`.
- **Integration role:** Main AVX2 backend for both APIs.
- **Risks:** Dual semantic mode (`strchr` vs `strchrnul`) and frequent branch-layout tuning.
- **Study notes:** Follow control flow: first vector -> aligned probes -> 4x loop -> page-cross fallback.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchr-evex-base.S`
- **Purpose:** EVEX reference implementation (explicitly marked unused placeholder).
- **Key symbols/config:** Generic macros for byte/wchar modes; broad algorithm skeleton.
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`, includer-defined `VEC_SIZE`/register macros.
- **Integration role:** Documentation/reference code, not active backend.
- **Risks:** Staleness relative to active implementations.
- **Study notes:** Useful for conceptual comparison, not production behavior tracking.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchr-evex.S`
- **Purpose:** Active EVEX256 `strchr/strchrnul` backend with mask-register logic.
- **Key symbols/config:** `VEC_SIZE` from `x86-evex256-vecs.h`, `reg-macros.h`, `USE_AS_STRCHRNUL`, CHAR/WCHAR mode, multiple latency-balanced methods.
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`, `x86-evex256-vecs.h`, `reg-macros.h`.
- **Integration role:** Preferred ISA4 backend when EVEX features are available.
- **Risks:** High complexity from width-dependent macros and mixed comparison methods.
- **Study notes:** Map return labels by vector index (`first_vec_x*`, `last_vec_x*`) and mode first.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchr-evex512.S`
- **Purpose:** EVEX512 wiring for base EVEX strchr implementation.
- **Key symbols/config:** `STRCHR=__strchr_evex512`, includes `x86-evex512-vecs.h`, `reg-macros.h`, then `strchr-evex-base.S`.
- **Dependencies:** EVEX512 vector header and base implementation.
- **Integration role:** Builds 512-bit variant from shared base.
- **Risks:** Depends on base file kept in sync despite “placeholder” note.
- **Study notes:** Mostly include-time specialization.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchr-sse2-no-bsf.S`
- **Purpose:** Atom-focused SSE2 strchr variant avoiding `bsf` in hot logic.
- **Key symbols/config:** `__strchr_sse2_no_bsf`, large explicit bit-test exit ladder (`Exit1..Exit15`), `atom_text_section`.
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`, `asm-syntax.h`.
- **Integration role:** Fallback for CPUs where `BSF` is slow.
- **Risks:** Verbose branch ladder is hard to maintain; correctness depends on exhaustive exit mapping.
- **Study notes:** Useful to understand selector’s `Slow_BSF` branch in `strchr.c`.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchr-sse2.S`
- **Purpose:** SSE2 strchr/strchrnul implementation with 16/64-byte scanning.
- **Key symbols/config:** macro `AS_STRCHRNUL` toggles semantics, page-cross branch, combined masks across four vectors.
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`.
- **Integration role:** Main non-AVX fallback backend.
- **Risks:** Multiple packed-mask assembly paths and cross-page special-case logic.
- **Study notes:** Compare with AVX2 version to see same semantic structure in SSE form.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchr.c`
- **Purpose:** Custom IFUNC selector for `strchr` with detailed CPU-feature policy.
- **Key symbols/config:** Chooses among `evex512`, `evex`, `avx2_rtm`, `avx2`, `sse2`, `sse2_no_bsf` using AVX2/BMI2/AVX512/RTM/arch preference flags.
- **Dependencies:** `<string.h>`, `<init-arch.h>`, feature macros/runtime CPU table.
- **Integration role:** Central runtime routing logic for strchr performance variants.
- **Risks:** Selector heuristics can mis-predict best backend across microarchitectures.
- **Study notes:** This is one of the richer selector files; useful model for feature-gated dispatch decisions.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchrnul-avx2-rtm.S`
- **Purpose:** RTM AVX2 `strchrnul` wrapper.
- **Key symbols/config:** `STRCHR=__strchrnul_avx2_rtm`, `USE_AS_STRCHRNUL`.
- **Dependencies:** `strchr-avx2-rtm.S`.
- **Integration role:** Symbol-mode adapter.
- **Risks:** Low.
- **Study notes:** Reuses same core as RTM strchr.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchrnul-avx2.S`
- **Purpose:** AVX2 `strchrnul` wrapper.
- **Key symbols/config:** `STRCHRNUL=__strchrnul_avx2`, `STRCHR=STRCHRNUL`, `USE_AS_STRCHRNUL`.
- **Dependencies:** `strchr-avx2.S`.
- **Integration role:** Mode specialization.
- **Risks:** Low.
- **Study notes:** Included core handles both APIs via macro switch.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchrnul-evex.S`
- **Purpose:** EVEX `strchrnul` wrapper.
- **Key symbols/config:** `USE_AS_STRCHRNUL`, `STRCHR=STRCHRNUL`.
- **Dependencies:** `strchr-evex.S`.
- **Integration role:** Mode specialization for ISA4 backend.
- **Risks:** Low.
- **Study notes:** Wrapper-only.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchrnul-evex512.S`
- **Purpose:** EVEX512 `strchrnul` wrapper.
- **Key symbols/config:** `STRCHRNUL=__strchrnul_evex512`, `USE_AS_STRCHRNUL`.
- **Dependencies:** `strchr-evex512.S`.
- **Integration role:** 512-bit mode adapter.
- **Risks:** Low.
- **Study notes:** Include-time specialization.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchrnul-sse2.S`
- **Purpose:** SSE2 `strchrnul` wrapper.
- **Key symbols/config:** defines `AS_STRCHRNUL`, sets `STRCHR=STRCHRNUL`.
- **Dependencies:** `strchr-sse2.S`.
- **Integration role:** SSE fallback mode adapter.
- **Risks:** Low.
- **Study notes:** Semantics toggled entirely by macro.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strchrnul.c`
- **Purpose:** IFUNC redirector for `strchrnul`/`__strchrnul`.
- **Key symbols/config:** `SYMBOL_NAME strchrnul`, `USE_EVEX512 1`, includes `ifunc-avx2.h`.
- **Dependencies:** `<string.h>`, IFUNC helper.
- **Integration role:** Runtime backend selection and alias export.
- **Risks:** Must keep selector and available wrappers in sync.
- **Study notes:** Simpler than `strchr.c` because selector is header-provided.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcmp-avx2-rtm.S`
- **Purpose:** RTM wrapper for AVX2 strcmp-family implementation.
- **Key symbols/config:** RTM-safe zero-upper return macro, `.avx.rtm` section, `STRCMP_ISA _avx2_rtm`.
- **Dependencies:** `strcmp-avx2.S`.
- **Integration role:** Builds RTM-specific symbols for strcmp/wcscmp/strncmp variants.
- **Risks:** Return cleanup semantics are critical under transactions.
- **Study notes:** Wrapper-level configuration only.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcmp-avx2.S`
- **Purpose:** Main AVX2 engine for `strcmp`, `strncmp`, `wcscmp`, `wcsncmp`, and `strcasecmp_l` modes.
- **Key symbols/config:** Heavy macro-mode system (`USE_AS_*`), vector compare/min strategy, page-cross handlers, optional locale ASCII folding tables.
- **Dependencies:** `<isa-level.h>`, `<sysdep.h>`, `strcmp-naming.h`, optional `locale-defines.h`.
- **Integration role:** Core shared backend for many exported string-compare APIs.
- **Risks:** Very high complexity; mode interactions (wchar/strncmp/casecmp/page-cross) are dense and fragile.
- **Study notes:** Build per-mode mental model (plain strcmp first), then inspect added branches for n-limited and locale variants.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcmp-evex.S`
- **Purpose:** EVEX256/512 mask-based counterpart to AVX2 strcmp-family core.
- **Key symbols/config:** `reg-macros.h`, `VPCMP/VPTESTM/VPTESTNM`, `TESTEQ` abstraction, same multi-mode matrix as AVX2.
- **Dependencies:** `<isa-level.h>`, `x86-evex256-vecs.h`, `<sysdep.h>`, `strcmp-naming.h`, optional locale headers, `reg-macros.h`.
- **Integration role:** ISA4 optimized backend for compare family APIs.
- **Risks:** Very high due to width-dependent mask/GPR abstractions and many compile-time branches.
- **Study notes:** Track mask registers first; then match structure against AVX2 core to reduce cognitive load.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcmp-naming.h`
- **Purpose:** Symbol-construction and naming policy macros for strcmp-family asm files.
- **Key symbols/config:** `STRCMP_ISA` suffix composition, base symbol selection by mode (`USE_AS_STRNCMP`, `USE_AS_WCSCMP`, `USE_AS_STRCASECMP_L`), `OVERFLOW_STRCMP` target mapping.
- **Dependencies:** Build macros (`USE_MULTIARCH`, `IS_IN`).
- **Integration role:** Ensures one core asm source emits correct symbol names across libc/rtld and mode variants.
- **Risks:** Misconfiguration can silently point jumps/calls to wrong symbol variants.
- **Study notes:** Read this before core compare asm; it decodes many seemingly magic symbol names.

## FILE: `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcmp-sse2-unaligned.S`
- **Purpose:** SSE2 unaligned fallback for `strcmp`/`strncmp` naming family.
- **Key symbols/config:** `STRCMP_ISA _sse2_unaligned`, 16-byte then 64-byte scanning with page-cross slow path.
- **Dependencies:** `<isa-level.h>`, `strcmp-naming.h`, `sysdep.h`.
- **Integration role:** Non-SSE4.2 default in ISA level 2 builds due to better behavior on some CPUs.
- **Risks:** Slow path complexity around cross-page loops and mixed aligned/unaligned loads.
- **Study notes:** Good contrast with AVX2/EVEX cores; simpler instruction set but similar structural concerns (mask combine, first-diff byte extraction).

