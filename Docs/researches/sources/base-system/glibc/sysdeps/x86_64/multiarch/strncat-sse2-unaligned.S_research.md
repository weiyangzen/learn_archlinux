# Research: sources/base-system/glibc/sysdeps/x86_64/multiarch/strncat-sse2-unaligned.S

Source group: `group-003258-cb5341995616`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcmp-sse2.S`
- Purpose: SSE2 core for `strcmp`, plus macro-specialized builds for `strncmp`, `strcasecmp_l`, and `strncasecmp_l`.
- Key symbols/config: `ISA_SHOULD_BUILD(2)`, `STRCMP_ISA _sse2`, `UPDATE_STRNCMP_COUNTER`, `TOLOWER`, `unaligned_table`, `ashr_0..ashr_15`, `nibble_*` page-boundary handlers.
- Dependencies: `isa-level.h`, `strcmp-naming.h`, `sysdep.h`, optional `locale-defines.h`, locale TSD (`__libc_tsd_LOCALE`), C locale fold table `_nl_C_LC_CTYPE_tolower`.
- Integration role: ISA-v2 path in multiarch dispatch; shared template style used by strncmp/case-insensitive variants via compile-time defines.
- Risks: Very high control-flow complexity (16 alignment cases + tail logic); subtle correctness constraints around `%r11` length accounting and page-cross “nibble” behavior.
- Study notes: Read as two phases: fast first-16 compare, then alignment-dispatch loops; tail resolution uses bitmask/`bsf` to locate first mismatch or NUL.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcmp-sse4_2.S`
- Purpose: SSE4.2 `pcmpistri`-based implementation for `strcmp`-family variants.
- Key symbols/config: `STRCMP_ISA _sse42`, `_SIDD` mode `0x1a` for equal-each/negative-polarity search, `0x3a` in nibble checks, `UPDATE_STRNCMP_COUNTER`.
- Dependencies: `isa-level.h`, `sysdep.h`, `strcmp-naming.h`, optional `locale-defines.h`, locale non-ASCII fallback symbols.
- Integration role: Preferred on CPUs with usable/fast SSE4.2 (runtime-checked by ifunc selector in C wrappers).
- Risks: Flag semantics (`CF/ZF`) from `pcmpistri` drive exits; mistakes here are easy. Page-cross nibble restarts are particularly fragile.
- Study notes: Compare against SSE2 version: same high-level alignment-state machine, but inner compare switched to `pcmpistri`/`palignr`.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcmp.c`
- Purpose: IFUNC resolver for multi-version `strcmp`.
- Key symbols/config: `IFUNC_SELECTOR`, candidates `evex`, `avx2`, `avx2_rtm`, `sse42`, `sse2_unaligned`, `sse2`.
- Dependencies: `init-arch.h`, CPU feature predicates (`X86_ISA_CPU_FEATURE_USABLE_P`, `CPU_FEATURE_USABLE_P`, arch preference flags).
- Integration role: Runtime dispatch entrypoint (`libc_ifunc_redirected`) and hidden alias wiring for shared libc.
- Risks: Dispatch policy depends on nuanced arch flags (`Slow_SSE4_2`, `Prefer_No_VZEROUPPER`, `Fast_Unaligned_Load`), so policy regressions are possible even when code is correct.
- Study notes: Good map of glibc’s priority order and why SSE4.2 is runtime-gated despite ISA level.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcpy-avx2-rtm.S`
- Purpose: RTM-flavored wrapper for AVX2 `strcpy`.
- Key symbols/config: `STRCPY __strcpy_avx2_rtm`, includes `x86-avx-rtm-vecs.h` then `strcpy-avx2.S`.
- Dependencies: Macro layering only; logic lives in included AVX2 source.
- Integration role: Produces RTM-specific symbol variant for ifunc candidates.
- Risks: Behavior drift if wrapper macros and base template assumptions diverge.
- Study notes: Minimal file; inspect included headers for RTM-specific vzeroupper/xtest behavior.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcpy-avx2.S`
- Purpose: AVX2 implementation for `strcpy`/`stpcpy`/`strcat`-style variants (via macros).
- Key symbols/config: `VEC_SIZE` from vector header, `USE_MOVSB_IN_PAGE_CROSS`, `VPCMPEQ`, `VPMIN`, multi-vec loops (`more_1x_vec`, `loop_4x_vec`), page-cross fast path.
- Dependencies: `isa-level.h`, `sysdep.h`, `x86-avx-vecs.h`, optional `strcat-strlen-avx2.h.S`.
- Integration role: Main AVX2 copy backend used by multiple APIs through preprocessor mode switches.
- Risks: Overlapping-copy assumptions are non-`memmove`; correctness relies on strict C string preconditions. Page-cross and short-tail paths are branch-dense.
- Study notes: Pattern is detect-NUL + copy in large chunks, then specialized short-copy epilogues.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcpy-evex.S`
- Purpose: EVEX 256/512-bit implementation family for `{wcs|str}{cpy|stpcpy|strcat}`.
- Key symbols/config: optional masked-store mode (`USE_EVEX_MASKED_STORE=0`), `VPTESTN`/k-mask detection, `VPMIN` 4x loop, `REP_MOVS` in page-cross path.
- Dependencies: `x86-evex256-vecs.h` (unless overridden), `reg-macros.h`, optional strcat helper include.
- Integration role: High-end vector backend for AVX-512-capable targets.
- Risks: k-mask flow and width-dependent branches (32 vs 64-byte vectors) are easy to break; page-cross slow path correctness is critical.
- Study notes: Similar structure to AVX2 file but using mask registers instead of movemask scalars.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcpy-sse2-unaligned.S`
- Purpose: SSE2 unaligned-load implementation for `strcpy`, also macro-expanded for `stpcpy/strncpy/strcat`.
- Key symbols/config: large jump-table machinery (`ExitTable`, optional `ExitStrncpyTable`, `FillTable`), `BRANCH_TO_JMPTBL_ENTRY`, mixed aligned/unaligned 64-byte loops.
- Dependencies: `isa-level.h`, optional `sysdep.h`; multiple compile-time modes (`USE_AS_STRNCPY`, `USE_AS_STPCPY`, `USE_AS_STRCAT`).
- Integration role: Important fallback and also preferred on some CPUs with fast unaligned loads.
- Risks: Very high maintenance burden due to many specialized exits and macro-conditioned control-flow; easy to introduce mode-specific bugs.
- Study notes: Understand by mode: plain copy vs bounded copy with zero-fill vs concat semantics.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcpy-sse2.S`
- Purpose: Baseline SSE2-era scalar-word algorithm for `strcpy/stpcpy`.
- Key symbols/config: magic constant `0xfefefefefefefeff` for NUL detection in 8-byte chunks, 4x unrolled main loop.
- Dependencies: `isa-level.h`, `sysdep.h`, `STRCPY` macro.
- Integration role: Lowest common optimized fallback in x86-64 multiarch set.
- Risks: Older bit-hack logic is compact but non-obvious; changes can silently break edge-byte detection.
- Study notes: Good reference for classic word-at-a-time NUL detection without SIMD-heavy machinery.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcpy.c`
- Purpose: IFUNC glue for multi-version `strcpy`.
- Key symbols/config: `SYMBOL_NAME strcpy`, `#include "ifunc-strcpy.h"`, `libc_ifunc_redirected`.
- Dependencies: `string.h`, ifunc helper header.
- Integration role: Exposes runtime-dispatched `strcpy` symbol and hidden aliasing in shared libc.
- Risks: Dispatch details hidden in helper header; mismatch between declared candidates and built symbols can break resolution.
- Study notes: Thin front-end; real policy lives in `ifunc-strcpy.h`.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcspn-generic.c`
- Purpose: Force-build generic `strcspn` implementation as a callable fallback.
- Key symbols/config: `STRCSPN __strcspn_generic`, includes `string/strcspn.c`, hidden builtin def override.
- Dependencies: `isa-level.h`, optional `sysdep.h`, generic string implementation source.
- Integration role: Used by SSE4.2 `strcspn` when reject set is too long or SIMD path unsuitable.
- Risks: If generic behavior changes, SIMD fallback assumptions must still hold.
- Study notes: This file is mostly namespace/visibility plumbing around shared generic code.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcspn-sse4.c`
- Purpose: SSE4.2 intrinsic implementation of `strcspn` (and `strpbrk` via macro mode).
- Key symbols/config: `_mm_cmpistri` mode `0x2` for “equal-any”; `STRCSPN_GENERIC` fallback when accept/reject set exceeds 16 bytes.
- Dependencies: `nmmintrin.h`, `string.h`, `varshift.h`, generic symbol `__strcspn_generic`.
- Integration role: Fast path when reject set fits SIMD mask and CPU supports SSE4.2.
- Risks: Intrinsic flag/return semantics are subtle; unaligned startup path and mask construction are easy bug vectors.
- Study notes: Important design constraint: only profitable/safe for short reject sets (<=16 incl terminator discovery).

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strcspn.c`
- Purpose: IFUNC wrapper for `strcspn`.
- Key symbols/config: includes `ifunc-sse4_2.h`, redirects `__redirect_strcspn`.
- Dependencies: libc-only conditional build, string prototypes, ifunc helper.
- Integration role: Chooses between SSE4.2 and generic implementations at runtime.
- Risks: Selection policy tied to SSE4.2 helper header; must stay synced with available symbols.
- Study notes: Minimal glue layer.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strlen-avx2-rtm.S`
- Purpose: RTM wrapper for AVX2 `strlen` template.
- Key symbols/config: sets `STRLEN __strlen_avx2_rtm`, RTM-flavored `ZERO_UPPER_VEC_REGISTERS_RETURN`, section suffix `.avx.rtm`.
- Dependencies: included `strlen-avx2.S`.
- Integration role: Provides RTM-specific variant for ifunc dispatch.
- Risks: Wrapper macro mismatch can alter ABI/epilogue behavior.
- Study notes: No algorithm here; all behavior inherited from base AVX2 file.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strlen-avx2.S`
- Purpose: AVX2 implementation for `strlen/strnlen/wcslen/wcsnlen` via macros.
- Key symbols/config: `VPCMPEQ`, `VPMINU`, 32-byte vectors, page-cross path, multi-stage probing (`first_vec_x*`, `loop_4x_vec`, bounded variants).
- Dependencies: `sysdep.h`, ISA-level gating, optional mode macros (`USE_AS_STRNLEN`, `USE_AS_WCSLEN`).
- Integration role: Primary medium/high-performance length scanner for AVX2-capable CPUs.
- Risks: Many mode-dependent arithmetic adjustments (byte vs wchar counts, maxlen clamping).
- Study notes: Strong example of sharing one assembly body across four APIs with careful index math.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strlen-evex-base.S`
- Purpose: Common EVEX base for `strlen/wcslen` with 256 or 512-bit vectors.
- Key symbols/config: width-sensitive macros (`CHAR_PER_VEC`), `VPTESTN`/mask-register workflow, 4x vector loop, specialized return labels by width.
- Dependencies: `sysdep.h`, `reg-macros.h`, vector-width headers supplied by wrappers.
- Integration role: Shared core included by `strlen-evex.S` and `strlen-evex512.S`.
- Risks: Heavy compile-time branching; width-specific label math can regress silently if macros change.
- Study notes: Good candidate to study macro metaprogramming patterns in hand-written asm.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strlen-evex.S`
- Purpose: Instantiate EVEX base with 256-bit vector config.
- Key symbols/config: `STRLEN __strlen_evex`, includes `x86-evex256-vecs.h` + base.
- Dependencies: wrapper-only file.
- Integration role: Produces concrete `__strlen_evex` symbol.
- Risks: None beyond include/config consistency.
- Study notes: Thin instantiation unit.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strlen-evex512.S`
- Purpose: Instantiate EVEX base with 512-bit vector config.
- Key symbols/config: `STRLEN __strlen_evex512`, includes `x86-evex512-vecs.h`.
- Dependencies: wrapper-only file.
- Integration role: Produces high-width EVEX candidate for dispatch.
- Risks: Same as above; correctness mostly in shared base.
- Study notes: Compare with 256-bit wrapper to understand only width-defining delta.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strlen-sse2.S`
- Purpose: SSE2/SSE4.1-compatible implementation for `strlen` and optionally `strnlen`/`wcslen`.
- Key symbols/config: macro `FIND_ZERO` scans 64 bytes using four XMM compares; `PMINU` is `pminub` or `pminud`; several bounded-length exits.
- Dependencies: `sysdep.h`, mode macros `AS_STRNLEN`, `AS_WCSLEN`, optional `OVERFLOW_STRLEN`.
- Integration role: Lower-tier fallback when AVX/EVEX unavailable.
- Risks: Mixed-mode preprocessor complexity; wcslen requires SSE4.1 `pminud` even though file is named sse2.
- Study notes: Entry logic handles page-cross and start-offset masking carefully; useful for understanding legacy vector length scans.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strlen.c`
- Purpose: IFUNC wrapper for `strlen`.
- Key symbols/config: `USE_EVEX512 1`, includes `ifunc-avx2.h`, redirected symbol setup.
- Dependencies: `string.h`, ifunc helper policies.
- Integration role: Runtime resolver for `strlen` variants (AVX2/EVEX/SSE paths).
- Risks: Dispatch behavior depends on helper header and candidate build availability.
- Study notes: Minimal dispatch hook; policy details externalized.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncase.c`
- Purpose: IFUNC-enabled front for `strncasecmp` / `__strncasecmp`.
- Key symbols/config: includes `ifunc-strcasecmp.h`, `libc_ifunc_redirected`, `weak_alias`.
- Dependencies: libc-only build, string prototypes.
- Integration role: Connects public `strncasecmp` to hidden dispatched implementation.
- Risks: Alias/redirect correctness is essential for ABI symbol behavior.
- Study notes: Mirrors other ifunc C wrappers with added weak alias exposure.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncase_l-avx2-rtm.S`
- Purpose: RTM AVX2 instantiation for `strncasecmp_l` path.
- Key symbols/config: `USE_AS_STRCASECMP_L`, `USE_AS_STRNCMP`, includes `strcmp-avx2-rtm.S`.
- Dependencies: macro-template include.
- Integration role: Produces locale-aware bounded case-insensitive compare variant.
- Risks: Template coupling; any base-asm change affects this specialization.
- Study notes: Pure specialization wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncase_l-avx2.S`
- Purpose: AVX2 instantiation for `strncasecmp_l`.
- Key symbols/config: same macro pair, includes `strcmp-avx2.S`.
- Dependencies: template include.
- Integration role: non-RTM AVX2 locale-aware bounded compare candidate.
- Risks: same template coupling.
- Study notes: Direct counterpart of RTM wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncase_l-evex.S`
- Purpose: EVEX instantiation for `strncasecmp_l`.
- Key symbols/config: `USE_AS_STRCASECMP_L`, `USE_AS_STRNCMP`, includes `strcmp-evex.S`.
- Dependencies: template include.
- Integration role: high-end vector candidate for locale-aware bounded compare.
- Risks: inherited from EVEX strcmp template complexity.
- Study notes: Thin adapter.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncase_l-sse2.S`
- Purpose: SSE2 instantiation for `strncasecmp_l`.
- Key symbols/config: `USE_AS_STRNCASECMP_L`, includes `strcmp-sse2.S`.
- Dependencies: template include.
- Integration role: ISA-v2 fallback for locale-aware bounded compare.
- Risks: inherits heavy alignment/page-cross complexity of base.
- Study notes: Macro define differs from AVX variants (`USE_AS_STRNCASECMP_L` vs dual define style).

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncase_l-sse4_2.S`
- Purpose: SSE4.2 instantiation for `strncasecmp_l`.
- Key symbols/config: `USE_AS_STRNCASECMP_L`, includes `strcmp-sse4_2.S`.
- Dependencies: template include.
- Integration role: SSE4.2 locale-aware bounded compare candidate.
- Risks: `pcmpistri` flag-based flow inherited from base.
- Study notes: Wrapper parallels SSE2 version.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncase_l.c`
- Purpose: IFUNC wrapper for `strncasecmp_l` / `__strncasecmp_l`.
- Key symbols/config: includes `ifunc-strcasecmp.h`, weak alias and hidden shared alias.
- Dependencies: libc-only wrapper with string redirects.
- Integration role: dispatches among AVX/EVEX/SSE specialized `strncasecmp_l` implementations.
- Risks: symbol aliasing must remain consistent for internal/external callers.
- Study notes: structurally identical to `strncase.c` with `_l` symbol set.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncat-avx2-rtm.S`
- Purpose: RTM wrapper instantiating AVX2 `strncat`.
- Key symbols/config: `STRNCAT __strncat_avx2_rtm`, includes RTM vec header and `strncat-avx2.S`.
- Dependencies: wrapper include pattern.
- Integration role: RTM candidate in strncat ifunc set.
- Risks: none beyond macro/include consistency.
- Study notes: no standalone algorithm.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncat-avx2.S`
- Purpose: AVX2 implementation of `strncat`/`wcsncat` style append with bounded source length.
- Key symbols/config: initial destination-end scan via included `strcat-strlen-avx2.h.S`, then source copy with NUL detection, bounded tails, page-cross logic.
- Dependencies: `sysdep.h`, `x86-avx-vecs.h`, `strncpy-or-cat-overflow-def.h`.
- Integration role: main AVX2 bounded concatenation backend.
- Risks: Must both honor length bound and enforce terminal NUL; many branches for short/long/page-cross paths.
- Study notes: Conceptually “find end of dst + bounded strcpy-like copy + explicit terminator”.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncat-evex.S`
- Purpose: EVEX `{wcs|str}ncat` implementation.
- Key symbols/config: optional masked small-copy mode (disabled), k-mask null detection, `REP_MOVS` page-cross fallback, vectorized multi-vec copy loops.
- Dependencies: `sysdep.h`, EVEX vector headers, `reg-macros.h`, overflow helper include.
- Integration role: high-end bounded concat backend.
- Risks: Width/mode-dependent branches and mask handling; correctness around length accounting after alignment adjustments.
- Study notes: Similar flow to AVX2 version but with mask-register primitives.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncat-sse2-unaligned.S`
- Purpose: Instantiate SSE2 unaligned strcat template as `strncat`.
- Key symbols/config: `USE_AS_STRNCAT`, `STRCAT STRNCAT`, includes `strcat-sse2-unaligned.S`.
- Dependencies: wrapper over shared SSE2-unaligned concat implementation.
- Integration role: SSE2 fallback candidate for `strncat`.
- Risks: behavior entirely inherited from included template.
- Study notes: very thin macro alias file.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncat.c`
- Purpose: IFUNC wrapper for `strncat`.
- Key symbols/config: includes `ifunc-strncpy.h`, `libc_ifunc_redirected`, `strong_alias(strncat, __strncat)`.
- Dependencies: string headers and ifunc helper.
- Integration role: runtime dispatch and ABI alias provisioning.
- Risks: dependency on shared ifunc policy file designed for strncpy/related ops.
- Study notes: dispatch policy not in file; inspect helper for candidate ordering.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncmp-avx2-rtm.S`
- Purpose: RTM instantiation of AVX2 `strncmp`.
- Key symbols/config: `USE_AS_STRNCMP 1`, include `strcmp-avx2-rtm.S`.
- Dependencies: template include.
- Integration role: RTM candidate for bounded compare.
- Risks: inherited from strcmp AVX2 template.
- Study notes: minimal wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncmp-avx2.S`
- Purpose: AVX2 instantiation of `strncmp`.
- Key symbols/config: `USE_AS_STRNCMP 1`, include `strcmp-avx2.S`.
- Dependencies: template include.
- Integration role: primary AVX2 bounded compare backend.
- Risks: inherited template complexity.
- Study notes: no independent logic.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncmp-evex.S`
- Purpose: EVEX instantiation of `strncmp`.
- Key symbols/config: `USE_AS_STRNCMP 1`, include `strcmp-evex.S`.
- Dependencies: template include.
- Integration role: AVX-512-class bounded compare backend.
- Risks: inherited from EVEX strcmp implementation.
- Study notes: thin wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncmp-sse2.S`
- Purpose: SSE2 instantiation of `strncmp`.
- Key symbols/config: `#define USE_AS_STRNCMP`, include `strcmp-sse2.S`.
- Dependencies: template include.
- Integration role: fallback bounded compare.
- Risks: inherited complexity around alignment/page-cross and length counter.
- Study notes: simple macro bridge.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncmp-sse4_2.S`
- Purpose: SSE4.2 instantiation of `strncmp`.
- Key symbols/config: `#define USE_AS_STRNCMP`, include `strcmp-sse4_2.S`.
- Dependencies: template include.
- Integration role: SSE4.2 bounded compare candidate.
- Risks: inherited `pcmpistri` flag-driven behavior.
- Study notes: parallel to SSE2 wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncmp.c`
- Purpose: IFUNC resolver for multi-version `strncmp`.
- Key symbols/config: candidate order `evex`/`avx2_rtm`/`avx2` then `sse42` (if not slow) then `sse2`.
- Dependencies: `init-arch.h`, CPU feature macros and arch preference flags.
- Integration role: runtime function selection for bounded string compare.
- Risks: no `sse2_unaligned` candidate unlike `strcmp`; performance behavior differs intentionally.
- Study notes: Resolver logic closely mirrors `strcmp.c` minus unaligned SSE2 branch.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncpy-avx2-rtm.S`
- Purpose: RTM wrapper for AVX2 `strncpy`.
- Key symbols/config: `STRNCPY __strncpy_avx2_rtm`, includes RTM vec header + `strncpy-avx2.S`.
- Dependencies: wrapper-only.
- Integration role: RTM candidate for bounded copy.
- Risks: macro/inclusion drift.
- Study notes: algorithm lives in base AVX2 file.

### `sources/base-system/glibc/sysdeps/x86_64/multiarch/strncpy-avx2.S`
- Purpose: AVX2 implementation of `strncpy`/`wcsncpy` (and `stpncpy` modes via macros).
- Key symbols/config: length prefilter (`len-1` pattern), overflow fallback label (`OVERFLOW_STRCPY`), vector copy with NUL detection, zero-fill engine (`zfill_*`), page-cross handling.
- Dependencies: `sysdep.h`, `x86-avx-vecs.h`, `strncpy-or-cat-overflow-def.h`.
- Integration role: primary AVX2 bounded-copy backend, including required tail zero-fill semantics.
- Risks: `strncpy` semantics are tricky (padding with NUL up to n); many branches combine copy and zfill with mode-dependent return calculations.
- Study notes: Read with two outcomes in mind: found NUL before bound (copy + pad) vs exhausted bound (copy-only).

