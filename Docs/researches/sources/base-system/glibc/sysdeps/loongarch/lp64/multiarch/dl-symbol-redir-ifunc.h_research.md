# Research: sources/base-system/glibc/sysdeps/loongarch/lp64/multiarch/dl-symbol-redir-ifunc.h

Source group: `group-002767-67b77cae8cbd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/loongarch/lp64/multiarch/Makefile`
- **Purpose:** Registers LoongArch LP64 multiarch string/memory routine objects for `subdir=string`.
- **Important symbols/config:** `sysdep_routines += ...` includes aligned/unaligned/LSX/LASX variants.
- **Dependencies/integration:** Build-system entry point; drives which `.S/.c` files participate in IFUNC-capable libc.
- **Risks/study notes:** List must stay synchronized with `ifunc-impl-list.c`; missing entries cause dead code or unresolved symbol paths.

## FILE: `.../dl-symbol-redir-ifunc.h`
- **Purpose:** Early loader/static redirection of a few symbols to safe baseline implementations.
- **Important symbols/config:** Under `#ifndef SHARED`: `memset=__memset_aligned`, `memcmp=__memcmp_aligned`, `strlen=__strlen_aligned`.
- **Dependencies/integration:** Used for loader/static-init paths before full IFUNC relocation context.
- **Risks/study notes:** Header guard name `_DL_IFUNC_GENERIC_H` is generic/misleading; redirection scope is narrow by design.

## FILE: `.../ifunc-impl-list.c`
- **Purpose:** Central runtime enumeration of IFUNC implementations per API on LoongArch64.
- **Important symbols/config:** `__libc_ifunc_impl_list`, `IFUNC_IMPL`, `IFUNC_IMPL_ADD`, `SUPPORT_LASX/LSX/UAL`, `__loongarch_soft_float`.
- **Dependencies/integration:** Ties symbol names to concrete impl symbols (`__memcpy_lasx`, etc.) for resolver/testing infra.
- **Risks/study notes:** This is the authoritative registry; drift vs Makefile/headers breaks selection consistency.

## FILE: `.../ifunc-lasx.h`
- **Purpose:** Generic selector template for functions that support LASX/LSX/unaligned/aligned fallbacks.
- **Important symbols/config:** `IFUNC_SELECTOR`, `OPTIMIZE(lasx|lsx|unaligned|aligned)`, `SUPPORT_*`.
- **Dependencies/integration:** Included by multiple wrapper `.c` files (`memcpy/memmove/memset/strcpy/stpcpy`).
- **Risks/study notes:** Priority order is performance-critical and ABI-visible behavior for overlap-safe families.

## FILE: `.../ifunc-memchr.h`
- **Purpose:** `memchr`-specific IFUNC selector (LASX → LSX → aligned).
- **Important symbols/config:** No unaligned path; `OPTIMIZE(aligned)` baseline.
- **Dependencies/integration:** Included by `memchr.c`.
- **Risks/study notes:** Assumes aligned scalar impl handles all addresses correctly.

## FILE: `.../ifunc-memcmp.h`
- **Purpose:** `memcmp` selector (LASX → LSX → aligned).
- **Important symbols/config:** Soft-float excludes vector entries.
- **Dependencies/integration:** Included by `memcmp.c`.
- **Risks/study notes:** No UAL branch; scalar aligned path must handle mixed alignment robustly.

## FILE: `.../ifunc-memrchr.h`
- **Purpose:** `memrchr` selector (LASX → LSX → generic C fallback).
- **Important symbols/config:** Baseline symbol is `OPTIMIZE(generic)`.
- **Dependencies/integration:** Included by `memrchr.c`.
- **Risks/study notes:** Generic fallback likely slower but safest for broad compatibility.

## FILE: `.../ifunc-rawmemchr.h`
- **Purpose:** `rawmemchr` selector (LASX → LSX → aligned).
- **Important symbols/config:** No unaligned/generic fallback symbol exposed here.
- **Dependencies/integration:** Used by `rawmemchr.c`.
- **Risks/study notes:** `rawmemchr` has no length bound; correctness depends on guaranteed terminator in caller contract.

## FILE: `.../ifunc-strchr.h`
- **Purpose:** `strchr` selector (LASX → LSX → aligned).
- **Important symbols/config:** Same gating pattern with `__loongarch_soft_float`.
- **Dependencies/integration:** Used by `strchr.c`.
- **Risks/study notes:** Vector impls must preserve exact `NULL` return semantics.

## FILE: `.../ifunc-strchrnul.h`
- **Purpose:** `strchrnul` selector (LASX → LSX → aligned).
- **Important symbols/config:** Reuses same variant hierarchy as `strchr`.
- **Dependencies/integration:** Used by `strchrnul.c`.
- **Risks/study notes:** Needs strict distinction from `strchr` behavior at missing-char case.

## FILE: `.../ifunc-strcmp.h`
- **Purpose:** `strcmp` selector (LSX → aligned; no LASX entry).
- **Important symbols/config:** Only `OPTIMIZE(lsx)` vectorized option.
- **Dependencies/integration:** Used by `strcmp.c`.
- **Risks/study notes:** Asymmetric optimization vs other functions may reflect perf tradeoff or implementation availability.

## FILE: `.../ifunc-strlen.h`
- **Purpose:** `strlen` selector (LASX → LSX → aligned).
- **Important symbols/config:** Standard tri-level hierarchy.
- **Dependencies/integration:** Used by `strlen.c`.
- **Risks/study notes:** Hot path; resolver choice materially affects system-wide string-heavy workloads.

## FILE: `.../ifunc-strncmp.h`
- **Purpose:** `strncmp` selector (LSX → aligned).
- **Important symbols/config:** No LASX branch.
- **Dependencies/integration:** Used by `strncmp.c`.
- **Risks/study notes:** Bound-limited compare logic is subtle; scalar fallback remains critical.

## FILE: `.../ifunc-strnlen.h`
- **Purpose:** `strnlen` selector (LASX → LSX → aligned).
- **Important symbols/config:** Standard LASX/LSX gating.
- **Dependencies/integration:** Used by `strnlen.c`.
- **Risks/study notes:** Must preserve min(length, limit) behavior under vector tail handling.

## FILE: `.../ifunc-strrchr.h`
- **Purpose:** `strrchr` selector (LASX → LSX → aligned). *(Referenced, file body not shown in work item.)*
- **Important symbols/config:** Expected same pattern as other `ifunc-*.h`.
- **Dependencies/integration:** Included by `strrchr.c`.
- **Risks/study notes:** Reverse-search vector tails are error-prone; verify mask/CLZ logic in impls.

## FILE: `.../memchr-aligned.S`
- **Purpose:** Scalar word-at-a-time `memchr`.
- **Important symbols/config:** `MEMCHR_NAME`, zero-byte trick (`sub/andn`), `ctz` for hit index.
- **Dependencies/integration:** Baseline for IFUNC and non-libc builds.
- **Risks/study notes:** Tail mask math and first unaligned head handling are the key correctness points.

## FILE: `.../memchr-lasx.S`
- **Purpose:** LASX vector `memchr` for high-throughput scanning.
- **Important symbols/config:** `xvseq.b`, `xvmsknz.b`, mask extraction via `xvpickve`/`movfr2gr`.
- **Dependencies/integration:** Enabled only in libc + hard-float builds.
- **Risks/study notes:** Complex end-mask path (`L(end)`) must avoid reading past logical length.

## FILE: `.../memchr-lsx.S`
- **Purpose:** LSX vector `memchr`.
- **Important symbols/config:** Similar to LASX but 32-byte lanes and `ctz.w`.
- **Dependencies/integration:** Mid-tier vector fallback when LASX absent.
- **Risks/study notes:** 32-bit mask operations (`srl.w`) need careful bounds handling for tail bytes.

## FILE: `.../memchr.c`
- **Purpose:** IFUNC wrapper binding `memchr` to selected impl.
- **Important symbols/config:** `libc_ifunc_redirected`, optional shared hidden alias.
- **Dependencies/integration:** Includes `ifunc-memchr.h`; entry point exported through libc.
- **Risks/study notes:** Wrapper correctness depends on consistent symbol names across asm files.

## FILE: `.../memcmp-aligned.S`
- **Purpose:** Scalar `memcmp` supporting aligned and mixed-alignment cases.
- **Important symbols/config:** Distinct aligned/unaligned loops, first-difference byte extraction.
- **Dependencies/integration:** Baseline impl for IFUNC and fallback environments.
- **Risks/study notes:** Sign of return value and first differing byte selection are subtle in merged-alignment paths.

## FILE: `.../memcmp-lasx.S`
- **Purpose:** LASX vector `memcmp`, with short-size fast paths and aligned bulk loops.
- **Important symbols/config:** `xvseq.b`, per-block equality masks, `vshuf` to isolate first mismatch byte.
- **Dependencies/integration:** Selected when LASX available.
- **Risks/study notes:** Multiple thresholds (16/32/64/128/160) and alignment transitions are high regression risk.

## FILE: `.../memcmp-lsx.S`
- **Purpose:** LSX vector `memcmp` including heavy unaligned handling.
- **Important symbols/config:** `L(INDEX)` shuffle table, aligned vs unaligned sub-algorithms, sign-fix masking.
- **Dependencies/integration:** LSX path when LASX unavailable.
- **Risks/study notes:** Most complex control flow in this set; high risk around unaligned merge and final sign correction.

## FILE: `.../memcmp.c`
- **Purpose:** IFUNC wrapper for `memcmp` plus aliases (`bcmp`, `__memcmpeq`).
- **Important symbols/config:** `weak_alias`, `strong_alias`, hidden defs.
- **Dependencies/integration:** Uses `ifunc-memcmp.h`; exports compatibility symbols.
- **Risks/study notes:** Alias behavior must remain consistent for callers expecting `bcmp`/`__memcmpeq` semantics.

## FILE: `.../memcpy-aligned.S`
- **Purpose:** Scalar aligned `memcpy` plus `memmove` entry with overlap backward copy.
- **Important symbols/config:** `MEMCPY_NAME`, `MEMMOVE_NAME`, macro blocks `LD_64`/`ST_64`, forward/backward engines.
- **Dependencies/integration:** Core baseline for both memcpy/memmove aligned variants.
- **Risks/study notes:** Shared file for two APIs increases coupling; overlap branch correctness is critical.

## FILE: `.../memcpy-lasx.S`
- **Purpose:** Placeholder noting LASX `memcpy` lives in `memmove-lasx.S`.
- **Important symbols/config:** No code, only comment.
- **Dependencies/integration:** Build target still needed for routine naming completeness.
- **Risks/study notes:** Indirection can confuse source tracking during performance debugging.

## FILE: `.../memcpy-lsx.S`
- **Purpose:** Placeholder noting LSX `memcpy` lives in `memmove-lsx.S`.
- **Important symbols/config:** No local symbols.
- **Dependencies/integration:** Mirrors LASX structure.
- **Risks/study notes:** Same traceability risk as above.

## FILE: `.../memcpy-unaligned.S`
- **Purpose:** Scalar unaligned `memcpy` optimized by size tiers and long-copy loops.
- **Important symbols/config:** `MEMCPY_NAME`, block macros, threshold branches (16/32/64/128+).
- **Dependencies/integration:** Chosen via `SUPPORT_UAL` from generic IFUNC selector.
- **Risks/study notes:** Relies on front/back fixed writes for small/medium sizes; verify for near-overlap assumptions (memcpy UB aside).

## FILE: `.../memcpy.c`
- **Purpose:** IFUNC wrapper for `memcpy` using generic LASX selector header.
- **Important symbols/config:** `libc_ifunc_redirected`, shared hidden version stanza.
- **Dependencies/integration:** Includes `ifunc-lasx.h`.
- **Risks/study notes:** `__attribute_copy__ (memcmp)` in hidden stanza looks suspicious/likely typo; worth upstream verification.

## FILE: `.../memmove-aligned.S`
- **Purpose:** Stub comment; aligned `memmove` implemented in `memcpy-aligned.S`.
- **Important symbols/config:** No executable code.
- **Dependencies/integration:** Source organization marker only.
- **Risks/study notes:** Easy to miss when auditing memmove behavior.

## FILE: `.../memmove-lasx.S`
- **Purpose:** Combined LASX `memcpy` and `memmove` with overlap-aware forward/backward vector copying.
- **Important symbols/config:** `MEMCPY_NAME`, `MEMMOVE_NAME`, large block loops (`256/128/64/32`).
- **Dependencies/integration:** Supplies actual LASX routines referenced by IFUNC.
- **Risks/study notes:** Backward path (`L(copy_back)`) is intricate; off-by-one boundaries and saved edge vectors are key review points.

## FILE: `.../memmove-lsx.S`
- **Purpose:** Combined LSX `memcpy`/`memmove`, includes aligned and unaligned vector pipelines.
- **Important symbols/config:** `L(INDEX)` table for shuffles, separate forward/backward unaligned engines.
- **Dependencies/integration:** LSX analog to LASX file.
- **Risks/study notes:** Many state transitions between vector registers; correctness risk highest in unaligned backward copies.

## FILE: `.../memmove-unaligned.S`
- **Purpose:** Scalar unaligned `memmove` with explicit forward/backward long-copy engines.
- **Important symbols/config:** overlap check (`sub.d a7,a0,a1; bltu a7,a2`), macro block moves.
- **Dependencies/integration:** `SUPPORT_UAL` branch target for memmove IFUNC.
- **Risks/study notes:** Jump-table style tail handling (`pcaddi` computed jumps) is fast but hard to maintain/debug.

## FILE: `.../memmove.c`
- **Purpose:** IFUNC wrapper for memmove resolving to `__libc_memmove`, then strong alias to `memmove`.
- **Important symbols/config:** `libc_ifunc_redirected`, `strong_alias`.
- **Dependencies/integration:** Includes `ifunc-lasx.h`.
- **Risks/study notes:** Alias layering means symbol-resolution bugs can affect both libc-private and public entry points.

## FILE: `.../memrchr-generic.c`
- **Purpose:** Generic C fallback by including shared `string/memrchr.c`.
- **Important symbols/config:** `MEMRCHR` macro renamed to `__memrchr_generic`.
- **Dependencies/integration:** Used as fallback in IFUNC list/header.
- **Risks/study notes:** Performance baseline only; correctness anchor for vector variants.

## FILE: `.../memrchr-lasx.S`
- **Purpose:** LASX reverse byte search (`memrchr`).
- **Important symbols/config:** backward block scan, mask creation, `clz` to locate last match.
- **Dependencies/integration:** Selected when LASX available.
- **Risks/study notes:** Reverse indexing arithmetic (`a3+63 - clz`) is easy to off-by-one.

## FILE: `.../memrchr-lsx.S`
- **Purpose:** LSX reverse byte search.
- **Important symbols/config:** Similar structure to LASX with 32-byte chunks and `clz.w`.
- **Dependencies/integration:** LSX fallback.
- **Risks/study notes:** 32-bit mask path needs careful handling on LP64 register semantics.

## FILE: `.../memrchr.c`
- **Purpose:** IFUNC wrapper exporting `__memrchr` and weak alias `memrchr`.
- **Important symbols/config:** `libc_ifunc_redirected`, `libc_hidden_def`, `weak_alias`.
- **Dependencies/integration:** Includes `ifunc-memrchr.h`.
- **Risks/study notes:** Public symbol is weak alias; internal users may bind differently in shared/static modes.

## FILE: `.../memset-aligned.S`
- **Purpose:** Scalar aligned `memset` with small-size jump table and bulk 64-byte stores.
- **Important symbols/config:** replicated byte pattern via `bstrins`, `L(short_data)` dispatch.
- **Dependencies/integration:** Baseline memset implementation.
- **Risks/study notes:** Jump-target arithmetic must stay exactly in sync with labeled short-write blocks.

## FILE: `.../memset-lasx.S`
- **Purpose:** LASX vector memset with size-tiered fast paths and 256-byte loops.
- **Important symbols/config:** `xvreplgr2vr.b`, tail store strategy (`end_less_*`).
- **Dependencies/integration:** Top-tier memset path when LASX present.
- **Risks/study notes:** Writes both head and tail eagerly for mid sizes; correctness depends on overlap-safe self-write behavior (valid for memset).

## FILE: `.../memset-lsx.S`
- **Purpose:** LSX vector memset, analogous to LASX but 16-byte lanes and 128-byte loops.
- **Important symbols/config:** `vreplgr2vr.b`, alignment adjust then loop.
- **Dependencies/integration:** LSX fallback path.
- **Risks/study notes:** Similar tail-write correctness concerns; simpler than LASX but still branch-dense.

## FILE: `.../memset-unaligned.S`
- **Purpose:** Scalar unaligned memset optimized for medium/large sizes.
- **Important symbols/config:** `ST_128` macro, front alignment + bulk/tail fill.
- **Dependencies/integration:** Used when `SUPPORT_UAL`.
- **Risks/study notes:** Initial unconditional store at original ptr plus aligned loop must avoid tail omission.

## FILE: `.../memset.c`
- **Purpose:** IFUNC wrapper for memset.
- **Important symbols/config:** `libc_ifunc_redirected`, shared hidden alias.
- **Dependencies/integration:** Uses `ifunc-lasx.h`.
- **Risks/study notes:** Selection order includes UAL before aligned; platform feature detection quality matters.

## FILE: `.../rawmemchr-aligned.S`
- **Purpose:** Scalar `rawmemchr` (unbounded search until byte found).
- **Important symbols/config:** dual path for search byte zero vs non-zero, zero-byte detection tricks.
- **Dependencies/integration:** Baseline rawmemchr impl.
- **Risks/study notes:** Contract assumes target byte exists; otherwise it may scan indefinitely/fault.

## FILE: `.../rawmemchr-lasx.S`
- **Purpose:** LASX `rawmemchr`.
- **Important symbols/config:** initial partial-mask via arithmetic shift, loop over 64-byte chunks.
- **Dependencies/integration:** LASX-accelerated rawmemchr.
- **Risks/study notes:** Initial mask computation uses pointer-derived shift; correctness depends on intended low-bit behavior.

## FILE: `.../rawmemchr-lsx.S`
- **Purpose:** LSX `rawmemchr`.
- **Important symbols/config:** 32-byte chunk analog of LASX version.
- **Dependencies/integration:** LSX fallback.
- **Risks/study notes:** Same unbounded-search caveat; 32-bit mask ops should be reviewed for sign/shift edge cases.

## FILE: `.../rawmemchr.c`
- **Purpose:** IFUNC wrapper for `rawmemchr`/`__rawmemchr`.
- **Important symbols/config:** dual redirection macros, weak alias, shared hidden version.
- **Dependencies/integration:** includes `ifunc-rawmemchr.h`.
- **Risks/study notes:** Multiple symbol redirects increase chance of mismatch if names change in asm.

## FILE: `.../stpcpy-aligned.S`
- **Purpose:** Reuses `strcpy-aligned.S` to build `stpcpy` variant.
- **Important symbols/config:** `USE_AS_STPCPY`, `STRCPY STPCPY`, optional weak alias outside libc.
- **Dependencies/integration:** Thin compile-time specialization.
- **Risks/study notes:** Behavior parity relies entirely on shared `strcpy` core code paths.

## FILE: `.../stpcpy-lasx.S`
- **Purpose:** LASX `stpcpy` wrapper around `strcpy-lasx.S`.
- **Important symbols/config:** defines `STPCPY`, `USE_AS_STPCPY`.
- **Dependencies/integration:** No standalone algorithm.
- **Risks/study notes:** Any `strcpy-lasx` regression directly hits `stpcpy`.

## FILE: `.../stpcpy-lsx.S`
- **Purpose:** LSX `stpcpy` wrapper around `strcpy-lsx.S`.
- **Important symbols/config:** same macro pattern.
- **Dependencies/integration:** Template inclusion.
- **Risks/study notes:** Same coupling as LASX wrapper.

## FILE: `.../stpcpy-unaligned.S`
- **Purpose:** Unaligned `stpcpy` wrapper around `strcpy-unaligned.S`.
- **Important symbols/config:** macro remap only.
- **Dependencies/integration:** Provides UAL candidate for IFUNC.
- **Risks/study notes:** UAL selector priority affects whether this variant is commonly exercised.

## FILE: `.../stpcpy.c`
- **Purpose:** IFUNC wrapper for `__stpcpy` and public `stpcpy`.
- **Important symbols/config:** redirect macros, `NO_MEMPCPY_STPCPY_REDIRECT`, hidden versions for both names.
- **Dependencies/integration:** uses `ifunc-lasx.h` selector.
- **Risks/study notes:** Two hidden-version exports raise ABI sensitivity in shared builds.

## FILE: `.../strchr-aligned.S`
- **Purpose:** Scalar `strchr` using parallel zero/target detection.
- **Important symbols/config:** computes masks for both NUL and target; returns null if NUL comes first.
- **Dependencies/integration:** baseline strchr.
- **Risks/study notes:** Correct ordering between target-hit and terminator-hit is core correctness property.

## FILE: `.../strchr-lasx.S`
- **Purpose:** LASX `strchr`/`strchrnul` shared core (via `AS_STRCHRNUL`).
- **Important symbols/config:** `xvmin` between byte-equality mask and zero mask; optional null-check branch.
- **Dependencies/integration:** Included directly for `strchrnul-lasx`.
- **Risks/study notes:** Dual-use macro mode must preserve distinct API semantics.

## FILE: `.../strchr-lsx.S`
- **Purpose:** LSX `strchr`/`strchrnul` shared core.
- **Important symbols/config:** similar dual-mode with `AS_STRCHRNUL`.
- **Dependencies/integration:** Included by `strchrnul-lsx.S`.
- **Risks/study notes:** File comment says “strlen” (likely typo); code is clearly strchr-family.

## FILE: `.../strchr.c`
- **Purpose:** IFUNC wrapper for `strchr`; also `index` weak alias.
- **Important symbols/config:** `libc_ifunc_redirected`, `weak_alias(strchr,index)`.
- **Dependencies/integration:** selector from `ifunc-strchr.h`.
- **Risks/study notes:** Alias compatibility matters for legacy BSD-style callers.

## FILE: `.../strchrnul-aligned.S`
- **Purpose:** Scalar `strchrnul` variant (returns end pointer on miss).
- **Important symbols/config:** same mask core as `strchr-aligned` but no null-on-miss masking.
- **Dependencies/integration:** baseline for `strchrnul`.
- **Risks/study notes:** Must never return `NULL`; easy to regress if refactoring with strchr code.

## FILE: `.../strchrnul-lasx.S`
- **Purpose:** Binds `STRCHR` to `__strchrnul_lasx` and reuses `strchr-lasx.S`.
- **Important symbols/config:** `AS_STRCHRNUL` macro toggles semantics.
- **Dependencies/integration:** Template include only.
- **Risks/study notes:** Shared core correctness hinges on macro-guarded terminal handling.

## FILE: `.../strchrnul-lsx.S`
- **Purpose:** LSX template wrapper for `strchrnul`.
- **Important symbols/config:** same as LASX wrapper.
- **Dependencies/integration:** Includes `strchr-lsx.S`.
- **Risks/study notes:** Keep wrapper macros in sync with upstream shared core expectations.

## FILE: `.../strchrnul.c`
- **Purpose:** IFUNC wrapper for `__strchrnul` and weak alias `strchrnul`.
- **Important symbols/config:** dual redirect macros, hidden version in shared mode.
- **Dependencies/integration:** includes `ifunc-strchrnul.h`.
- **Risks/study notes:** Hidden mapping references `__redirect_strchrnul`; symbol naming consistency should be double-checked in link maps.

## FILE: `.../strcmp-aligned.S`
- **Purpose:** Scalar `strcmp` handling aligned and unaligned sources.
- **Important symbols/config:** zero-byte detect + first-diff extraction + sign correction with swap mask.
- **Dependencies/integration:** baseline strcmp.
- **Risks/study notes:** Unaligned merge path is complex; return sign logic must match standard lexicographic semantics.

## FILE: `.../strcmp-lsx.S`
- **Purpose:** LSX vector `strcmp` with separate aligned/unaligned routines.
- **Important symbols/config:** `L(INDEX)` shuffle table, `vfrstpi` to locate mismatch/null.
- **Dependencies/integration:** only vectorized strcmp candidate in IFUNC.
- **Risks/study notes:** Unaligned sign-correction masking with `a4` is subtle and easy to break.

## FILE: `.../strcmp.c`
- **Purpose:** IFUNC wrapper for strcmp.
- **Important symbols/config:** `ifunc-strcmp.h`, hidden version export.
- **Dependencies/integration:** connects public `strcmp` to selected impl.
- **Risks/study notes:** No LASX path by design; performance tuning decisions likely centralized here.

## FILE: `.../strcpy-aligned.S`
- **Purpose:** Scalar aligned core used for both `strcpy` and `stpcpy`.
- **Important symbols/config:** `USE_AS_STPCPY` changes return value; aligned/unaligned source handling with zero-byte detection.
- **Dependencies/integration:** Included by `stpcpy-aligned.S`.
- **Risks/study notes:** Dual-API sharing is efficient but increases maintenance risk for return-pointer semantics.

## FILE: `.../strcpy-lasx.S`
- **Purpose:** LASX `strcpy`/`stpcpy` with page-cross-safe startup and aligned/unaligned loops.
- **Important symbols/config:** `dstend` macro (depends on `USE_AS_STPCPY`), `page_cross_*` paths.
- **Dependencies/integration:** reused by LASX `stpcpy`.
- **Risks/study notes:** Page-boundary logic is high-risk but essential to avoid speculative faulting on wide loads.

## FILE: `.../strcpy-lsx.S`
- **Purpose:** LSX `strcpy`/`stpcpy` with shuffle-table unaligned handling.
- **Important symbols/config:** `L(INDEX)` table, conditional `USE_AS_STPCPY` return behavior.
- **Dependencies/integration:** reused by LSX `stpcpy`.
- **Risks/study notes:** Unaligned tail store path (`a2 - a3` adjustments) is a likely bug hotspot.

## FILE: `.../strcpy-unaligned.S`
- **Purpose:** Scalar unaligned `strcpy`/`stpcpy` with page-cross guard.
- **Important symbols/config:** replicated-byte zero detection, `dstend` macro for API mode.
- **Dependencies/integration:** reused by unaligned `stpcpy`.
- **Risks/study notes:** Page-cross and small-tail logic must keep null terminator placement exact.

## FILE: `.../strcpy.c`
- **Purpose:** IFUNC wrapper for `strcpy`.
- **Important symbols/config:** uses generic `ifunc-lasx.h` selector and hidden shared symbol export.
- **Dependencies/integration:** connects to aligned/ual/vector asm variants.
- **Risks/study notes:** UAL preference in selector may outweigh aligned scalar for some CPUs; benchmark sensitivity.

## FILE: `.../strlen-aligned.S`
- **Purpose:** Scalar `strlen` using word-at-a-time zero-byte detection.
- **Important symbols/config:** two-phase loop (`7-bit` quick check then full check), `ctz` index extraction.
- **Dependencies/integration:** baseline strlen path.
- **Risks/study notes:** False-positive filtering between quick and full checks is subtle but intentional.

## FILE: `.../strlen-lasx.S`
- **Purpose:** LASX `strlen`.
- **Important symbols/config:** initial partial mask via arithmetic shift, then 32-byte vector loop.
- **Dependencies/integration:** highest-priority strlen candidate.
- **Risks/study notes:** Assumes safe wide loads along scan path; page-boundary behavior merits targeted tests.

## FILE: `.../strlen-lsx.S`
- **Purpose:** LSX `strlen`.
- **Important symbols/config:** 32-byte loop with `vmin` zero detection and mask extraction.
- **Dependencies/integration:** LSX fallback.
- **Risks/study notes:** Similar initial shift-mask assumptions as LASX version.

## FILE: `.../strlen.c`
- **Purpose:** IFUNC wrapper for `strlen`.
- **Important symbols/config:** `ifunc-strlen.h`, hidden shared mapping.
- **Dependencies/integration:** standard multiarch bind point.
- **Risks/study notes:** Early-loader redirection in `dl-symbol-redir-ifunc.h` makes baseline impl extra important.

## FILE: `.../strncmp-aligned.S`
- **Purpose:** Scalar `strncmp` with length bound and aligned/unaligned paths.
- **Important symbols/config:** decremented length counter strategy, mismatch/zero masking with bound checks.
- **Dependencies/integration:** baseline strncmp.
- **Risks/study notes:** Bound handling intertwined with zero detection; off-by-one mistakes are easy here.

## FILE: `.../strncmp-lsx.S`
- **Purpose:** LSX vector `strncmp`, aligned + unaligned routines with explicit length gating.
- **Important symbols/config:** `L(INDEX)` shuffle table, early-end masking when remaining bytes < vector width.
- **Dependencies/integration:** only vector strncmp path.
- **Risks/study notes:** Complex end-with-len fallback logic should be stress-tested around boundaries 15/16/31/32.

## FILE: `.../strncmp.c`
- **Purpose:** IFUNC wrapper for `strncmp`.
- **Important symbols/config:** selector via `ifunc-strncmp.h`.
- **Dependencies/integration:** exports public symbol and hidden shared alias.
- **Risks/study notes:** No LASX path; verify intended on target hardware/perf data.

## FILE: `.../strnlen-aligned.S`
- **Purpose:** Scalar `strnlen` with bounded scan and zero-byte detection.
- **Important symbols/config:** returns `a1` on no NUL within bound; uses mask to clamp result.
- **Dependencies/integration:** baseline strnlen.
- **Risks/study notes:** Bound arithmetic (`a1-1`, byte windows) is subtle near very small lengths.

## FILE: `.../strnlen-lasx.S`
- **Purpose:** LASX bounded `strnlen`.
- **Important symbols/config:** initial partial chunk check, then 64-byte loops, final clamp to max length.
- **Dependencies/integration:** high-priority vector path.
- **Risks/study notes:** Correctness depends on combining found-index with limit clamp logic at `L(end)`.

## FILE: `.../strnlen-lsx.S`
- **Purpose:** LSX bounded `strnlen`.
- **Important symbols/config:** 32-byte loop analog to LASX version.
- **Dependencies/integration:** LSX fallback.
- **Risks/study notes:** Same clamp correctness concerns, with 32-bit mask extraction.

## FILE: `.../strnlen.c`
- **Purpose:** IFUNC wrapper for `__strnlen` and `strnlen`.
- **Important symbols/config:** dual hidden versions and weak alias.
- **Dependencies/integration:** includes `ifunc-strnlen.h`.
- **Risks/study notes:** Shared build exposes both strong/weak hidden names; ABI map consistency important.

## FILE: `.../strrchr-aligned.S`
- **Purpose:** Scalar reverse character search in C string.
- **Important symbols/config:** forward scan to terminator then reverse match search; bit tricks + `revb`/`ctz`.
- **Dependencies/integration:** baseline `strrchr`.
- **Risks/study notes:** Multi-stage search/mask logic is dense; ensure correctness for target `'\0'` and initial unaligned bytes.

## FILE: `.../strrchr-lasx.S`
- **Purpose:** LASX vector `strrchr`.
- **Important symbols/config:** detects string end, then filters match mask before terminator; backward block recovery.
- **Dependencies/integration:** LASX optimized reverse-search path.
- **Risks/study notes:** Combining “last before NUL” condition with reverse traversal is complex and fragile.

## FILE: `.../strrchr-lsx.S`
- **Purpose:** LSX vector `strrchr`.
- **Important symbols/config:** LSX analog to LASX, with 32-byte lanes and `clz.w`.
- **Dependencies/integration:** LSX fallback.
- **Risks/study notes:** Similar correctness risks as LASX around mask truncation and final null handling.

## FILE: `.../strrchr.c`
- **Purpose:** IFUNC wrapper for `strrchr`, plus `rindex` weak alias.
- **Important symbols/config:** `libc_ifunc_redirected`, hidden shared alias.
- **Dependencies/integration:** includes `ifunc-strrchr.h`.
- **Risks/study notes:** Alias and IFUNC interaction should be verified in symbol/version scripts for shared libc.

