# Research: sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove-avx-unaligned-erms-rtm.S

Source group: `group-003256-f55163cf2fa0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/Makefile`
- **Purpose:** Declares x86_64 multiarch object variants for `string`, `wcsmbs`, and `debug` subdirs.
- **Key symbols/config:** Massive `sysdep_routines += ...` list drives which ISA-specific `.S/.c` units are built; per-file flags add `-msse4` for `strcspn/strpbrk/strspn`.
- **Integration role:** Build-system source of truth for which implementations exist for IFUNC dispatch and symbol compatibility.
- **Risks/study notes:** Any add/remove here must stay consistent with IFUNC selectors and `ifunc-impl-list.c`; drift causes unresolved symbols or dead implementations.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/dl-symbol-redir-ifunc.h`
- **Purpose:** Non-shared loader/static-init symbol redirection for early `memset`, `memcmp`, `strlen`.
- **Key symbols/config:** Chooses concrete symbol names by `MINIMUM_X86_ISA_LEVEL` and emits `asm ("foo = __foo_impl")` aliases.
- **Integration role:** Avoids full IFUNC resolver path in non-shared initialization contexts.
- **Risks/study notes:** Hard-coded symbol strings must match real exported internal names; macro `HAVE_STRCMP_IFUNC_GENERIC` naming is misleading (used for `strlen`).

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-avx2.h`
- **Purpose:** Shared IFUNC selector template for functions with `sse2/avx2/avx2_rtm/evex(/evex512)` variants.
- **Key symbols/config:** `IFUNC_SELECTOR()`, `OPTIMIZE(...)`, checks AVX2+BMI1+BMI2+LZCNT+`AVX_Fast_Unaligned_Load`.
- **Integration role:** Included by per-function C wrappers to pick best implementation at runtime.
- **Risks/study notes:** Requires all declared variants to exist and be registered in `ifunc-impl-list.c`; RTM and vzeroupper preference logic is microarchitecture-sensitive.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-evex.h`
- **Purpose:** IFUNC selector template centered on EVEX/EVEX512 families with AVX2 and SSE2 fallback.
- **Key symbols/config:** Requires AVX2+BMI2+fast unaligned loads; prefers EVEX512 (`Prefer_EVEX512`), then EVEX RTM/non-RTM, then AVX2.
- **Integration role:** Used by functions exposing explicit EVEX RTM implementations.
- **Risks/study notes:** Commented assumption that fallback is unreachable at ISA>=3 is compile-time policy dependent; template misuse can hide missing fallback coverage.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-impl-list.c`
- **Purpose:** Central enumerator of all runtime-available IFUNC implementations by function name.
- **Key symbols/config:** `__libc_ifunc_impl_list`, heavy use of `IFUNC_IMPL` and `X86_IFUNC_IMPL_ADD_V{1..4}` macros, per-feature predicates.
- **Integration role:** Introspection and resolver support; must mirror both built objects and selector templates.
- **Risks/study notes:** Highest maintenance hotspot; mismatches break dispatch. Notable subtlety: one condition uses single `&` in `strncasecmp_l` AVX512VL/BW predicate (works for 0/1 but non-short-circuit).

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-memcmp.h`
- **Purpose:** Selector template for `memcmp/wmemcmp` movbe-based variants.
- **Key symbols/config:** Requires AVX2+MOVBE+BMI2+fast unaligned loads; prefers EVEX movbe, then AVX2 RTM, then AVX2, else SSE2.
- **Integration role:** Included by `memcmp.c`/`wmemcmp` wrappers.
- **Risks/study notes:** MOVBE dependency is strict; if MOVBE assumptions change, dispatch and perf profiles shift significantly.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-memcmpeq.h`
- **Purpose:** Selector template for internal boolean-equality comparator `__memcmpeq`.
- **Key symbols/config:** AVX2+BMI2+fast unaligned load gate; EVEX > AVX2_RTM > AVX2 > SSE2.
- **Integration role:** Used by `memcmpeq.c` IFUNC wrapper.
- **Risks/study notes:** Internal ABI must remain aligned with callers expecting nonzero/zero semantics, not full lexicographic diff.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-memmove.h`
- **Purpose:** Selector template for `memcpy/mempcpy/memmove` families (and `_chk`) across ERMS/AVX/EVEX/SSE.
- **Key symbols/config:** Prioritizes `Prefer_ERMS`/`Prefer_FSRM`, AVX512 branches, AVX/RTM paths, SSSE3 runtime check, SSE2 fallbacks.
- **Integration role:** Reused by multiple C wrappers to keep selection policy consistent.
- **Risks/study notes:** Policy blends correctness (overlap) and microarch heuristics; wrong ordering can regress either throughput or tail latency.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-memset.h`
- **Purpose:** Selector template for `memset/memset_chk`.
- **Key symbols/config:** `prefer_erms_nt_impl()` helper, AVX512/EVEX/AVX2 branches, RTM paths, SSE2 fallbacks.
- **Integration role:** Shared dispatch policy for memset variants.
- **Risks/study notes:** Depends on nuanced arch flags (`Avoid_Non_Temporal_Memset`, `Prefer_No_VZEROUPPER`); tuning mistakes can hurt large fill workloads.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-sse4_2.h`
- **Purpose:** Simple selector between generic and SSE4.2 string routines.
- **Key symbols/config:** Chooses `sse42` if usable; comment documents possible slow `pcmpstri` behavior.
- **Integration role:** Used by string funcs where only generic + SSE4.2 exist.
- **Risks/study notes:** Explicitly accepts potential slow SSE4.2 on some CPUs due lack of better alternative.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-strcasecmp.h`
- **Purpose:** Selector template for `strcasecmp` family.
- **Key symbols/config:** AVX2/BMI2/unaligned-load gate with EVEX/RTM paths, then SSE4.2 if not `Slow_SSE4_2`, else SSE2.
- **Integration role:** Shared dispatch for locale and non-locale case-insensitive compare.
- **Risks/study notes:** Runtime `Slow_SSE4_2` guard is important; removing it can regress older microarchitectures.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-strcpy.h`
- **Purpose:** Selector template for `strcpy`-like family with EVEX/AVX2/SSE2 variants.
- **Key symbols/config:** AVX2 fast-unaligned gate, EVEX and RTM preference, then `sse2_unaligned` when fast unaligned load, else `sse2`.
- **Integration role:** Used by wrappers that expose `strcpy` and similar copy semantics.
- **Risks/study notes:** Uses unaligned-load heuristic rather than BMI/MOVBE checks, so behavior differs from compare/search selectors.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-strncpy.h`
- **Purpose:** Selector template for `st{r|p}n{cpy|cat}` style functions.
- **Key symbols/config:** EVEX/AVX2/AVX2_RTM if AVX2+fast unaligned, else `sse2_unaligned`.
- **Integration role:** Common dispatch for bounded copy/concat family.
- **Risks/study notes:** No plain `sse2` fallback symbol here; assumes `sse2_unaligned` always present.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-wcs.h`
- **Purpose:** Selector template for wide-character copy/concat functions with generic fallback.
- **Key symbols/config:** `GENERIC` default macro, AVX2+BMI2+fast unaligned gate, EVEX > AVX2 > generic.
- **Integration role:** Shared by `wcscpy/wcpcpy/wcscat/...` wrappers.
- **Risks/study notes:** Unlike byte-string templates, no RTM branch; simpler but less specialized.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-wcslen.h`
- **Purpose:** Selector for `wcslen/wcsnlen`.
- **Key symbols/config:** EVEX > AVX2_RTM > AVX2, then SSE4.1, then generic (`sse2` by default).
- **Integration role:** Balances vectorized wide-string scan with mid-tier SSE4.1 fallback.
- **Risks/study notes:** Requires coherent presence of `sse4_1` symbol and generic aliasing across builds.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/ifunc-wmemset.h`
- **Purpose:** Selector for `wmemset/wmemset_chk`.
- **Key symbols/config:** AVX2 gate; AVX512VL chooses `avx512_unaligned` unless `Prefer_No_AVX512`, else `evex_unaligned`; RTM and AVX2 fallbacks; final SSE2.
- **Integration role:** Wide-memory fill dispatch policy.
- **Risks/study notes:** AVX512VL check without AVX512BW/BMI2 differs from memset selector and is intentional but easy to mis-assume.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memchr-avx2-rtm.S`
- **Purpose:** RTM-specialized wrapper for AVX2 `memchr`.
- **Key symbols/config:** Sets `MEMCHR=__memchr_avx2_rtm`, RTM-safe zero-upper macros, section suffix `.avx.rtm`.
- **Integration role:** Thin config layer over shared `memchr-avx2.S`.
- **Risks/study notes:** Behavior entirely inherits base file; wrapper correctness depends on macro contract.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memchr-avx2.S`
- **Purpose:** Core AVX2 implementation for `memchr` with macro modes for `rawmemchr`/`wmemchr`.
- **Key symbols/config:** `VPCMPEQ`/broadcast per char width, page-cross handling, 4x-vector unrolled scanning, optional vzeroupper flow.
- **Integration role:** Reused by several wrappers through macros for symbol and semantics variation.
- **Risks/study notes:** Dense branch/length logic is correctness-critical; page-boundary and tail masks are prime audit points.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memchr-evex-base.S`
- **Purpose:** EVEX reference/base memchr implementation (explicitly marked unused placeholder).
- **Key symbols/config:** Generic vectorized algorithm with mask registers and loop structure.
- **Integration role:** Documentation/reference for EVEX approach; not currently selected.
- **Risks/study notes:** Because unused, risk is code rot; useful for comparative study against active `memchr-evex.S`.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memchr-evex-rtm.S`
- **Purpose:** RTM wrapper for EVEX memchr.
- **Key symbols/config:** Defines `MEMCHR=__memchr_evex_rtm`, `USE_IN_RTM`, section `.evex.rtm`, then includes base EVEX file.
- **Integration role:** Enables RTM-specific dispatch target from selectors/impl-list.
- **Risks/study notes:** Macro flags alter VEX/EVEX loop choice and vzeroupper behavior in included file.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memchr-evex.S`
- **Purpose:** Active EVEX memchr/wmemchr implementation with optional VEX-in-loop optimization.
- **Key symbols/config:** Supports `VEC_SIZE` 32/64 paths, k-mask compares, page-cross logic, ternary-logic loop option, RTM-aware vzeroupper decisions.
- **Integration role:** High-end scan backend for IFUNC EVEX variants.
- **Risks/study notes:** Very macro-heavy and microarch-tuned; easy to break with small structural edits, especially around `USE_TERN_IN_LOOP`.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memchr-evex512.S`
- **Purpose:** Binds memchr symbol to EVEX512 vector config using shared base file.
- **Key symbols/config:** Sets `MEMCHR=__memchr_evex512`, includes `x86-evex512-vecs.h` then `memchr-evex-base.S`.
- **Integration role:** Provides explicit EVEX512 variant for selectors and impl listing.
- **Risks/study notes:** Depends on “base” implementation marked unused elsewhere; verify actual dispatch usage when auditing.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memchr-sse2.S`
- **Purpose:** SSE2 fallback implementation for `memchr`/`wmemchr`.
- **Key symbols/config:** 16-byte vector compare loops, cross-cache handling, multiple tail paths, support for wide-char mode.
- **Integration role:** Baseline implementation for ISA<=2 and fallback when advanced features unavailable.
- **Risks/study notes:** Older-style control flow with many labels; maintainers must preserve wmemchr length scaling semantics.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memchr.c`
- **Purpose:** IFUNC wrapper and symbol plumbing for public `memchr`.
- **Key symbols/config:** Redirect macro pattern, includes `ifunc-evex.h`, `libc_ifunc_redirected`, aliases to `__memchr`, hidden versioning in shared builds.
- **Integration role:** Connects ABI symbol to runtime selector.
- **Risks/study notes:** Must remain synchronized with available implementations and `ifunc-impl-list.c`.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memcmp-avx2-movbe-rtm.S`
- **Purpose:** RTM wrapper for AVX2+MOVBE memcmp.
- **Key symbols/config:** Sets symbol to `__memcmp_avx2_movbe_rtm`, RTM vzeroupper-return behavior, `.avx.rtm` section.
- **Integration role:** Thin include wrapper over base AVX2 memcmp code.
- **Risks/study notes:** Wrapper-only; correctness and performance come from included base.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memcmp-avx2-movbe.S`
- **Purpose:** AVX2 memcmp/wmemcmp optimized with MOVBE small-size/page-cross strategy.
- **Key symbols/config:** Multi-tier algorithm notes in comments; vector compares, unrolled loops, MOVBE/BSWAP branches for small ranges.
- **Integration role:** Main AVX2 backend for memcmp family and wmemcmp variant.
- **Risks/study notes:** Differing signedness requirements (wmemcmp vs memcmp) are explicitly handled and easy to regress.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memcmp-evex-movbe.S`
- **Purpose:** EVEX-based memcmp/wmemcmp backend emphasizing frontend/latency layout tuning.
- **Key symbols/config:** Uses mask compares, ternary logic reduction, cacheline-aligned blocks, configurable `VEC_SIZE`.
- **Integration role:** Top-tier memcmp implementation on AVX512VL/BW+MOVBE hardware.
- **Risks/study notes:** Code layout constraints are performance-critical; “cleanup” refactors can cause regressions even if functionally correct.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memcmp-sse2.S`
- **Purpose:** SSE2 memcmp/wmemcmp baseline; also reused for `__memcmpeq` mode.
- **Key symbols/config:** Macroized behavior via `USE_AS_WMEMCMP` and `USE_AS_MEMCMPEQ`, many size-specialized fast paths.
- **Integration role:** Lowest common denominator backend and code-sharing base for memcmpeq sse2.
- **Risks/study notes:** Multiple semantic modes in one file increase maintenance risk; careful with return-contract differences.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memcmp.c`
- **Purpose:** IFUNC wrapper for public `memcmp` plus `bcmp` aliasing.
- **Key symbols/config:** Includes `ifunc-memcmp.h`, `libc_ifunc_redirected`, `weak_alias (memcmp, bcmp)`, hidden versioning.
- **Integration role:** ABI entrypoint to runtime-dispatched implementations.
- **Risks/study notes:** Alias/version behavior must be preserved for compatibility.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memcmpeq-avx2-rtm.S`
- **Purpose:** RTM wrapper for AVX2 `__memcmpeq`.
- **Key symbols/config:** Sets symbol and RTM vzeroupper behavior, includes `memcmpeq-avx2.S`.
- **Integration role:** Provides dedicated RTM target in IFUNC lists.
- **Risks/study notes:** Wrapper-only; depends on base file semantics (nonzero mismatch indicator).

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memcmpeq-avx2.S`
- **Purpose:** AVX2 boolean-equality compare implementation (`__memcmpeq`).
- **Key symbols/config:** Returns mask-derived nonzero/zero, supports page-cross small-size logic, unrolled vector loops.
- **Integration role:** Performance path for internal equality-only compare operations.
- **Risks/study notes:** Return value is not lexicographic diff; callers must treat as boolean-like mismatch/equal contract.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memcmpeq-evex.S`
- **Purpose:** EVEX implementation of `__memcmpeq`.
- **Key symbols/config:** Supports `VEC_SIZE` 32/64 with different mask-to-int reduction macros; masked short-length loads avoid page-cross faults.
- **Integration role:** High-end dispatch target for memcmpeq.
- **Risks/study notes:** 32-bit vs 64-bit mask reduction paths are subtle; easy source of incorrect return normalization.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memcmpeq-sse2.S`
- **Purpose:** SSE2 memcmpeq shim.
- **Key symbols/config:** Defines `USE_AS_MEMCMPEQ` and includes `memcmp-sse2.S`.
- **Integration role:** Code reuse for baseline memcmpeq behavior.
- **Risks/study notes:** Inherits complexity from shared file; semantic coupling should be tested when touching `memcmp-sse2.S`.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memcmpeq.c`
- **Purpose:** IFUNC wrapper for internal `__memcmpeq`.
- **Key symbols/config:** Includes `ifunc-memcmpeq.h`, redirects `__memcmpeq`, shared hidden-version symbol.
- **Integration role:** Runtime selection glue for internal library consumers.
- **Risks/study notes:** Internal symbol stability matters for other optimized string routines.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memcpy.c`
- **Purpose:** IFUNC wrapper for `memcpy` (versioned to `GLIBC_2_14`).
- **Key symbols/config:** Uses `ifunc-memmove.h`, redirects to `__new_memcpy`, `versioned_symbol`.
- **Integration role:** Shares implementation policy with memmove/mempcpy while preserving ABI versioning.
- **Risks/study notes:** Versioning and hidden symbol wiring are easy regression points in refactors.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memcpy_chk-nonshared.S`
- **Purpose:** Non-shared libc fallback include for `__memcpy_chk`.
- **Key symbols/config:** Simple conditional include of `sysdeps/x86_64/memcpy_chk.S`.
- **Integration role:** Ensures static/non-shared builds still provide checked symbol.
- **Risks/study notes:** Minimal logic; chiefly build-configuration glue.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memcpy_chk.c`
- **Purpose:** Shared-lib IFUNC wrapper for `__memcpy_chk`.
- **Key symbols/config:** Uses `ifunc-memmove.h`, redirect symbol, hidden alias for `__GI___memcpy_chk`.
- **Integration role:** Fortify `_chk` entrypoint dispatches like memmove family.
- **Risks/study notes:** Only built for shared libc (`IS_IN(libc) && SHARED`); coverage differs in static builds.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove-avx-unaligned-erms-rtm.S`
- **Purpose:** RTM AVX wrapper for vector+ERMS memmove template.
- **Key symbols/config:** Includes `x86-avx-rtm-vecs.h`, defines symbol naming suffix `_avx_*_rtm`, pulls in generic vec template.
- **Integration role:** Produces RTM variants for memmove/memcpy/mempcpy families.
- **Risks/study notes:** Behavior is template-driven; symbol naming macro must stay consistent with IFUNC declarations.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove-avx-unaligned-erms.S`
- **Purpose:** AVX vector+ERMS memmove instantiation (non-RTM).
- **Key symbols/config:** Includes `x86-avx-vecs.h`, sets naming macro, includes shared vector template, optional shlib compat include at ISA level 3.
- **Integration role:** Main AVX path for move/copy family.
- **Risks/study notes:** Compatibility alias inclusion tied to `MINIMUM_X86_ISA_LEVEL`; cross-build differences are intentional.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove-avx512-no-vzeroupper.S`
- **Purpose:** Dedicated AVX512 implementation (KNL-focused) for memmove/memcpy/mempcpy and `_chk`.
- **Key symbols/config:** Multiple size buckets, forward/backward logic, prefetching, NT loops, explicit no-vzeroupper design.
- **Integration role:** Specialized AVX512F path chosen by selectors on suitable CPUs.
- **Risks/study notes:** Very hardware-tuned and large; correctness for overlap/backward path and NT boundaries is critical.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove-avx512-unaligned-erms.S`
- **Purpose:** EVEX512 instantiation of generic unaligned+ERMS memmove template.
- **Key symbols/config:** Uses `x86-evex512-vecs.h`, naming macro `_avx512_*`, includes shared template.
- **Integration role:** Provides AVX512 unaligned/erms variants listed in IFUNC tables.
- **Risks/study notes:** Template parameterization means bugs can fan out across memcpy/memmove/mempcpy variants.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove-erms.S`
- **Purpose:** REP MOVSB (`ERMS`) implementations for memmove/memcpy/mempcpy (+ `_chk`).
- **Key symbols/config:** Overlap-aware forward/backward `rep movsb`, `std/cld` handling, strong aliases.
- **Integration role:** Baseline/fast path when ERMS/FSRM preferred.
- **Risks/study notes:** Direction-flag correctness is crucial; any missed `cld` would be catastrophic.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove-evex-unaligned-erms.S`
- **Purpose:** EVEX256 instantiation of generic unaligned+ERMS memmove template.
- **Key symbols/config:** Uses `x86-evex256-vecs.h`, naming macro `_evex_*`, optional shlib compatibility include for ISA level 4.
- **Integration role:** EVEX vector path for copy/move family.
- **Risks/study notes:** Shares all template complexity; compatibility alias behavior differs by ISA baseline.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove-shlib-compat.h`
- **Purpose:** Backward ABI compatibility aliasing for old `memcpy` symbol to memmove-safe implementation.
- **Key symbols/config:** `compat_symbol(..., memcpy, GLIBC_2_2_5)` under `SHLIB_COMPAT`.
- **Integration role:** Preserves historical overlap semantics expectations for old symbol versions.
- **Risks/study notes:** Compatibility glue is easy to accidentally remove when changing symbol names/macros.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove-sse2-unaligned-erms.S`
- **Purpose:** SSE2 instantiation of generic unaligned+ERMS template.
- **Key symbols/config:** Includes `x86-sse2-vecs.h`, sets `PREFETCHNT`, naming macro `_sse2_*`, adds shlib compat for ISA<=2.
- **Integration role:** Baseline vector move/copy backend.
- **Risks/study notes:** Acts as fundamental fallback and compatibility anchor.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove-ssse3.S`
- **Purpose:** SSSE3 optimized aligned-access memmove/memcpy/mempcpy (+ `_chk`) implementation.
- **Key symbols/config:** Rich forward/backward loops with `palignr`, threshold-based large-copy non-temporal path.
- **Integration role:** Mid-tier path selected when SSSE3 favorable and unaligned heuristics indicate benefit.
- **Risks/study notes:** Alignment-specific algorithm; interaction with overlap and thresholds should be benchmark-validated.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove-vec-unaligned-erms.S`
- **Purpose:** Core macro-template implementing unaligned vector memmove/memcpy/mempcpy logic across ISA flavors.
- **Key symbols/config:** Feature flags for ERMS/movsb alignment/NT thresholds, forward/backward 4x-vec loops, page-alias logic, symbol macro indirection.
- **Integration role:** Central engine included by AVX/SSE2/EVEX/AVX512 front files and both `_chk` + normal symbols.
- **Risks/study notes:** Most integration-critical file; macro/config errors propagate widely. Threshold heuristics and overlap branches are top audit/test targets.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove.c`
- **Purpose:** IFUNC wrapper for public `memmove`.
- **Key symbols/config:** Includes `ifunc-memmove.h`, redirects to `__libc_memmove`, strong alias back to `memmove`, hidden symbol in shared build.
- **Integration role:** ABI entrypoint for move semantics with runtime dispatch.
- **Risks/study notes:** Typo in comment (`memmmove`) only cosmetic; symbol/redirection details are the real compatibility surface.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove_chk-nonshared.S`
- **Purpose:** Non-shared build glue for `__memmove_chk`.
- **Key symbols/config:** Conditional include of generic `sysdeps/x86_64/memmove_chk.S`.
- **Integration role:** Ensures checked variant exists outside shared libc builds.
- **Risks/study notes:** Low-risk wrapper; build-condition correctness matters.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memmove_chk.c`
- **Purpose:** Shared-lib IFUNC wrapper for `__memmove_chk`.
- **Key symbols/config:** Uses `ifunc-memmove.h`, hidden alias `__GI___memmove_chk`.
- **Integration role:** Fortify memmove dispatch to same implementation family as memmove/memcpy.
- **Risks/study notes:** Shared-only path; static behavior is elsewhere.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/mempcpy.c`
- **Purpose:** IFUNC wrapper for `mempcpy`/`__mempcpy`.
- **Key symbols/config:** Redirects both public/internal names, disables inline redirection pitfalls (`NO_MEMPCPY_STPCPY_REDIRECT`), weak alias for `mempcpy`.
- **Integration role:** Exposes pointer-returning copy API with same backend policy as memmove.
- **Risks/study notes:** Dual hidden versions (`__GI___mempcpy`, `__GI_mempcpy`) are compatibility-sensitive.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/mempcpy_chk-nonshared.S`
- **Purpose:** Non-shared glue for `__mempcpy_chk`.
- **Key symbols/config:** Conditional include of `sysdeps/x86_64/mempcpy_chk.S`.
- **Integration role:** Static/non-shared checked symbol provisioning.
- **Risks/study notes:** Minimal wrapper; low logic risk.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/mempcpy_chk.c`
- **Purpose:** Shared-lib IFUNC wrapper for `__mempcpy_chk`.
- **Key symbols/config:** Includes `ifunc-memmove.h`, hidden version aliasing.
- **Integration role:** Fortify checked mempcpy dispatch.
- **Risks/study notes:** Must remain consistent with `_chk` implementation availability in template instantiations.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/memrchr-avx2-rtm.S`
- **Purpose:** RTM wrapper for AVX2 `memrchr`.
- **Key symbols/config:** Defines RTM symbol/section and RTM-safe zero-upper macros, includes `memrchr-avx2.S`.
- **Integration role:** Provides RTM-specific reverse-search variant for IFUNC selection.
- **Risks/study notes:** Same wrapper pattern as memchr/memcmp RTM files; relies on included base correctness.

