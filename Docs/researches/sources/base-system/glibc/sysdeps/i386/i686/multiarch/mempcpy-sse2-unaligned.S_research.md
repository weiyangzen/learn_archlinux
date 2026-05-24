# Research: sources/base-system/glibc/sysdeps/i386/i686/multiarch/mempcpy-sse2-unaligned.S

Source group: `group-002719-24d25ce56260`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/Makefile`
- **Purpose:** Registers i686 multiarch string/wcs/math routines and per-file ISA flags for glibc build.
- **Important symbols/config:** `sysdep_routines`, `libm-sysdep_routines`, `gen-as-const-headers += locale-defines.sym`; targeted `CFLAGS-*` like `-msse4`, `-mavx -mfpmath=sse`.
- **Dependencies/integration:** Build-system glue for IFUNC candidates implemented in sibling `.S/.c` files; scoped by `$(subdir)` (`string`, `wcsmbs`, `math`).
- **Risks/study notes:** Routine lists must stay in sync with IFUNC selector/enumeration files; wrong per-object ISA flags can cause illegal instructions or missed optimization.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/dl-symbol-redir-ifunc.h`
- **Purpose:** Forces loader/static init code to use baseline implementations where IFUNC use is unsafe early.
- **Important symbols/config:** In non-shared (`#ifndef SHARED`), asm aliases `memset = __memset_ia32`, `memcmp = __memcmp_ia32`.
- **Dependencies/integration:** Used by dynamic loader/static path to avoid resolver/PLT complications during early startup.
- **Risks/study notes:** Typo in include guard name (`_DL_IFUNC_GENERIC_H`) is benign but non-ideal; any alias drift vs exported symbols can break startup behavior.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/ifunc-impl-list.c`
- **Purpose:** Central registry enumerating available IFUNC implementations per function for i686.
- **Important symbols/config:** `__libc_ifunc_impl_list`, `IFUNC_IMPL`, `IFUNC_IMPL_ADD`, `CPU_FEATURE_USABLE(*)`; many `#ifdef SHARED` gated entries.
- **Dependencies/integration:** Must match implementations in `mem*`, `str*`, `wcs*` files and selector headers; consumed by libc IFUNC machinery/introspection.
- **Risks/study notes:** Function currently ends with `return 0;` after building entries, so correctness depends on macro side effects; this is a high-audit point when updating list logic.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/ifunc-memmove.h`
- **Purpose:** Shared IFUNC selector logic for `memcpy/memmove/mempcpy` and chk variants.
- **Important symbols/config:** `IFUNC_SELECTOR`, `OPTIMIZE(ia32|sse2_unaligned|ssse3|ssse3_rep)`, feature tests `Fast_Unaligned_Load`, `Fast_Rep_String`, `SSSE3`.
- **Dependencies/integration:** Included by multiple wrapper `.c` files defining `SYMBOL_NAME`/`REDIRECT_NAME`.
- **Risks/study notes:** Selection order is intentional (fast unaligned first); changes can regress overlap handling/perf balance.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/ifunc-memset.h`
- **Purpose:** IFUNC selector for `memset` and `__memset_chk`.
- **Important symbols/config:** chooses `sse2_rep` when `Fast_Rep_String`, else `sse2`, else `ia32`.
- **Dependencies/integration:** Coupled with implementations and `ifunc-impl-list.c` entries.
- **Risks/study notes:** Misclassification of `Fast_Rep_String` can cause major memset throughput regressions.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/ifunc-sse2-bsf.h`
- **Purpose:** Selector among `ia32`, `sse2`, `sse2_bsf` variants.
- **Important symbols/config:** `Slow_BSF` architectural quirk check; prefers non-BSF path on affected CPUs.
- **Dependencies/integration:** Used by functions like `memchr/memrchr/rawmemchr` wrappers.
- **Risks/study notes:** Correctness depends on CPU quirk database quality in `init-arch` feature tables.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/ifunc-sse2-ssse3.h`
- **Purpose:** Selector between `ia32`, `sse2`, `ssse3` using mixed feature/arch heuristics.
- **Important symbols/config:** special-case `SSE2 && Fast_Rep_String` before plain `SSSE3`.
- **Dependencies/integration:** For routines where REP-friendly SSE2 can beat SSSE3.
- **Risks/study notes:** Non-obvious ordering; easy to “optimize” incorrectly without benchmark coverage.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/ifunc-sse2.h`
- **Purpose:** Simple selector for `ia32` vs `sse2`.
- **Important symbols/config:** `CPU_FEATURE_USABLE_P(..., SSE2)`.
- **Dependencies/integration:** Reused by several straightforward dual-variant functions.
- **Risks/study notes:** Minimal logic; main risk is list/implementation mismatch.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/ifunc-sse4_2.h`
- **Purpose:** Selector for `ia32` vs `sse42`.
- **Important symbols/config:** tests `SSE4_2`, maps to `OPTIMIZE(sse42)`.
- **Dependencies/integration:** Used where SSE4.2 string/compare instructions are central.
- **Risks/study notes:** Naming consistency (`sse42` vs `sse4_2`) must match symbol definitions.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/ifunc-ssse3-sse4_2.h`
- **Purpose:** Three-way selector `ia32`/`ssse3`/`sse4_2`.
- **Important symbols/config:** SSE4.2 preferred over SSSE3 when available.
- **Dependencies/integration:** Used by `memcmp`/case-insensitive compare families.
- **Risks/study notes:** If SSE4.2 implementation has corner-case bugs, wide CPU set is affected due to priority.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/locale-defines.sym`
- **Purpose:** Generates architecture-specific constants/offsets for locale-aware string asm/C code.
- **Important symbols/config:** offsets for `__locale_struct.__locales`, `__locale_data.values`, `LC_CTYPE`, `_NL_CTYPE_NONASCII_CASE`.
- **Dependencies/integration:** Produced via `gen-as-const-headers`; consumed by optimized locale-sensitive string routines.
- **Risks/study notes:** Struct layout drift must regenerate constants; stale generated headers can silently corrupt behavior.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memchr-ia32.S`
- **Purpose:** Baseline i686 `memchr` backend wrapper around generic i386 implementation.
- **Important symbols/config:** symbol renaming to `__memchr_ia32`; SHARED path redefines hidden alias behavior.
- **Dependencies/integration:** Includes `<sysdeps/i386/memchr.S>`; chosen as IFUNC fallback.
- **Risks/study notes:** Hidden alias/PLT workaround comments indicate fragile linker/IFUNC interaction.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memchr-sse2-bsf.S`
- **Purpose:** SSE2 `memchr`/`rawmemchr` with `bsf`-based first-match extraction.
- **Important symbols/config:** dual-mode via `USE_AS_RAWMEMCHR`; heavy use of `pcmpeqb`, `pmovmskb`, `bsf`, cache-line loops.
- **Dependencies/integration:** Selected by `ifunc-sse2-bsf.h`; symbol defaults to `__memchr_sse2_bsf`.
- **Risks/study notes:** Complex bounds/overflow arithmetic and many exit paths; prime candidate for fuzz + sanitizer + perf regression tests.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memchr-sse2.S`
- **Purpose:** SSE2 `memchr` variant avoiding `bsf`, using bit tests to locate byte.
- **Important symbols/config:** supports `USE_AS_RAWMEMCHR`; dispatches via large branch structure and mask decoding.
- **Dependencies/integration:** Alternative chosen on `Slow_BSF` CPUs.
- **Risks/study notes:** Large control-flow surface; correctness near short lengths and boundary-crossing is critical.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memchr.c`
- **Purpose:** IFUNC wrapper exposing `memchr` with runtime dispatch.
- **Important symbols/config:** `libc_ifunc_redirected(__redirect_memchr, __memchr, IFUNC_SELECTOR())`, `weak_alias`.
- **Dependencies/integration:** Includes `ifunc-sse2-bsf.h`; requires variant symbols in asm files and list entries.
- **Risks/study notes:** Wrapper/list mismatch can produce unresolved symbols at link or wrong runtime target.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memcmp-ia32.S`
- **Purpose:** Baseline i686 `memcmp`/`__memcmpeq` backend wrapper.
- **Important symbols/config:** SHARED alias handling for `__GI_memcmp` and `__GI___memcmpeq`; disables default weak/strong aliases.
- **Dependencies/integration:** Includes `<sysdeps/i386/i686/memcmp.S>`; fallback IFUNC target.
- **Risks/study notes:** Alias wiring is subtle because `memcmp.c` also exports `bcmp`/`__memcmpeq`.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memcmp-sse4.S`
- **Purpose:** SSE4.2 optimized `memcmp` and `wmemcmp`.
- **Important symbols/config:** `MEMCMP` macro, optional `USE_AS_WMEMCMP`, PIC jump-table machinery, `ptest`/vector diff scans.
- **Dependencies/integration:** Used via IFUNC for SSE4.2-capable CPUs.
- **Risks/study notes:** Distinct signedness semantics (`memcmp` unsigned, `wmemcmp` signed) are explicitly handled and easy to regress.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memcmp-ssse3.S`
- **Purpose:** SSSE3 `memcmp`/`wmemcmp` path for CPUs lacking SSE4.2 or where selected.
- **Important symbols/config:** extensive `palignr`-based unaligned handling, multi-path loops for shifts 0..15.
- **Dependencies/integration:** Secondary optimized target in IFUNC order.
- **Risks/study notes:** Very large assembly body with many near-duplicate paths; maintenance risk and high chance of latent corner bugs.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memcmp.c`
- **Purpose:** IFUNC front-end for `memcmp`, plus aliases.
- **Important symbols/config:** includes `ifunc-ssse3-sse4_2.h`; exports `bcmp` weak alias and `__memcmpeq` strong alias.
- **Dependencies/integration:** Ties to `memcmp-*` asm and `ifunc-impl-list.c`.
- **Risks/study notes:** Alias correctness matters for ABI compatibility and internal callsites.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memcpy-ia32.S`
- **Purpose:** Baseline i686 `memcpy`/`__memcpy_chk` wrapper.
- **Important symbols/config:** SHARED alias override to `__memcpy_ia32`, hidden-def workaround.
- **Dependencies/integration:** Includes generic i686 memcpy asm; fallback target.
- **Risks/study notes:** Same early-PLT/IFUNC caveat as other ia32 wrappers.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memcpy-sse2-unaligned.S`
- **Purpose:** SSE2 unaligned-copy implementation used for `memcpy/memmove/mempcpy` via macro mode switches.
- **Important symbols/config:** `USE_AS_MEMMOVE`, `USE_AS_MEMPCPY`, `MEMCPY_CHK`; forward/backward overlap logic; non-temporal stores for large copies.
- **Dependencies/integration:** Core shared backend for three APIs and chk variants.
- **Risks/study notes:** Overlap handling and threshold tuning (`__x86_shared_cache_size_half`) are correctness/perf critical.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memcpy-ssse3-rep.S`
- **Purpose:** SSSE3 + REP-string tuned copy backend (also reused for memmove/mempcpy).
- **Important symbols/config:** PIC jump-table macros, `shl_table` alignment-specialized `palignr` paths, fallback `rep movsl` page copy path.
- **Dependencies/integration:** Selected when `Fast_Rep_String` heuristic wins.
- **Risks/study notes:** Extremely complex control flow and table dispatch; hard to audit manually without targeted tests/benchmarks.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memcpy-ssse3.S`
- **Purpose:** SSSE3 copy backend without REP-specialized path.
- **Important symbols/config:** jump tables for short lengths, alignment-specific loops, optional memmove backward mode.
- **Dependencies/integration:** Alternative SSSE3 target in IFUNC set.
- **Risks/study notes:** Many duplicated shift branches; high maintenance cost and potential inconsistency with `-rep` sibling.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memcpy.c`
- **Purpose:** IFUNC wrapper for `memcpy` (shared libc only).
- **Important symbols/config:** includes `ifunc-memmove.h`; `libc_ifunc_redirected(__redirect_memcpy, memcpy, ...)`.
- **Dependencies/integration:** Dispatches among ia32/sse2/ssse3/ssse3_rep depending on selector.
- **Risks/study notes:** Disabled in static binaries by design due to pre-init availability constraints.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memcpy_chk.c`
- **Purpose:** IFUNC wrapper for fortified `__memcpy_chk` in shared libc, fallback to generic debug impl otherwise.
- **Important symbols/config:** hidden version export `__GI___memcpy_chk`.
- **Dependencies/integration:** Shares selector with memmove-family backends.
- **Risks/study notes:** Must preserve fortify semantics and hidden symbol ABI.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memmove-ia32.S`
- **Purpose:** Baseline i686 `memmove`/`__memmove_chk` wrapper.
- **Important symbols/config:** SHARED symbol redirection and hidden-def workaround.
- **Dependencies/integration:** Includes `<sysdeps/i386/i686/memmove.S>`.
- **Risks/study notes:** Same IFUNC/PLT hidden-call constraint noted in comment.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memmove-sse2-unaligned.S`
- **Purpose:** Thin alias file turning shared memcpy SSE2 backend into memmove variant.
- **Important symbols/config:** `#define USE_AS_MEMMOVE`, symbol remap to `__memmove_*`.
- **Dependencies/integration:** Reuses `memcpy-sse2-unaligned.S` implementation.
- **Risks/study notes:** Behavior changes in shared backend affect memmove too; no independent code path.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memmove-ssse3-rep.S`
- **Purpose:** Thin alias file for memmove on top of SSSE3-REP memcpy backend.
- **Important symbols/config:** defines `USE_AS_MEMMOVE` and symbol names before include.
- **Dependencies/integration:** Includes `memcpy-ssse3-rep.S`.
- **Risks/study notes:** Coupled to memcpy backend assumptions; overlap correctness must remain valid after backend edits.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memmove-ssse3.S`
- **Purpose:** Thin alias file for memmove on top of SSSE3 memcpy backend.
- **Important symbols/config:** macro-based symbol remap with `USE_AS_MEMMOVE`.
- **Dependencies/integration:** Includes `memcpy-ssse3.S`.
- **Risks/study notes:** Same coupling risk as above.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memmove.c`
- **Purpose:** IFUNC wrapper for memmove (shared libc only).
- **Important symbols/config:** includes `ifunc-memmove.h`, redirects `__redirect_memmove`.
- **Dependencies/integration:** Dispatches to ia32/sse2_unaligned/ssse3/ssse3_rep.
- **Risks/study notes:** Static binaries intentionally avoid this resolver path.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memmove_chk.c`
- **Purpose:** IFUNC wrapper for fortified `__memmove_chk`, generic debug fallback for non-shared/non-libc.
- **Important symbols/config:** hidden version symbol export for internal calls.
- **Dependencies/integration:** Shares same selector and backend matrix as memmove/memcpy family.
- **Risks/study notes:** Fortify size-check behavior must remain exact across all variants.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/mempcpy-ia32.S`
- **Purpose:** Baseline i686 `__mempcpy`/`__mempcpy_chk` wrapper.
- **Important symbols/config:** redefines hidden/public aliases `__GI___mempcpy`, `__GI_mempcpy`; disables weak alias macro.
- **Dependencies/integration:** includes generic i686 `mempcpy.S`.
- **Risks/study notes:** Alias complexity is high because both `mempcpy` and `__mempcpy` entry points exist.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/mempcpy-sse2-unaligned.S`
- **Purpose:** Macro alias to reuse SSE2 unaligned memcpy backend for mempcpy.
- **Important symbols/config:** `USE_AS_MEMPCPY`, symbol remap to `__mempcpy_*`.
- **Dependencies/integration:** includes `memcpy-sse2-unaligned.S`.
- **Risks/study notes:** Return-value semantics (end pointer) depend on backend `USE_AS_MEMPCPY` branches.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/mempcpy-ssse3-rep.S`
- **Purpose:** Macro alias for mempcpy via SSSE3-REP backend.
- **Important symbols/config:** `USE_AS_MEMPCPY` + symbol remap.
- **Dependencies/integration:** includes `memcpy-ssse3-rep.S`.
- **Risks/study notes:** Any backend path missing `USE_AS_MEMPCPY` handling would break API contract.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/mempcpy-ssse3.S`
- **Purpose:** Macro alias for mempcpy via SSSE3 backend.
- **Important symbols/config:** `USE_AS_MEMPCPY` + remapped symbol names.
- **Dependencies/integration:** includes `memcpy-ssse3.S`.
- **Risks/study notes:** Same contract risk as above.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/mempcpy.c`
- **Purpose:** IFUNC wrapper for `__mempcpy`/`mempcpy`.
- **Important symbols/config:** redirects both `mempcpy` and `__mempcpy`, sets `NO_MEMPCPY_STPCPY_REDIRECT`, `__NO_STRING_INLINES`.
- **Dependencies/integration:** uses `ifunc-memmove.h`; exports `weak_alias(__mempcpy, mempcpy)`.
- **Risks/study notes:** Header macro environment is intentionally constrained; accidental include-order changes can alter symbol resolution.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/mempcpy_chk.c`
- **Purpose:** IFUNC wrapper for fortified `__mempcpy_chk`.
- **Important symbols/config:** shared-libc-only resolver, hidden symbol versioning, generic fallback include otherwise.
- **Dependencies/integration:** same backend selector as memcpy/memmove/mempcpy.
- **Risks/study notes:** Must preserve both bounds-check and mempcpy return-pointer semantics.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memrchr-c.c`
- **Purpose:** C fallback/wrapper for `memrchr` in multiarch setup.
- **Important symbols/config:** defines `MEMRCHR __memrchr_ia32`, includes `string/memrchr.c`, `strong_alias(__memrchr_ia32, __GI___memrchr)`.
- **Dependencies/integration:** Provides baseline implementation used when SIMD variants are not selected.
- **Risks/study notes:** Alias to internal `__GI___memrchr` ties this file into hidden libc ABI.

### FILE: `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memrchr-sse2-bsf.S`
- **Purpose:** SSE2 reverse-search (`memrchr`) optimized implementation using `bsr`.
- **Important symbols/config:** vector compare + mask extraction + reverse index (`bsr`), short-length specialized paths.
- **Dependencies/integration:** chosen by IFUNC list/selector for SSE2-capable CPUs.
- **Risks/study notes:** Reverse indexing and length truncation logic are error-prone; boundary tests around `<16`, alignment, and tail masks are essential.

