# Research: sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcasecmp_l-ssse3.S

Source group: `group-002720-1cd46f40619a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memrchr-sse2.S`
- **Purpose:** SSE2 implementation of `memrchr` for i686, scanning backward for last matching byte, with careful small-size and boundary handling.
- **Important symbols/config:** `__memrchr_sse2`, `L(length_less16)`, many `exit_dispatch*` paths, `pmovmskb`-driven bitmask decode, no `bsf` in main path (manual bit tests).
- **Dependencies:** `sysdep.h`, libc build guards (`IS_IN(libc)`), x86 SSE2 ISA.
- **Integration role:** One backend selected by IFUNC for `memrchr` on i386 multiarch.
- **Risks:** Extremely branchy control flow; off-by-one and tail-mask correctness are fragile; maintainability is low due to duplicated exit ladders.
- **Study notes:** Track register roles (`ecx` base, `edx` remaining length delta, `eax` mask/result) and separate paths for `<16`, aligned 64-byte loops, and loop-exit tails.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memrchr.c`
- **Purpose:** IFUNC dispatcher wrapper for `memrchr`.
- **Important symbols/config:** `__redirect_memrchr`, `__redirect___memrchr`, `SYMBOL_NAME memrchr`, `ifunc-sse2-bsf.h`, `libc_ifunc_redirected`, `weak_alias`.
- **Dependencies:** `<string.h>`, IFUNC helper header.
- **Integration role:** Binds public `memrchr`/internal `__memrchr` to CPU-selected implementation.
- **Risks:** Variant list must match `ifunc-impl-list.c`; mismatch breaks dispatch consistency.
- **Study notes:** Typical glibc pattern: temporary macro-redirect of symbol names, then IFUNC selector macro expansion.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memset-ia32.S`
- **Purpose:** Names/exports IA32 baseline `memset` implementation for i686 multiarch.
- **Important symbols/config:** `#define memset __memset_ia32`, optional `__memset_chk_ia32`, overridden `libc_hidden_builtin_def`.
- **Dependencies:** Includes shared implementation `sysdeps/i386/i686/memset.S`.
- **Integration role:** Baseline fallback implementation when SSE paths are not selected.
- **Risks:** Hidden symbol handling around IFUNC + PIC/EBX is subtle.
- **Study notes:** Mostly a glue/alias file, not algorithmic logic.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memset-sse2-rep.S`
- **Purpose:** SSE2 `memset` variant that also uses `rep stosl` strategy in large/end-of-cache-size region.
- **Important symbols/config:** `__memset_sse2_rep`, optional `__memset_chk_sse2_rep`, jump tables for `<32` and `16..127` byte tails, `DATA_CACHE_SIZE` handling.
- **Dependencies:** `sysdep.h`, `asm-syntax.h`, cache size symbols.
- **Integration role:** Alternative optimized backend chosen by IFUNC on supporting CPUs.
- **Risks:** Size-threshold tuning is hardware-sensitive; PIC jump-table and CFI stack discipline are easy to break.
- **Study notes:** Compare with `memset-sse2.S`: this one prefers REP path near L1 behavior crossover.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memset-sse2.S`
- **Purpose:** Main SSE2 `memset` backend with cache-aware large-copy strategy and non-temporal stores.
- **Important symbols/config:** `__memset_sse2`, optional `__memset_chk_sse2`, threshold logic using `__x86_data_cache_size` and `__x86_shared_cache_size`, `movntdq` + `sfence`.
- **Dependencies:** `sysdep.h`, `asm-syntax.h`, cache-size globals/macros, PIC support.
- **Integration role:** High-performance default on SSE2-capable CPUs.
- **Risks:** Non-temporal store thresholds can regress performance on some microarchitectures; PIC/EBX save/restore must remain exact.
- **Study notes:** Three regimes: small jump-table, aligned SSE block stores, very large NT stores.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memset.c`
- **Purpose:** IFUNC wrapper for `memset`.
- **Important symbols/config:** `__redirect_memset`, `SYMBOL_NAME memset`, `ifunc-memset.h`, `libc_ifunc_redirected`.
- **Dependencies:** `<string.h>`, IFUNC header.
- **Integration role:** Selects runtime `memset` implementation.
- **Risks:** Selector/header and available backends must stay synchronized.
- **Study notes:** Pure dispatch glue.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/memset_chk.c`
- **Purpose:** IFUNC wrapper for fortified `__memset_chk` in shared libc; fallback to generic debug version otherwise.
- **Important symbols/config:** `__redirect_memset_chk`, `SYMBOL_NAME memset_chk`, hidden version alias `__GI___memset_chk`.
- **Dependencies:** `<string.h>`, `ifunc-memset.h`, `debug/memset_chk.c`.
- **Integration role:** Ensures fortified entrypoint also gets multiarch dispatch in shared builds.
- **Risks:** Hidden-version symbol wiring is delicate; wrong aliasing can break fortify ABI.
- **Study notes:** Distinct behavior for `IS_IN(libc) && SHARED` vs non-shared builds.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/rawmemchr-ia32.S`
- **Purpose:** Baseline IA32 `__rawmemchr` binding.
- **Important symbols/config:** `#define __rawmemchr __rawmemchr_ia32`, hidden-def override, weak alias suppression.
- **Dependencies:** Includes `sysdeps/i386/rawmemchr.S`.
- **Integration role:** Non-SSE fallback implementation.
- **Risks:** IFUNC + hidden alias handling under shared builds can be error-prone.
- **Study notes:** Mostly symbol plumbing.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/rawmemchr-sse2-bsf.S`
- **Purpose:** Instantiates SSE2+BSF rawmemchr from shared memchr template.
- **Important symbols/config:** `USE_AS_RAWMEMCHR`, `MEMCHR __rawmemchr_sse2_bsf`.
- **Dependencies:** `memchr-sse2-bsf.S` template.
- **Integration role:** One selectable optimized backend.
- **Risks:** Template macro contracts must remain consistent.
- **Study notes:** Thin wrapper file; behavior inherited from included template.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/rawmemchr-sse2.S`
- **Purpose:** Instantiates SSE2 rawmemchr (non-BSF variant) from template.
- **Important symbols/config:** `USE_AS_RAWMEMCHR`, `MEMCHR __rawmemchr_sse2`.
- **Dependencies:** `memchr-sse2.S`.
- **Integration role:** Alternative SSE2 backend.
- **Risks:** Same template-coupling risk as above.
- **Study notes:** Wrapper only.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/rawmemchr.c`
- **Purpose:** IFUNC dispatcher for `rawmemchr`/`__rawmemchr`.
- **Important symbols/config:** `SYMBOL_NAME rawmemchr`, `ifunc-sse2-bsf.h`, `libc_ifunc_redirected`, `weak_alias`.
- **Dependencies:** `<string.h>`, IFUNC helper.
- **Integration role:** Runtime selection among rawmemchr variants.
- **Risks:** Requires variant list parity with impl list.
- **Study notes:** Standard multiarch dispatcher pattern.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/rtld-strncpy-c.c`
- **Purpose:** Uses generic C `strncpy` for runtime loader context.
- **Important symbols/config:** Direct include of `<string/strncpy.c>`.
- **Dependencies:** Generic string implementation.
- **Integration role:** Avoids heavy multiarch/IFUNC complexity in rtld code path.
- **Risks:** Lower performance vs tuned asm, but safer for loader constraints.
- **Study notes:** rtld often uses simpler non-IFUNC-safe implementations.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/rtld-strnlen.c`
- **Purpose:** Uses generic C `strnlen` for runtime loader.
- **Important symbols/config:** Direct include of `<string/strnlen.c>`.
- **Dependencies:** Generic C string code.
- **Integration role:** Loader-safe implementation choice.
- **Risks:** Same loader tradeoff: simplicity over peak perf.
- **Study notes:** Minimal glue.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/s_fma-fma.c`
- **Purpose:** Hardware-FMA implementation of double `fma`.
- **Important symbols/config:** `__fma_fma`, inline asm `vfmadd213sd`.
- **Dependencies:** `<config.h>`, FMA-capable compiler/assembler/CPU at runtime selection.
- **Integration role:** Fast path selected by IFUNC in `s_fma.c`.
- **Risks:** Requires correct FMA CPU gating; inline asm constraints must stay correct.
- **Study notes:** Uses fused operation directly, preserving FMA semantics.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/s_fma.c`
- **Purpose:** Multi-version dispatcher/alias setup for double `fma`.
- **Important symbols/config:** `libm_ifunc(__fma, CPU_FEATURE_USABLE(FMA) ? __fma_fma : __fma_ia32)`, aliases, then generic fallback inclusion with `#define __fma __fma_ia32`.
- **Dependencies:** `init-arch.h`, alias headers, generic IEEE754 implementation.
- **Integration role:** Connects ABI symbol `fma` to CPU-selected backend and fallback code.
- **Risks:** Alias/redirect complexity; incorrect macro scoping could misbind symbols.
- **Study notes:** Combines IFUNC dispatch with compiled fallback object in one TU.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/s_fmaf-fma.c`
- **Purpose:** Hardware-FMA implementation of float `fmaf`.
- **Important symbols/config:** `__fmaf_fma`, asm `vfmadd213ss`.
- **Dependencies:** `<config.h>`.
- **Integration role:** Fast backend used by `s_fmaf.c` IFUNC decision.
- **Risks:** Same gating/asm-constraint concerns as double variant.
- **Study notes:** Scalar single-precision fused op.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/s_fmaf.c`
- **Purpose:** Multi-version dispatcher for float `fmaf`.
- **Important symbols/config:** `libm_ifunc(__fmaf, ... )`, `libm_alias_float(__fma, fma)` appears to alias via `__fma` macro path.
- **Dependencies:** math/init-arch/libm alias headers; generic fallback inclusion.
- **Integration role:** CPU-feature-based float FMA selection.
- **Risks:** Symbol alias lines are subtle; easy to misread/mis-edit ABI bindings.
- **Study notes:** Mirrors `s_fma.c` structure with float types.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/stpcpy-ia32.S`
- **Purpose:** IA32 baseline binding for `__stpcpy`.
- **Important symbols/config:** `__stpcpy_ia32`, hidden-def/builtin-def overrides, weak alias suppression.
- **Dependencies:** `sysdeps/i386/i586/stpcpy.S`.
- **Integration role:** Fallback backend in stpcpy IFUNC set.
- **Risks:** Shared-lib hidden symbol handling with IFUNC caveat.
- **Study notes:** Glue-only.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/stpcpy-sse2.S`
- **Purpose:** Instantiates `stpcpy` from SSE2 `strcpy` template.
- **Important symbols/config:** `USE_AS_STPCPY`, `STRCPY __stpcpy_sse2`.
- **Dependencies:** `strcpy-sse2.S`.
- **Integration role:** SSE2 backend for stpcpy.
- **Risks:** Template macro compatibility.
- **Study notes:** Wrapper file.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/stpcpy-ssse3.S`
- **Purpose:** Instantiates SSSE3 stpcpy template.
- **Important symbols/config:** `USE_AS_STPCPY`, `STRCPY __stpcpy_ssse3`.
- **Dependencies:** `strcpy-ssse3.S`.
- **Integration role:** SSSE3 backend.
- **Risks:** Same template coupling.
- **Study notes:** Wrapper file.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/stpcpy.c`
- **Purpose:** IFUNC dispatcher for `stpcpy`/`__stpcpy`.
- **Important symbols/config:** `NO_MEMPCPY_STPCPY_REDIRECT`, `__NO_STRING_INLINES`, `ifunc-sse2-ssse3.h`, weak alias.
- **Dependencies:** `<string.h>`, IFUNC selector header.
- **Integration role:** Runtime selects IA32/SSE2/SSSE3 implementation.
- **Risks:** Must keep variant registration in sync with impl list.
- **Study notes:** Extra macros prevent header inline/redirect conflicts.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/stpncpy-ia32.S`
- **Purpose:** IA32 baseline binding for `__stpncpy`.
- **Important symbols/config:** `__stpncpy_ia32`, hidden-def override, weak alias suppression in shared case.
- **Dependencies:** `sysdeps/i386/stpncpy.S`.
- **Integration role:** Baseline fallback backend.
- **Risks:** Symbol export nuances in shared builds.
- **Study notes:** Glue file.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/stpncpy-sse2.S`
- **Purpose:** Instantiates SSE2 stpncpy via strcpy template.
- **Important symbols/config:** `USE_AS_STPCPY`, `USE_AS_STRNCPY`, `STRCPY __stpncpy_sse2`.
- **Dependencies:** `strcpy-sse2.S`.
- **Integration role:** SSE2 backend.
- **Risks:** Heavy template branching (`STRNCPY` mode) increases complexity.
- **Study notes:** Behavior depends on compile-time macro mode.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/stpncpy-ssse3.S`
- **Purpose:** Instantiates SSSE3 stpncpy via template.
- **Important symbols/config:** `USE_AS_STPCPY`, `USE_AS_STRNCPY`, `STRCPY __stpncpy_ssse3`.
- **Dependencies:** `strcpy-ssse3.S`.
- **Integration role:** SSSE3 backend.
- **Risks:** Same template mode complexity.
- **Study notes:** Wrapper.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/stpncpy.c`
- **Purpose:** IFUNC dispatcher for `stpncpy`/`__stpncpy`.
- **Important symbols/config:** `SYMBOL_NAME stpncpy`, `ifunc-sse2-ssse3.h`, `weak_alias`.
- **Dependencies:** `<string.h>`, IFUNC header.
- **Integration role:** Runtime selection for stpncpy.
- **Risks:** Dispatch list synchronization.
- **Study notes:** Standard wrapper.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcasecmp-c.c`
- **Purpose:** Non-ASCII-capable C fallback for `strcasecmp`, with strong aliases.
- **Important symbols/config:** `__strcasecmp_nonascii`, include `<string/strcasecmp.c>`, strong aliases to `__strcasecmp_ia32` and `__GI___strcasecmp`.
- **Dependencies:** generic C strcasecmp implementation.
- **Integration role:** Baseline/non-ASCII path; libc internal `__GI___strcasecmp` bypasses IFUNC.
- **Risks:** Locale/non-ASCII behavior correctness depends on generic C path.
- **Study notes:** Comment explicitly says libc internal needs are minimal; avoids IFUNC internally.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcasecmp.c`
- **Purpose:** IFUNC dispatcher for `strcasecmp`.
- **Important symbols/config:** `ifunc-ssse3-sse4_2.h`, redirects `strcasecmp` and `__strcasecmp`.
- **Dependencies:** `<string.h>`, IFUNC helper.
- **Integration role:** Public API runtime dispatch.
- **Risks:** Must coexist correctly with non-IFUNC internal aliases from `strcasecmp-c.c`.
- **Study notes:** Internal vs external call paths are intentionally different.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcasecmp_l-c.c`
- **Purpose:** C non-ASCII-capable fallback for `strcasecmp_l`.
- **Important symbols/config:** `USE_IN_EXTENDED_LOCALE_MODEL`, `__strcasecmp_l_nonascii`, strong aliases to IA32/internal.
- **Dependencies:** `<string/strcasecmp.c>` with locale model macro.
- **Integration role:** Locale-aware baseline and libc internal shortcut.
- **Risks:** Locale structure macro assumptions must match headers.
- **Study notes:** Same strategy as `strcasecmp-c.c`, but locale parameterized.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcasecmp_l-sse4.S`
- **Purpose:** Builds locale-aware case-insensitive compare from SSE4 strcmp template.
- **Important symbols/config:** `USE_AS_STRCASECMP_L`.
- **Dependencies:** `strcmp-sse4.S`.
- **Integration role:** SSE4.2 backend for `strcasecmp_l`.
- **Risks:** Template relies on correct locale/non-ASCII fallback logic.
- **Study notes:** Wrapper.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcasecmp_l-ssse3.S`
- **Purpose:** Builds locale-aware case-insensitive compare from SSSE3 template.
- **Important symbols/config:** `USE_AS_STRCASECMP_L`.
- **Dependencies:** `strcmp-ssse3.S`.
- **Integration role:** SSSE3 backend for `strcasecmp_l`.
- **Risks:** Same template-correctness dependency.
- **Study notes:** Wrapper.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcasecmp_l.c`
- **Purpose:** IFUNC dispatcher for `strcasecmp_l`.
- **Important symbols/config:** redirects, `SYMBOL_NAME strcasecmp_l`, `ifunc-ssse3-sse4_2.h`, weak alias.
- **Dependencies:** `<string.h>`, IFUNC header.
- **Integration role:** Runtime selects SSSE3/SSE4.2 variants.
- **Risks:** Coordination with non-ASCII fallback symbols.
- **Study notes:** Same dispatcher skeleton as other string functions.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcat-ia32.S`
- **Purpose:** IA32 baseline binding for `strcat`.
- **Important symbols/config:** `strcat __strcat_ia32`, hidden builtin def override.
- **Dependencies:** `sysdeps/i386/strcat.S`.
- **Integration role:** Baseline fallback backend.
- **Risks:** Shared hidden symbol behavior with IFUNC.
- **Study notes:** Glue file.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcat-sse2.S`
- **Purpose:** SSE2 optimized `strcat` (and template mode for `strncat`) combining destination-end scan plus vectorized copy.
- **Important symbols/config:** `STRCAT __strcat_sse2`, optional `USE_AS_STRNCAT`, large jump tables (`ExitTable`, `ExitStrncatTable`), alignment and unaligned-copy loops.
- **Dependencies:** `sysdep.h`, PIC jump-table helpers, SSE2 instructions.
- **Integration role:** High-performance backend for concat operations.
- **Risks:** Very high complexity, heavy label graph; correctness in overlap/termination/tail cases is sensitive.
- **Study notes:** Two-phase design: find `'\0'` in dest, then copy source including null with specialized tail exits.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcat-ssse3.S`
- **Purpose:** SSSE3 `strcat`/`strncat` path reusing `strlen-sse2` and `strcpy-ssse3` logic plus custom short-tail exits.
- **Important symbols/config:** `STRCAT __strcat_ssse3`, includes `strlen-sse2.S` and `strcpy-ssse3.S`, numerous `StrncatExit*` labels.
- **Dependencies:** SSE2/SSSE3 templates and locale-agnostic copy logic.
- **Integration role:** Faster concat on SSSE3 CPUs.
- **Risks:** Cross-file template inclusion makes control flow nonlocal and harder to audit.
- **Study notes:** Early byte-by-byte short checks before entering template heavy path.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcat.c`
- **Purpose:** IFUNC dispatcher for `strcat`.
- **Important symbols/config:** `SYMBOL_NAME strcat`, `ifunc-sse2-ssse3.h`, `libc_ifunc_redirected`.
- **Dependencies:** `<string.h>`, IFUNC header.
- **Integration role:** Runtime backend selection.
- **Risks:** Keeping implementations and selector list aligned.
- **Study notes:** Public symbol dispatch only; no weak alias here.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strchr-ia32.S`
- **Purpose:** IA32 baseline binding for `strchr`.
- **Important symbols/config:** `strchr __strchr_ia32`, hidden-builtin override, weak alias suppression.
- **Dependencies:** `sysdeps/i386/i586/strchr.S`.
- **Integration role:** fallback backend.
- **Risks:** Shared hidden symbol caveat with IFUNC.
- **Study notes:** Glue.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strchr-sse2-bsf.S`
- **Purpose:** SSE2 `strchr` using `bsf` to find first match/null position.
- **Important symbols/config:** `__strchr_sse2_bsf`, unaligned prefix handling, 16-byte unrolled loop, null-vs-match ordering.
- **Dependencies:** `sysdep.h`, SSE2 ISA.
- **Integration role:** Optimized backend variant selected by IFUNC.
- **Risks:** Must correctly return NULL when terminator precedes target char.
- **Study notes:** Logic compares bit positions of match and null masks.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strchr-sse2.S`
- **Purpose:** SSE2 `strchr` variant avoiding `bsf` in many paths by manual bit dispatch.
- **Important symbols/config:** `__strchr_sse2`, `match_case1/match_case2` and `Exit1..Exit15` ladder.
- **Dependencies:** `sysdep.h`, SSE2.
- **Integration role:** Alternative backend (for CPUs where bsf strategy differs).
- **Risks:** Manual bit ladders are verbose and error-prone to modify.
- **Study notes:** Understand split between “match exists with/without null bits present”.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strchr.c`
- **Purpose:** IFUNC dispatcher for `strchr`; also aliases `index`.
- **Important symbols/config:** `ifunc-sse2-bsf.h`, `weak_alias(strchr, index)`.
- **Dependencies:** `<string.h>`, IFUNC helper.
- **Integration role:** Runtime choice of strchr backend.
- **Risks:** Alias correctness (`index`) depends on this symbol path.
- **Study notes:** Straight dispatcher.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcmp-ia32.S`
- **Purpose:** IA32 baseline `strcmp` binding.
- **Important symbols/config:** `strcmp __strcmp_ia32`, hidden builtin def override.
- **Dependencies:** `sysdeps/i386/i686/strcmp.S`.
- **Integration role:** fallback implementation.
- **Risks:** IFUNC + hidden symbol handling.
- **Study notes:** Glue.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcmp-sse4.S`
- **Purpose:** SSE4.2 optimized compare template supporting `strcmp/strncmp/strcasecmp_l/strncasecmp_l` modes.
- **Important symbols/config:** `pcmpistri` core, locale non-ASCII checks (`_NL_CTYPE_NONASCII_CASE`), multiple macro-controlled entrypoints and returns.
- **Dependencies:** `sysdep.h`, `asm-syntax.h`, `locale-defines.h`, locale tables (`_nl_C_LC_CTYPE_tolower`), PIC support.
- **Integration role:** Highest-feature compare backend for SSE4.2 CPUs.
- **Risks:** Multi-mode macro complexity is very high; locale-sensitive branching is delicate.
- **Study notes:** Key idea: fast SIMD compare in ASCII path; explicit fallback to non-ASCII helpers.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcmp-ssse3.S`
- **Purpose:** SSSE3 compare template for same function family (`strcmp`/`strncmp`/case-insensitive locale variants).
- **Important symbols/config:** extensive alignment/shifted-load machinery (`ashr_*` states), `palignr` loops, locale-aware `TOLOWER` macro path.
- **Dependencies:** `sysdep.h`, `asm-syntax.h`, `locale-defines.h`, locale tolower tables.
- **Integration role:** Mid-tier optimized backend when SSE4.2 unavailable.
- **Risks:** Extremely complex state machine; high regression risk for corner-page/unaligned boundaries.
- **Study notes:** Built to avoid cross-page faults and compare misaligned strings efficiently.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcmp.c`
- **Purpose:** IFUNC dispatcher for `strcmp`.
- **Important symbols/config:** `SYMBOL_NAME strcmp`, `ifunc-ssse3-sse4_2.h`.
- **Dependencies:** `<string.h>`, IFUNC helper.
- **Integration role:** Runtime selects IA32/SSSE3/SSE4.2 backend.
- **Risks:** selector vs available symbol mismatch.
- **Study notes:** standard dispatch skeleton.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcpy-ia32.S`
- **Purpose:** IA32 baseline binding for `strcpy`.
- **Important symbols/config:** `strcpy __strcpy_ia32`, hidden builtin def override.
- **Dependencies:** `sysdeps/i386/i586/strcpy.S`.
- **Integration role:** fallback backend.
- **Risks:** shared hidden symbol caveat.
- **Study notes:** glue-only wrapper.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcpy-sse2.S`
- **Purpose:** Major SSE2 template implementing `strcpy`, and via macros also `stpcpy/strncpy/stpncpy` modes.
- **Important symbols/config:** `STRCPY`, `USE_AS_STRNCPY`, `USE_AS_STPCPY`, huge exit/jumptable sets (`ExitTable`, `ExitStrncpyTable`, `FillTable`), aligned/unaligned vector copy loops.
- **Dependencies:** `sysdep.h`, PIC jump-table helpers, SSE2 ISA.
- **Integration role:** Core reusable optimized copy engine for multiple APIs.
- **Risks:** Very high macro/path complexity; one edit can impact several functions; tail-zero-fill semantics for strncpy family are subtle.
- **Study notes:** Read by mode: first determine which API macro set is active, then follow that specific control path; many labels are mode-specific.

