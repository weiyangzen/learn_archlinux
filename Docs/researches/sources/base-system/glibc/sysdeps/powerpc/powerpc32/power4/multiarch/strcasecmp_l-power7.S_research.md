# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strcasecmp_l-power7.S

Source group: `group-002874-228abc75c6aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/Makefile`
- Purpose: Registers PowerPC32 multiarch string/memory routine objects for `subdir=string`.
- Important symbols/configuration: `sysdep_routines += ...` lists tuned variants (`power7`, `power6`, `a2`, `cell`, `ppc32`) and dispatch helpers (`wordcopy-*`, `memmove-*`).
- Dependencies: Glibc sysdeps build system and per-symbol source files in this directory.
- Integration role / risks / study notes: This list is the build-time inventory that IFUNC dispatch relies on; omissions here silently remove an implementation from final libc.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/ifunc-impl-list.c`
- Purpose: Exposes available IFUNC candidates per function for PPC32.
- Important symbols/configuration: `__libc_ifunc_impl_list`, `IFUNC_IMPL`, `IFUNC_IMPL_ADD`, `GLRO(dl_powerpc_cpu_features)`, normalized `hwcap` backfilling (`ARCH_2_06` implies older caps).
- Dependencies: `ldsodefs.h`, `ifunc-impl-list.h`, `cpu-features.h`, and all `__foo_variant` symbols.
- Integration role / risks / study notes: Used by glibc IFUNC introspection/selection plumbing; correctness depends on matching this list with actual built symbols and consistent `hwcap` conditions.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/init-arch.h`
- Purpose: Shared macro block to initialize hardware capability state for IFUNC selectors.
- Important symbols/configuration: `__GLRO(value)` guarded access to `_rtld_global_ro`, `INIT_ARCH()` computes `hwcap`, `hwcap2`, `use_cached_memopt`, and backfills legacy capability bits.
- Dependencies: `ldsodefs.h`, `cpu-features.h`, SHARED vs rtld build context.
- Integration role / risks / study notes: Core selector prelude included by many multiarch C dispatchers; subtle relocation/early-loader safety logic is critical for correctness.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memchr-power7.S`
- Purpose: Declares `__memchr_power7` entry and reuses POWER7 assembly body.
- Important symbols/configuration: Redefines `ENTRY/END`, disables `weak_alias` and hidden-def macros before including `power7/memchr.S`.
- Dependencies: `sysdep.h`, `sysdeps/powerpc/powerpc32/power7/memchr.S`.
- Integration role / risks / study notes: Thin symbol-wrapper pattern; mistakes in macro overrides can create wrong exported names/aliases.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memchr-ppc32.c`
- Purpose: Builds default PPC32 `memchr` implementation as `__memchr_ppc`.
- Important symbols/configuration: `#define MEMCHR __memchr_ppc`, includes `string/memchr.c`, SHARED hidden version alias to `__GI_memchr`.
- Dependencies: `string.h`, generic `string/memchr.c`.
- Integration role / risks / study notes: Provides non-VSX fallback used by IFUNC selector.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memchr.c`
- Purpose: IFUNC dispatcher for `memchr` in libc build.
- Important symbols/configuration: Redirect macro `memchr->__redirect_memchr`, selects `__memchr_power7` if `PPC_FEATURE_HAS_VSX` else `__memchr_ppc`, weak-aliases `memchr`.
- Dependencies: `init-arch.h`, `string.h`, both variant symbols.
- Integration role / risks / study notes: Contains PPC32-specific comment about avoiding local IFUNC-call aliasing pitfalls.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memcmp-power7.S`
- Purpose: Declares `__memcmp_power7` and includes POWER7 memcmp core.
- Important symbols/configuration: Overrides `EALIGN/END`; suppresses hidden/weak/strong alias generation.
- Dependencies: `sysdep.h`, `power7/memcmp.S`.
- Integration role / risks / study notes: Wrapper isolates symbol naming for multiarch variant.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memcmp-ppc32.S`
- Purpose: Default PPC32 `memcmp` symbol wrapper around power4 implementation.
- Important symbols/configuration: In libc build, maps entry to `__memcmp_ppc`, sets `__GI_memcmp`, and defines weak/strong aliases to that symbol.
- Dependencies: `sysdep.h`, `power4/memcmp.S`.
- Integration role / risks / study notes: Baseline implementation for non-VSX path and loader-safe behavior.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memcmp.c`
- Purpose: IFUNC-dispatched `memcmp` for libc.
- Important symbols/configuration: `libc_ifunc_redirected(__redirect_memcmp, memcmp, vsx?power7:ppc)` with DWARF/GDB handling note.
- Dependencies: `init-arch.h`, `shlib-compat.h`, variant symbols.
- Integration role / risks / study notes: Selection is binary (VSX vs default), simpler than memcpy/memset tiers.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memcpy-a2.S`
- Purpose: Symbol wrapper for A2-optimized memcpy.
- Important symbols/configuration: Exposes `__memcpy_a2`; includes `a2/memcpy.S`.
- Dependencies: `sysdep.h`, `sysdeps/powerpc/powerpc32/a2/memcpy.S`.
- Integration role / risks / study notes: Chosen when `ARCH_2_06` branch wins in dispatcher.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memcpy-cell.S`
- Purpose: Symbol wrapper for CELL BE optimized memcpy.
- Important symbols/configuration: Exposes `__memcpy_cell`; includes `cell/memcpy.S`.
- Dependencies: `sysdep.h`, `sysdeps/powerpc/powerpc32/cell/memcpy.S`.
- Integration role / risks / study notes: Used only when `PPC_FEATURE_CELL_BE` is present and higher tiers are unavailable.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memcpy-power6.S`
- Purpose: Symbol wrapper for POWER6 memcpy.
- Important symbols/configuration: Exposes `__memcpy_power6`; includes `power6/memcpy.S`.
- Dependencies: `sysdep.h`, `sysdeps/powerpc/powerpc32/power6/memcpy.S`.
- Integration role / risks / study notes: Mid-tier fallback between POWER7/A2 and generic PPC.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memcpy-power7.S`
- Purpose: Symbol wrapper for POWER7 memcpy.
- Important symbols/configuration: Exposes `__memcpy_power7`; includes `power7/memcpy.S`.
- Dependencies: `sysdep.h`, `sysdeps/powerpc/powerpc32/power7/memcpy.S`.
- Integration role / risks / study notes: Fast path for VSX-capable CPUs.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memcpy-ppc32.S`
- Purpose: Default PPC32 memcpy symbol and hidden alias wiring in shared libc.
- Important symbols/configuration: Defines `__memcpy_ppc`; in SHARED libc sets `__GI_memcpy = __memcpy_ppc`.
- Dependencies: `sysdep.h`, `power4/memcpy.S`.
- Integration role / risks / study notes: Baseline used in selector tail and for internal non-IFUNC-safe phases.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memcpy.c`
- Purpose: Multi-tier IFUNC dispatcher for memcpy.
- Important symbols/configuration: SHARED+libc only; selection chain `VSX->power7`, `ARCH_2_06->a2`, `ARCH_2_05->power6`, `CELL_BE->cell`, else `ppc`.
- Dependencies: `init-arch.h`, `shlib-compat.h`, all five variant symbols.
- Integration role / risks / study notes: Most complex selection tree here; static binaries intentionally excluded because memcpy may be needed before IFUNC init.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memmove-power7.c`
- Purpose: Builds POWER7 memmove variant via generic `string/memmove.c`.
- Important symbols/configuration: Remaps `_wordcopy_*` helpers to `_power7` symbols and `memcpy` to `__memcpy_power7`; exports `MEMMOVE __memmove_power7`.
- Dependencies: `string.h`, `memcopy.h`, `string/memmove.c`, power7 wordcopy/memcpy symbols.
- Integration role / risks / study notes: Couples memmove performance to matching wordcopy+memcpy variant set.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memmove-ppc.c`
- Purpose: Default PPC memmove variant build.
- Important symbols/configuration: Maps helpers to `_ppc` symbols; `memcpy` to `__memcpy_ppc`; SHARED hidden alias to `__GI_memmove`.
- Dependencies: `string.h`, `memcopy.h`, `string/memmove.c`.
- Integration role / risks / study notes: Baseline fallback for memmove IFUNC.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memmove.c`
- Purpose: IFUNC dispatcher for memmove.
- Important symbols/configuration: SHARED+libc selects `__memmove_power7` on VSX else `__memmove_ppc`; non-multiarch path includes generic `string/memmove.c`.
- Dependencies: `init-arch.h`, `string.h`, variant symbols.
- Integration role / risks / study notes: Simpler 2-way dispatch; compile-time branch preserves non-shared/static behavior.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/mempcpy-power7.S`
- Purpose: Symbol wrapper for POWER7 mempcpy.
- Important symbols/configuration: Defines entry `__mempcpy_power7` and includes `power7/mempcpy.S`.
- Dependencies: `sysdep.h`, power7 mempcpy asm.
- Integration role / risks / study notes: Provides accelerated IFUNC target.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/mempcpy-ppc32.c`
- Purpose: Default PPC mempcpy variant.
- Important symbols/configuration: `MEMPCPY __mempcpy_ppc`, disables some alias macros, SHARED hidden version to `__GI_mempcpy`.
- Dependencies: generic `string/mempcpy.c`.
- Integration role / risks / study notes: Supplies stable base implementation and symbol-version mapping.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/mempcpy.c`
- Purpose: IFUNC dispatch for internal `__mempcpy` plus public `mempcpy` alias.
- Important symbols/configuration: Redirects `mempcpy`/`__mempcpy`, disables stpcpy redirection/inlines, selects power7 on VSX else ppc, then `weak_alias(__mempcpy, mempcpy)`.
- Dependencies: `string.h`, `init-arch.h`, `shlib-compat.h`.
- Integration role / risks / study notes: Dual-symbol redirection here is more intricate than many peers.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memrchr-power7.S`
- Purpose: Symbol wrapper for POWER7 memrchr.
- Important symbols/configuration: Exposes `__memrchr_power7`; suppresses alias/hide macros; includes `power7/memrchr.S`.
- Dependencies: `sysdep.h`, power7 memrchr asm.
- Integration role / risks / study notes: Mirrors memchr wrapper pattern.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memrchr-ppc32.c`
- Purpose: Default PPC memrchr build and alias wiring.
- Important symbols/configuration: `MEMRCHR __memrchr_ppc`; after including generic source, defines `__memrchr` aliases differently for SHARED vs non-SHARED.
- Dependencies: `string.h`, `string/memrchr.c`.
- Integration role / risks / study notes: Symbol alias section is delicate; easy place for ABI/linkage regressions.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memrchr.c`
- Purpose: IFUNC dispatcher for memrchr.
- Important symbols/configuration: Redirects `memrchr` and selects `__memrchr_power7` on VSX else `__memrchr_ppc`.
- Dependencies: `init-arch.h`, `shlib-compat.h`.
- Integration role / risks / study notes: Standard 2-way selector with fallback to generic file when not in libc.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memset-power6.S`
- Purpose: Wrapper exposing POWER6 memset variant.
- Important symbols/configuration: Defines `__memset_power6`; includes `power6/memset.S`; suppresses hidden builtin def.
- Dependencies: `sysdep.h`, power6 memset asm.
- Integration role / risks / study notes: Mid-tier memset fallback for ARCH_2_05.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memset-power7.S`
- Purpose: Wrapper exposing POWER7 memset variant.
- Important symbols/configuration: Defines `__memset_power7`; includes `power7/memset.S`.
- Dependencies: `sysdep.h`, power7 memset asm.
- Integration role / risks / study notes: VSX fast path target.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memset-ppc32.S`
- Purpose: Default PPC32 memset symbol/alias wrapper.
- Important symbols/configuration: In SHARED libc defines `__memset_ppc` and maps `__GI_memset` to it.
- Dependencies: `sysdep.h`, `power4/memset.S`.
- Integration role / risks / study notes: Base implementation for selector fallback and internal calls.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/memset.c`
- Purpose: IFUNC dispatcher for memset.
- Important symbols/configuration: SHARED+libc chain `VSX->power7`, else `ARCH_2_05->power6`, else `ppc`.
- Dependencies: `init-arch.h`, `shlib-compat.h`, variant symbols.
- Integration role / risks / study notes: Tiered but smaller tree than memcpy.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/rawmemchr-power7.S`
- Purpose: Wrapper exposing POWER7 rawmemchr implementation.
- Important symbols/configuration: Defines `__rawmemchr_power7`; suppresses default alias/hidden macros; includes `power7/rawmemchr.S`.
- Dependencies: `sysdep.h`, power7 rawmemchr asm.
- Integration role / risks / study notes: Comment typo (`rawrawmemchr`) indicates low-risk docs inconsistency.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/rawmemchr-ppc32.c`
- Purpose: Default PPC rawmemchr variant.
- Important symbols/configuration: `RAWMEMCHR __rawmemchr_ppc`, disables weak alias, SHARED hidden def to `__GI___rawmemchr`.
- Dependencies: `string.h`, `string/rawmemchr.c`.
- Integration role / risks / study notes: Provides base symbol consumed by IFUNC dispatcher.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/rawmemchr.c`
- Purpose: IFUNC dispatcher for internal `__rawmemchr` with public `rawmemchr` alias.
- Important symbols/configuration: Redirect `__rawmemchr`, select power7 on VSX else ppc, `weak_alias(__rawmemchr, rawmemchr)`.
- Dependencies: `init-arch.h`, `shlib-compat.h`.
- Integration role / risks / study notes: Similar dual-symbol pattern as `strnlen`/`mempcpy`.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/rtld-memcmp.S`
- Purpose: Loader-local memcmp implementation include.
- Important symbols/configuration: Simple include of `power4/memcmp.S`; no IFUNC.
- Dependencies: power4 memcmp asm.
- Integration role / risks / study notes: Ensures rtld has early-safe memcmp independent of multiarch dispatch.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/rtld-memset.S`
- Purpose: Loader-local memset implementation include.
- Important symbols/configuration: Includes `power4/memset.S`.
- Dependencies: power4 memset asm.
- Integration role / risks / study notes: Avoids IFUNC/runtime-feature dependencies in dynamic loader.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/rtld-strchr.S`
- Purpose: Loader-local strchr implementation include.
- Important symbols/configuration: Includes `powerpc32/strchr.S`.
- Dependencies: base PPC32 strchr asm.
- Integration role / risks / study notes: Keeps rtld minimal and deterministic before libc relocation completes.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/rtld-strnlen.c`
- Purpose: Loader-local strnlen build from generic C.
- Important symbols/configuration: Includes `string/strnlen.c` directly.
- Dependencies: generic string source.
- Integration role / risks / study notes: Another non-IFUNC rtld-safe helper.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strcasecmp-power7.S`
- Purpose: Wrapper exposing POWER7 strcasecmp.
- Important symbols/configuration: Entry symbol `__strcasecmp_power7`; alias/hide macros neutralized; includes `power7/strcasecmp.S`.
- Dependencies: `sysdep.h`, power7 strcasecmp asm.
- Integration role / risks / study notes: VSX-optimized case-insensitive compare candidate.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strcasecmp.c`
- Purpose: Builds default strcasecmp body then wraps with IFUNC-selected public symbol.
- Important symbols/configuration: During include defines `strcasecmp` as `__strcasecmp_ppc`; later `libc_ifunc(__libc_strcasecmp, vsx?power7:ppc)` and `weak_alias` to `strcasecmp`.
- Dependencies: `string/strcasecmp.c`, `init-arch.h`, `shlib-compat.h`.
- Integration role / risks / study notes: Two-phase pattern (compile default body, then IFUNC alias) differs from redirect-heavy files.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strcasecmp_l-power7.S`
- Purpose: Wrapper exposing POWER7 locale-aware `strcasecmp_l`.
- Important symbols/configuration: Symbol `__strcasecmp_l_power7`, defines `USE_IN_EXTENDED_LOCALE_MODEL`, includes shared power7 `strcasecmp.S`.
- Dependencies: `sysdep.h`, power7 strcasecmp asm supporting locale mode.
- Integration role / risks / study notes: Locale model macro is the key behavioral toggle.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strcasecmp_l.c`
- Purpose: Default `strcasecmp_l` build plus IFUNC dispatch.
- Important symbols/configuration: Defines `strcasecmp_l` as `__strcasecmp_l_ppc` during generic include; later IFUNC chooses power7 vs ppc and weak-aliases public symbol.
- Dependencies: `string/strcasecmp_l.c`, `init-arch.h`, `shlib-compat.h`.
- Integration role / risks / study notes: Mirrors `strcasecmp.c` with locale-specific ABI.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strchr-power7.S`
- Purpose: Wrapper exposing POWER7 strchr.
- Important symbols/configuration: Defines `__strchr_power7`; disables weak/hidden macros; includes `power7/strchr.S`.
- Dependencies: `sysdep.h`, power7 strchr asm.
- Integration role / risks / study notes: VSX/cmpb optimized candidate for IFUNC.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strchr-ppc32.S`
- Purpose: Default PPC32 strchr wrapper.
- Important symbols/configuration: In SHARED mode emits `__strchr_ppc` entry and maps `__GI_strchr`; includes base `powerpc32/strchr.S`.
- Dependencies: `sysdep.h`, base strchr asm.
- Integration role / risks / study notes: Includes `CALL_MCOUNT` in ENTRY macro, so profiling instrumentation interactions matter.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strchr.c`
- Purpose: IFUNC dispatcher for strchr (and alias `index`).
- Important symbols/configuration: SHARED+libc only; disables string inlines; selects power7 on VSX else ppc; `weak_alias(strchr, index)`.
- Dependencies: `init-arch.h`, `shlib-compat.h`, variant symbols.
- Integration role / risks / study notes: Must keep inline suppression to avoid macro redefinition conflicts.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strchrnul-power7.S`
- Purpose: Wrapper exposing POWER7 strchrnul.
- Important symbols/configuration: Defines `__strchrnul_power7`; suppresses alias/hide macros; includes `power7/strchrnul.S`.
- Dependencies: `sysdep.h`, power7 strchrnul asm.
- Integration role / risks / study notes: Same wrapper-template pattern as memchr/strchr.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strchrnul-ppc32.c`
- Purpose: Default PPC strchrnul variant and alias exports.
- Important symbols/configuration: `STRCHRNUL __strchrnul_ppc`; after generic include defines `__strchrnul` alias and SHARED hidden versioning.
- Dependencies: `string.h`, `string/strchrnul.c`.
- Integration role / risks / study notes: ABI handling differs SHARED vs static (`weak_alias` in non-shared).

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strchrnul.c`
- Purpose: IFUNC dispatch for internal `__strchrnul` and public `strchrnul`.
- Important symbols/configuration: Redirects both names, selects power7 on VSX else ppc, then `weak_alias(__strchrnul, strchrnul)`.
- Dependencies: `init-arch.h`, `shlib-compat.h`.
- Integration role / risks / study notes: Dual redirect pattern prevents symbol collisions with inlined headers.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strlen-power7.S`
- Purpose: Wrapper exposing POWER7 strlen.
- Important symbols/configuration: Defines `__strlen_power7`; includes `power7/strlen.S`; hidden builtin def suppressed.
- Dependencies: `sysdep.h`, power7 strlen asm.
- Integration role / risks / study notes: IFUNC fast path for VSX-capable chips.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strlen-ppc32.S`
- Purpose: Default PPC32 strlen wrapper for SHARED libc.
- Important symbols/configuration: Defines `__strlen_ppc` and maps `__GI_strlen` when SHARED+libc; includes base `powerpc32/strlen.S`.
- Dependencies: `sysdep.h`, base strlen asm.
- Integration role / risks / study notes: Minimal baseline symbol for selector fallback.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strlen.c`
- Purpose: IFUNC dispatcher for strlen.
- Important symbols/configuration: SHARED+libc redirect, then `libc_ifunc_redirected(__redirect_strlen, strlen, vsx?power7:ppc)`.
- Dependencies: `init-arch.h`, `shlib-compat.h`.
- Integration role / risks / study notes: No non-shared branch here; static/other contexts rely on different source resolution.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strnlen-power7.S`
- Purpose: Wrapper exposing POWER7 strnlen.
- Important symbols/configuration: Defines `__strnlen_power7`; suppresses hidden defs; includes `power7/strnlen.S`.
- Dependencies: `sysdep.h`, power7 strnlen asm.
- Integration role / risks / study notes: Optimized bounded-length scan variant.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strnlen-ppc32.c`
- Purpose: Default PPC `__strnlen_ppc` build with internal aliases.
- Important symbols/configuration: `STRNLEN __strnlen_ppc`; SHARED block sets hidden aliases for both `strnlen` and `__strnlen`.
- Dependencies: `string/strnlen.c`.
- Integration role / risks / study notes: Alias macros here prevent PLT use for internal libc calls.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/strnlen.c`
- Purpose: IFUNC dispatch for internal `__strnlen` and public `strnlen`.
- Important symbols/configuration: Redirects both names, selects power7 on VSX else ppc, then weak-aliases `strnlen`.
- Dependencies: `init-arch.h`, `shlib-compat.h`.
- Integration role / risks / study notes: Standard dual-symbol dispatch; tightly coupled to `strnlen-ppc32.c` alias setup.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/wordcopy-power7.c`
- Purpose: Builds POWER7-named wordcopy helper symbols.
- Important symbols/configuration: Defines `WORDCOPY_*` macros mapping to `_power7` symbols; includes `power6/wordcopy.c`.
- Dependencies: `sysdeps/powerpc/power6/wordcopy.c`.
- Integration role / risks / study notes: Reuses POWER6 wordcopy core under POWER7 symbol names for memmove variant linkage.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/multiarch/wordcopy-ppc32.c`
- Purpose: Builds default PPC wordcopy helpers or generic fallback outside libc.
- Important symbols/configuration: In libc maps `WORDCOPY_*` to `_ppc` symbols and includes `power4/wordcopy.c`; otherwise includes `string/wordcopy.c`.
- Dependencies: `power4/wordcopy.c` or generic `string/wordcopy.c`.
- Integration role / risks / study notes: Foundational helper layer for memmove implementations; libc/non-libc split is important for consistency.

