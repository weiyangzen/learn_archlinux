# Research: sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncase_l-ssse3.S

Source group: `group-002721-88ad8578b58a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcpy-ssse3.S`
- **Purpose:** SSSE3-optimized core for `strcpy`, reused via macros for `stpcpy`, `strncpy`, and `strcat`-style variants.
- **Key symbols/config:** `STRCPY` default `__strcpy_ssse3`; behavior toggled by `USE_AS_STRNCPY`, `USE_AS_STPCPY`, `USE_AS_STRCAT`; heavy label matrix (`Shl1..Shl15`, `Aligned64Loop`, `CopyFrom1To16Bytes`, `ExitTail*`, `StrncpyFill*`).
- **Dependencies:** `sysdep.h`, CFI macros, x86 SSE/SSSE3 instructions (`movaps`, `palignr`, `pcmpeqb`, `pmovmskb`, `pminub`).
- **Integration role:** Performance-critical backend selected by IFUNC wrappers in `strcpy.c`/`strncpy.c`/`strncat` family.
- **Risks/study notes:** Very branch-dense and macro-polymorphic; correctness depends on alignment math, null-byte detection masks, and `strncpy` zero-fill edge paths. High regression risk if touching shared labels used across multiple APIs.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcpy.c`
- **Purpose:** IFUNC dispatcher definition point for `strcpy`.
- **Key symbols/config:** Redirects `strcpy` via `__redirect_strcpy`; includes `ifunc-sse2-ssse3.h`; `libc_ifunc_redirected`.
- **Dependencies:** `<string.h>`, IFUNC helper header.
- **Integration role:** Binds public `strcpy` to CPU-selected impl (`ia32/sse2/ssse3` set by helper).
- **Risks/study notes:** Must stay synchronized with `ifunc-impl-list.c`.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcspn-c.c`
- **Purpose:** Generic C fallback binding for i386 build.
- **Key symbols/config:** `__strcspn_generic` aliased to `__strcspn_ia32`.
- **Dependencies:** Reuses `sysdeps/x86_64/multiarch/strcspn-sse4.c`.
- **Integration role:** Supplies non-SSE4 path used by IFUNC set.
- **Risks/study notes:** Cross-arch source reuse; ABI/name assumptions must match i386 aliases.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcspn-ia32.S`
- **Purpose:** i686 assembly baseline `strcspn`.
- **Key symbols/config:** Renames to `__strcspn_ia32`; SHARED override for `libc_hidden_builtin_def`.
- **Dependencies:** Includes `sysdeps/i386/strcspn.S`.
- **Integration role:** Baseline impl in IFUNC pool.
- **Risks/study notes:** Hidden-symbol workaround exists because IFUNC + EBX/PLT constraints in shared libc.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strcspn.c`
- **Purpose:** IFUNC entry for `strcspn`.
- **Key symbols/config:** `ifunc-sse4_2.h`, `libc_ifunc_redirected`.
- **Dependencies:** `<string.h>`.
- **Integration role:** Selects SSE4.2 vs generic.
- **Risks/study notes:** Impl list coordination required.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strlen-ia32.S`
- **Purpose:** Baseline `strlen` for i686.
- **Key symbols/config:** `strlen -> __strlen_ia32` (SHARED); hidden-def override emits `__GI_strlen`.
- **Dependencies:** Includes `sysdeps/i386/i586/strlen.S`.
- **Integration role:** Non-SSE fallback for IFUNC.
- **Risks/study notes:** Same IFUNC/hidden-PLT EBX caveat.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strlen-sse2-bsf.S`
- **Purpose:** SSE2 `strlen` using `bsf` to locate first NUL bit.
- **Key symbols/config:** `__strlen_sse2_bsf`; stack-save macros for `%esi/%edi`; 64-byte scanning loop.
- **Dependencies:** `sysdep.h`, SSE2.
- **Integration role:** High-performance candidate where `bsf` is desirable.
- **Risks/study notes:** Bitmask/offset arithmetic is compact but easy to break; mixed return epilog paths.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strlen-sse2.S`
- **Purpose:** SSE2 `strlen`; macro-reused for `strnlen`, `strcat`, `strncat`.
- **Key symbols/config:** `USE_AS_STRNLEN`, `USE_AS_STRCAT`; symbol `STRLEN` default `__strlen_sse2`.
- **Dependencies:** `sysdep.h`, SSE2 ops (`pcmpeqb`, `pmovmskb`, `movaps`).
- **Integration role:** Core vector scanner reused by multiple APIs.
- **Risks/study notes:** Macro-conditioned control flow is complex; `strnlen` bounds logic and tail decoding are sensitive.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strlen.c`
- **Purpose:** IFUNC dispatch for `strlen` in shared libc.
- **Key symbols/config:** Uses `ifunc-sse2-bsf.h`.
- **Dependencies:** `<string.h>`.
- **Integration role:** Routes `strlen` to best implementation.
- **Risks/study notes:** Shared-only build condition.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncase-c.c`
- **Purpose:** Non-ASCII baseline for `strncasecmp`.
- **Key symbols/config:** Builds `__strncasecmp_nonascii` from `string/strncase.c`; strong alias to `__strncasecmp_ia32`.
- **Dependencies:** `<string.h>`, shared C core.
- **Integration role:** Baseline target used by IFUNC family.
- **Risks/study notes:** Locale/ASCII-fastpath behavior lives elsewhere; this is specifically non-ASCII path.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncase.c`
- **Purpose:** IFUNC wiring for `strncasecmp`/`__strncasecmp`.
- **Key symbols/config:** `ifunc-ssse3-sse4_2.h`, weak alias to public `strncasecmp`.
- **Dependencies:** `<string.h>`.
- **Integration role:** Selects SSSE3/SSE4.2 compare kernels.
- **Risks/study notes:** Public/private symbol mapping must remain stable.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncase_l-c.c`
- **Purpose:** Baseline `strncasecmp_l` non-ASCII implementation.
- **Key symbols/config:** `USE_IN_EXTENDED_LOCALE_MODEL 1`; strong aliases to `__strncasecmp_l_ia32` and `__GI___strncasecmp_l`.
- **Dependencies:** `<string.h>`, `string/strncase.c`.
- **Integration role:** Locale-aware fallback plus direct libc internal alias bypassing IFUNC.
- **Risks/study notes:** Explicit comment says libc’s own `strcasecmp_l` needs are minimal, so IFUNC bypass is intentional.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncase_l-sse4.S`
- **Purpose:** SSE4 variant wrapper for `strncasecmp_l`.
- **Key symbols/config:** `USE_AS_STRNCASECMP_L 1`; includes `strcmp-sse4.S`.
- **Dependencies:** shared compare kernel.
- **Integration role:** Vector candidate in IFUNC set.
- **Risks/study notes:** Behavior inherited from `strcmp-sse4.S` macro paths.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncase_l-ssse3.S`
- **Purpose:** SSSE3 variant wrapper for `strncasecmp_l`.
- **Key symbols/config:** `USE_AS_STRNCASECMP_L 1`; includes `strcmp-ssse3.S`.
- **Dependencies:** shared compare kernel.
- **Integration role:** Alternate IFUNC candidate.
- **Risks/study notes:** Same macro-coupled risk as SSE4 wrapper.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncase_l.c`
- **Purpose:** IFUNC dispatch for `strncasecmp_l`.
- **Key symbols/config:** Redirects both `strncasecmp_l` and `__strncasecmp_l`; weak alias to public name.
- **Dependencies:** `ifunc-ssse3-sse4_2.h`.
- **Integration role:** CPU feature selection for locale-aware case-insensitive compare.
- **Risks/study notes:** Must keep symbol redirects consistent with non-`_l` variant.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncat-c.c`
- **Purpose:** Baseline C `strncat` for ia32.
- **Key symbols/config:** `STRNCAT __strncat_ia32`, `STRNCAT_PRIMARY`.
- **Dependencies:** `string/strncat.c`.
- **Integration role:** Fallback implementation in IFUNC roster.
- **Risks/study notes:** Shared source template; macro definitions control exported symbol.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncat-sse2.S`
- **Purpose:** SSE2 `strncat` wrapper.
- **Key symbols/config:** `STRCAT __strncat_sse2`, `USE_AS_STRNCAT`.
- **Dependencies:** includes `strcat-sse2.S`.
- **Integration role:** Reuses strcat vector core with bounded-copy mode.
- **Risks/study notes:** Correctness tied to macro path in shared strcat assembly.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncat-ssse3.S`
- **Purpose:** SSSE3 `strncat` wrapper.
- **Key symbols/config:** `STRCAT __strncat_ssse3`, `USE_AS_STRNCAT`.
- **Dependencies:** includes `strcat-ssse3.S`.
- **Integration role:** Faster candidate for SSSE3 CPUs.
- **Risks/study notes:** Same macro-reuse coupling as SSE2 variant.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncat.c`
- **Purpose:** IFUNC dispatch for `strncat`.
- **Key symbols/config:** uses `ifunc-sse2-ssse3.h`.
- **Dependencies:** `<string.h>`.
- **Integration role:** Selects between ia32/sse2/ssse3 implementations.
- **Risks/study notes:** Header comment says “strcat” but file is `strncat`; watch copy/paste confusion.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncmp-c.c`
- **Purpose:** Baseline C `strncmp` for shared libc.
- **Key symbols/config:** `STRNCMP __strncmp_ia32`; hidden alias override to `__GI_strncmp`.
- **Dependencies:** `string/strncmp.c`.
- **Integration role:** Default non-vector path and internal non-PLT entry.
- **Risks/study notes:** Hidden symbol indirection is deliberate for IFUNC/shared behavior.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncmp-sse4.S`
- **Purpose:** SSE4.2 `strncmp` wrapper.
- **Key symbols/config:** `USE_AS_STRNCMP`, `STRCMP __strncmp_sse4_2`; SHARED-only.
- **Dependencies:** `strcmp-sse4.S`.
- **Integration role:** IFUNC candidate for shared builds.
- **Risks/study notes:** Not built in non-shared mode.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncmp-ssse3.S`
- **Purpose:** SSSE3 `strncmp` wrapper.
- **Key symbols/config:** `USE_AS_STRNCMP`, `STRCMP __strncmp_ssse3`; SHARED-only.
- **Dependencies:** `strcmp-ssse3.S`.
- **Integration role:** Mid-tier IFUNC candidate.
- **Risks/study notes:** Also shared-only.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncmp.c`
- **Purpose:** IFUNC dispatcher for `strncmp`.
- **Key symbols/config:** `ifunc-ssse3-sse4_2.h`.
- **Dependencies:** `<string.h>`.
- **Integration role:** Public `strncmp` -> selected backend.
- **Risks/study notes:** Shared-only definition guard.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncpy-c.c`
- **Purpose:** Baseline C `strncpy`.
- **Key symbols/config:** `STRNCPY __strncpy_ia32`; SHARED hidden alias to `__GI_strncpy`.
- **Dependencies:** `string/strncpy.c`.
- **Integration role:** Fallback and internal symbol target.
- **Risks/study notes:** Must match IFUNC-visible symbol names.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncpy-sse2.S`
- **Purpose:** SSE2 `strncpy` wrapper.
- **Key symbols/config:** `USE_AS_STRNCPY`, `STRCPY __strncpy_sse2`.
- **Dependencies:** includes `strcpy-sse2.S`.
- **Integration role:** Reuses `strcpy` engine with bounded/zero-fill semantics.
- **Risks/study notes:** Zero-fill correctness inherited from macro path.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncpy-ssse3.S`
- **Purpose:** SSSE3 `strncpy` wrapper.
- **Key symbols/config:** `USE_AS_STRNCPY`, `STRCPY __strncpy_ssse3`.
- **Dependencies:** includes `strcpy-ssse3.S`.
- **Integration role:** High-performance bounded-copy candidate.
- **Risks/study notes:** Couples directly to very complex `strcpy-ssse3.S` logic.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strncpy.c`
- **Purpose:** IFUNC dispatch for `strncpy`.
- **Key symbols/config:** `ifunc-sse2-ssse3.h`.
- **Dependencies:** `<string.h>`.
- **Integration role:** Chooses optimal backend at runtime.
- **Risks/study notes:** Keep with impl-list.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strnlen-c.c`
- **Purpose:** Baseline C `strnlen`.
- **Key symbols/config:** `STRNLEN __strnlen_ia32`; SHARED hidden aliases for `__GI_strnlen` and `__GI___strnlen`.
- **Dependencies:** `string/strnlen.c`.
- **Integration role:** Fallback path and internal symbol plumbing without PLT.
- **Risks/study notes:** Dual aliasing suggests both legacy/public internal entry points must resolve identically.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strnlen-sse2.S`
- **Purpose:** SSE2 `strnlen` wrapper.
- **Key symbols/config:** `USE_AS_STRNLEN`, `STRLEN __strnlen_sse2`.
- **Dependencies:** includes `strlen-sse2.S`.
- **Integration role:** Bounded-length vector scan candidate.
- **Risks/study notes:** Shares intricate bound logic with `strlen-sse2.S`.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strnlen.c`
- **Purpose:** IFUNC dispatch for `strnlen`/`__strnlen`.
- **Key symbols/config:** redirects both names; uses `ifunc-sse2.h`; weak alias public `strnlen`.
- **Dependencies:** `<string.h>`.
- **Integration role:** CPU-based selection and canonical internal symbol.
- **Risks/study notes:** Symbol duality (`strnlen` vs `__strnlen`) must remain coherent.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strpbrk-c.c`
- **Purpose:** Generic C backend binding for `strpbrk`.
- **Key symbols/config:** `__strpbrk_generic __strpbrk_ia32`.
- **Dependencies:** includes x86_64 shared C file `strpbrk-sse4.c`.
- **Integration role:** Baseline used by IFUNC set.
- **Risks/study notes:** Cross-directory reuse assumes portable C core.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strpbrk-ia32.S`
- **Purpose:** i686 assembly baseline `strpbrk`.
- **Key symbols/config:** `strpbrk -> __strpbrk_ia32`; SHARED hidden-def override.
- **Dependencies:** includes `sysdeps/i386/strpbrk.S`.
- **Integration role:** Fallback implementation.
- **Risks/study notes:** Same IFUNC hidden/EBX workaround pattern.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strpbrk.c`
- **Purpose:** IFUNC dispatch for `strpbrk`.
- **Key symbols/config:** `ifunc-sse4_2.h`.
- **Dependencies:** `<string.h>`.
- **Integration role:** Selects SSE4.2-capable implementation when available.
- **Risks/study notes:** Must align with `ifunc-impl-list.c`.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strrchr-ia32.S`
- **Purpose:** i686 baseline `strrchr`.
- **Key symbols/config:** `strrchr -> __strrchr_ia32`; SHARED hidden override; suppresses `weak_alias` locally.
- **Dependencies:** includes `sysdeps/i386/strrchr.S`.
- **Integration role:** Baseline IFUNC member.
- **Risks/study notes:** Weak-alias suppression hints symbol-management sensitivity during include reuse.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strrchr-sse2-bsf.S`
- **Purpose:** SSE2 `strrchr` variant using `bsf`/`bsr` for bit position extraction.
- **Key symbols/config:** `__strrchr_sse2_bsf`; handles unaligned/cross-cache prologs, tracks last match in registers.
- **Dependencies:** `sysdep.h`, SSE2.
- **Integration role:** High-performance variant in IFUNC pool.
- **Risks/study notes:** Multiple manual epilogs + state save/restore; subtle mask trimming around first NUL.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strrchr-sse2.S`
- **Purpose:** SSE2 `strrchr` implementation without `bsf`/`bsr`.
- **Key symbols/config:** `__strrchr_sse2`; extensive bit-test ladders (`FindZeroExit*`, `match_exit*`) instead of bit-scan ops.
- **Dependencies:** `sysdep.h`, SSE2.
- **Integration role:** Alternate SSE2 backend for CPUs/paths preferring non-bit-scan flow.
- **Risks/study notes:** Very large decision tree; high maintainability risk and branch-misprediction sensitivity.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strrchr.c`
- **Purpose:** IFUNC dispatch for `strrchr`.
- **Key symbols/config:** `ifunc-sse2-bsf.h`; weak alias `rindex`.
- **Dependencies:** `<string.h>`.
- **Integration role:** Runtime pick among ia32/sse2 flavors.
- **Risks/study notes:** Alias compatibility (`rindex`) must track chosen implementation semantics.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strspn-c.c`
- **Purpose:** Generic C backend binding for `strspn`.
- **Key symbols/config:** `__strspn_generic __strspn_ia32`.
- **Dependencies:** x86_64 shared C file `strspn-sse4.c`.
- **Integration role:** Baseline fallback.
- **Risks/study notes:** Shared-source dependency across arch trees.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strspn-ia32.S`
- **Purpose:** i686 baseline `strspn`.
- **Key symbols/config:** `strspn -> __strspn_ia32`; SHARED hidden-def override.
- **Dependencies:** `sysdeps/i386/strspn.S`.
- **Integration role:** Baseline IFUNC implementation.
- **Risks/study notes:** Same EBX/PLT IFUNC caveat in shared mode.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/strspn.c`
- **Purpose:** IFUNC dispatch for `strspn`.
- **Key symbols/config:** `ifunc-sse4_2.h`.
- **Dependencies:** `<string.h>`.
- **Integration role:** Chooses SIMD-enabled implementation when possible.
- **Risks/study notes:** Keep implementation list synced.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/varshift.c`
- **Purpose:** Reuse common `varshift` C implementation for i386 libc.
- **Key symbols/config:** build guard `IS_IN(libc)`.
- **Dependencies:** includes `sysdeps/x86_64/multiarch/varshift.c`.
- **Integration role:** Cross-arch shared utility code.
- **Risks/study notes:** Hidden dependence on x86_64 path stability/compatibility.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/varshift.h`
- **Purpose:** Header passthrough for `varshift` helpers.
- **Key symbols/config:** direct include of x86_64 variant.
- **Dependencies:** `sysdeps/x86_64/multiarch/varshift.h`.
- **Integration role:** Unifies declarations for reused implementation.
- **Risks/study notes:** Tight coupling to external header layout.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcschr-c.c`
- **Purpose:** Baseline C `wcschr` (`__wcschr_ia32`) with libc internal alias setup.
- **Key symbols/config:** overrides hidden/weak alias macros; SHARED defines `__GI_wcschr` and `__GI___wcschr`.
- **Dependencies:** `<wchar.h>`, `wcsmbs/wcschr.c`.
- **Integration role:** Non-SSE fallback and internal symbol provider.
- **Risks/study notes:** Macro overrides are invasive; easy to break symbol visibility if refactored.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcschr-sse2.S`
- **Purpose:** SSE2 `wcschr` (no `bsf`), scanning 32-bit wide chars.
- **Key symbols/config:** `__wcschr_sse2`; uses `pcmpeqd` and `pmovmskb`, cache-line split handling.
- **Dependencies:** `sysdep.h`, SSE2.
- **Integration role:** Vectorized IFUNC candidate for wide-char search.
- **Risks/study notes:** Mask interpretation differs from byte-string variants due to 4-byte elements.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcschr.c`
- **Purpose:** IFUNC dispatcher for `wcschr` / `__wcschr`.
- **Key symbols/config:** `ifunc-sse2.h`; weak alias to `wcschr`.
- **Dependencies:** `<wchar.h>`.
- **Integration role:** Chooses ia32 vs SSE2 implementation.
- **Risks/study notes:** Dual-symbol redirect must stay consistent.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcscmp-c.c`
- **Purpose:** Baseline C `wcscmp` as `__wcscmp_ia32`.
- **Key symbols/config:** SHARED hidden alias to `__GI___wcscmp`; weak alias disabled in this unit.
- **Dependencies:** `<wchar.h>`, `wcsmbs/wcscmp.c`.
- **Integration role:** Fallback implementation for IFUNC set.
- **Risks/study notes:** Signed comparison semantics are handled in core C logic.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcscmp-sse2.S`
- **Purpose:** SSE2 `wcscmp` with signed wchar comparison behavior.
- **Key symbols/config:** `__wcscmp_sse2`; many alignment/cross-cache state-machine paths; first 16-byte scalar precheck.
- **Dependencies:** `sysdep.h`, SSE2.
- **Integration role:** High-performance IFUNC backend.
- **Risks/study notes:** Extremely large control-flow graph; comment explicitly warns signedness differs from `strcmp`.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcscmp.c`
- **Purpose:** IFUNC dispatch for `wcscmp` / `__wcscmp`.
- **Key symbols/config:** `ifunc-sse2.h`, weak alias public `wcscmp`.
- **Dependencies:** `<wchar.h>`.
- **Integration role:** Runtime CPU dispatch.
- **Risks/study notes:** Must align with baseline and SSE2 symbol names.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcscpy-c.c`
- **Purpose:** Baseline C `wcscpy` binding (`__wcscpy_ia32` in libc).
- **Key symbols/config:** simple macro rename under `IS_IN(libc)`.
- **Dependencies:** `wcsmbs/wcscpy.c`.
- **Integration role:** Fallback for IFUNC selection.
- **Risks/study notes:** Minimal wrapper; behavior entirely in shared C source.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcscpy-ssse3.S`
- **Purpose:** SSSE3 `wcscpy` vector implementation.
- **Key symbols/config:** `__wcscpy_ssse3`; alignment-specialized paths (`Shl4/8/12`, `Aligned64Loop`), tail exits on 32-bit element boundaries.
- **Dependencies:** `sysdep.h`, SSE2/SSSE3 instructions.
- **Integration role:** Optimized backend selected on SSSE3 hardware.
- **Risks/study notes:** Similar complexity profile to byte-copy SIMD code; tail/null detection correctness is critical.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcscpy.c`
- **Purpose:** IFUNC setup for `wcscpy` with manual selector.
- **Key symbols/config:** local `IFUNC_SELECTOR()` using `__get_cpu_features()` and `CPU_FEATURE_USABLE_P(SSSE3)`; picks `OPTIMIZE(ssse3)` else `OPTIMIZE(ia32)`.
- **Dependencies:** `<init-arch.h>`, `<wchar.h>`.
- **Integration role:** Explicit two-way dispatch (no generic helper header).
- **Risks/study notes:** Selector logic duplicated locally; must track cpu-feature API changes.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcslen-c.c`
- **Purpose:** Baseline C `wcslen` aliasing to `__wcslen_ia32`.
- **Key symbols/config:** macro `WCSLEN __wcslen_ia32`.
- **Dependencies:** `<wchar.h>`, `wcsmbs/wcslen.c`.
- **Integration role:** Fallback implementation.
- **Risks/study notes:** Straight wrapper.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcslen-sse2.S`
- **Purpose:** SSE2 `wcslen` scanning 32-bit code units.
- **Key symbols/config:** `__wcslen_sse2`; scalar prolog for first 8 wchar_t, then SIMD loops and 64-byte aggregate checks.
- **Dependencies:** `sysdep.h`, SSE2.
- **Integration role:** Vectorized IFUNC candidate.
- **Risks/study notes:** Return index derivation uses mask nibble logic after right-shift-by-2 length conversion; easy source of off-by-one bugs.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcslen.c`
- **Purpose:** IFUNC dispatch for `wcslen` (`__wcslen` internal symbol).
- **Key symbols/config:** `ifunc-sse2.h`; weak alias to public `wcslen`.
- **Dependencies:** `<wchar.h>`.
- **Integration role:** Runtime backend selection.
- **Risks/study notes:** Internal symbol rename (`__wcslen`) is intentional and non-obvious.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcsrchr-c.c`
- **Purpose:** Baseline C `wcsrchr` binding to `__wcsrchr_ia32`.
- **Key symbols/config:** macro rename only.
- **Dependencies:** `wcsmbs/wcsrchr.c`.
- **Integration role:** Fallback implementation.
- **Risks/study notes:** Minimal wrapper.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcsrchr-sse2.S`
- **Purpose:** SSE2 `wcsrchr` without `bsf`, tracking last seen match while searching for terminator.
- **Key symbols/config:** `__wcsrchr_sse2`; unaligned/crosscache prolog, loop with saved match state in `%edx/%esi`.
- **Dependencies:** `sysdep.h`, SSE2.
- **Integration role:** Optimized wide-char reverse-search backend.
- **Risks/study notes:** Interaction between “last match” state and zero-termination cut-off is delicate.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wcsrchr.c`
- **Purpose:** IFUNC dispatch for `wcsrchr`.
- **Key symbols/config:** `ifunc-sse2.h`.
- **Dependencies:** `<wchar.h>`.
- **Integration role:** Chooses best implementation for runtime CPU.
- **Risks/study notes:** Standard wrapper; must stay in impl list.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wmemcmp-c.c`
- **Purpose:** Baseline C `wmemcmp` alias `__wmemcmp_ia32`.
- **Key symbols/config:** macro `WMEMCMP`.
- **Dependencies:** `<wchar.h>`, `wcsmbs/wmemcmp.c`.
- **Integration role:** Fallback comparison path.
- **Risks/study notes:** Straightforward wrapper.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wmemcmp-sse4.S`
- **Purpose:** SSE4.2 `wmemcmp` wrapper.
- **Key symbols/config:** `USE_AS_WMEMCMP 1`, `MEMCMP __wmemcmp_sse4_2`.
- **Dependencies:** `memcmp-sse4.S`.
- **Integration role:** High-end IFUNC candidate.
- **Risks/study notes:** Semantics depend on shared memcmp kernel’s wchar-mode macro branches.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wmemcmp-ssse3.S`
- **Purpose:** SSSE3 `wmemcmp` wrapper.
- **Key symbols/config:** `USE_AS_WMEMCMP 1`, `MEMCMP __wmemcmp_ssse3`.
- **Dependencies:** `memcmp-ssse3.S`.
- **Integration role:** Mid-tier IFUNC candidate.
- **Risks/study notes:** Same macro-coupling considerations.

### `sources/base-system/glibc/sysdeps/i386/i686/multiarch/wmemcmp.c`
- **Purpose:** IFUNC dispatch for `wmemcmp`.
- **Key symbols/config:** `ifunc-ssse3-sse4_2.h`; redirects `wmemcmp` to internal `__wmemcmp`; weak alias back.
- **Dependencies:** `<wchar.h>`.
- **Integration role:** Runtime selection among ia32/ssse3/sse4.2.
- **Risks/study notes:** Correct internal symbol exposure (`__wmemcmp`) is crucial for libc callers.

