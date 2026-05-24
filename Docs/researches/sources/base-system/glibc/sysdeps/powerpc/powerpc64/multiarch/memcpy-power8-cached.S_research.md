# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcpy-power8-cached.S

Source group: `group-002973-5e5a071fdd02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/Makefile`
- Purpose/integration: build manifest for PPC64 multiarch string/memory routines under `subdir=string`; drives which arch-specific objects are compiled for IFUNC dispatch.
- Symbols/config: `sysdep_routines += ...` lists baseline and tuned variants; extra POWER9/10 variants gated by `filter %le,$(config-machine)` (little-endian only); `CFLAGS-strncmp-ppc64.c += $(no-stack-protector)` for early/static init safety.
- Risks/study: list and IFUNC selectors must stay synchronized; missing/extra entries cause unresolved symbols or dead code.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/ifunc-impl-list.c`
- Purpose/integration: central enumerator for `__libc_ifunc_impl_list`, exposing all candidate implementations per function for runtime loader/tests/introspection.
- Symbols/config: uses `GLRO(dl_powerpc_cpu_features)` (`hwcap`, `hwcap2`) and `dl_cache_line_size`; normalizes ISA inheritance (`ARCH_2_06` implies POWER5/4 bits, etc.); heavy use of `IFUNC_IMPL`/`IFUNC_IMPL_ADD`.
- Dependencies/risks: coupled to all exported `__foo_powerX` symbols and to endian guards; wrong predicates (Altivec/VSX/cacheline/ISEL) can select invalid code paths.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/init-arch.h`
- Purpose/integration: reuses PPC32 power4 multiarch arch-init header for PPC64 selectors.
- Dependencies: includes `sysdeps/powerpc/powerpc32/power4/multiarch/init-arch.h`.
- Risks/study: cross-arch shared init contract; changes in PPC32 header affect PPC64 IFUNC setup.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memchr-power7.S`
- Purpose/integration: defines `__memchr_power7` symbol by including POWER7 assembly core.
- Symbols/config: macro remap `MEMCHR`, suppresses aliases/hidden defs for variant object integration.
- Risks/study: thin wrapper; correctness/perf lives in included `power7/memchr.S`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memchr-power8.S`
- Purpose/integration: POWER8 `memchr` variant wrapper (`__memchr_power8`).
- Symbols/config: same alias suppression pattern as POWER7 wrapper.
- Risks/study: selected only with `ARCH_2_07 + ALTIVEC` in dispatch.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memchr-ppc64.c`
- Purpose/integration: baseline PPC64 `memchr` implementation object (`__memchr_ppc`) from generic C.
- Dependencies: includes `string/memchr.c` with `MEMCHR` macro override.
- Risks/study: serves fallback for all CPUs lacking tuned predicates.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memchr.c`
- Purpose/integration: IFUNC selector for `__memchr`/`memchr` in libc shared build.
- Symbols/config: chooses power8 -> power7 -> ppc using `hwcap2/hwcap`; uses `libc_ifunc`, `weak_alias`, `libc_hidden_builtin_def`.
- Risks/study: static/non-libc path falls back to generic include; dispatch only active under `IS_IN(libc)`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcmp-power10.S`
- Purpose/integration: LE POWER10 `memcmp` variant wrapper (`__memcmp_power10`).
- Symbols/config: disables alias/hidden macros to avoid conflicting exports in variant object.
- Risks/study: little-endian include target `le/power10/memcmp.S`; dispatch must gate by VSX + ARCH_3_1.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcmp-power4.S`
- Purpose/integration: POWER4 `memcmp` variant wrapper.
- Symbols/config: binds `MEMCMP` to `__memcmp_power4`.
- Risks/study: middle-tier fallback before generic ppc in selector.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcmp-power7.S`
- Purpose/integration: POWER7 `memcmp` variant wrapper.
- Symbols/config: maps symbol and strips aliases.
- Risks/study: selected on `ARCH_2_06`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcmp-power8.S`
- Purpose/integration: POWER8 `memcmp` wrapper.
- Symbols/config: `__memcmp_power8` from `power8/memcmp.S`.
- Risks/study: requires `ARCH_2_07 + ALTIVEC` in selectors.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcmp-ppc64.c`
- Purpose/integration: baseline `__memcmp_ppc` compiled from generic `string/memcmp.c`.
- Symbols/config: custom `weak_alias`/`strong_alias`; shared-lib hidden version mapping to `__GI_memcmp`.
- Risks/study: alias macro behavior is critical for symbol versioning/ABI visibility.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcmp.c`
- Purpose/integration: primary IFUNC redirector for public `memcmp`.
- Symbols/config: `libc_ifunc_redirected(__redirect_memcmp, memcmp, ...)`, order power10->power8->power7->power4->ppc.
- Risks/study: selector order defines precedence; LE-only power10 guard avoids BE build breaks.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcpy-a2.S`
- Purpose/integration: A2-specific `memcpy` wrapper (`__memcpy_a2`).
- Dependencies: includes `a2/memcpy.S`; disables hidden builtin macro.
- Risks/study: selected as ARCH_2_06 non-Altivec path in `memcpy.c`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcpy-cell.S`
- Purpose/integration: CELL BE `memcpy` wrapper (`__memcpy_cell`).
- Symbols/config: plain wrapper around `cell/memcpy.S`.
- Risks/study: only relevant where `PPC_FEATURE_CELL_BE` is exposed.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcpy-power10.S`
- Purpose/integration: LE/libc-only POWER10 `memcpy` variant.
- Symbols/config: compile-time guard `__LITTLE_ENDIAN__ && IS_IN(libc)`.
- Risks/study: absent in non-libc/static/BE builds by design.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcpy-power4.S`
- Purpose/integration: POWER4 `memcpy` wrapper.
- Symbols/config: exports `__memcpy_power4` from `power4/memcpy.S`.
- Risks/study: older fallback tier.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcpy-power6.S`
- Purpose/integration: POWER6 `memcpy` wrapper.
- Symbols/config: exports `__memcpy_power6`.
- Risks/study: selected on `ARCH_2_05`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcpy-power7.S`
- Purpose/integration: POWER7 Altivec `memcpy` wrapper.
- Symbols/config: exports `__memcpy_power7`.
- Risks/study: selected on `ARCH_2_06 + ALTIVEC`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcpy-power8-cached.S`
- Purpose/integration: hand-written POWER8 cached-memory `memcpy` (`__memcpy_power8_cached`) hot path.
- Symbols/config: TOC-less entry, vectorized 16/32/64/128-byte blocks, tail copy branches; chosen only when `use_cached_memopt`.
- Risks/study: assembly has suspicious typos in snippet (`addi r9,9,4`, `addi r4,4,4`, `stxvd2x ... ,9`), worth validating against upstream source; high risk if literal.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcpy-ppc64.S`
- Purpose/integration: baseline PPC64 `memcpy` object (`__memcpy_ppc`) via core asm include.
- Symbols/config: shared/libc guard remaps symbol and suppresses hidden builtin def.
- Risks/study: fallback for static/early-init and unsupported feature sets.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memcpy.c`
- Purpose/integration: shared-libc IFUNC resolver for `__libc_memcpy` then `strong_alias` to `memcpy`.
- Symbols/config: selection chain power10 -> power8_cached (with `use_cached_memopt`) -> power7 -> a2 -> power6 -> cell -> power4 -> ppc.
- Risks/study: explicitly avoids IFUNC in static binaries; cache-policy flag affects perf/behavior split.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memmove-power10.S`
- Purpose/integration: POWER10 `memmove` wrapper.
- Dependencies: includes LE power10 asm.
- Risks/study: runtime selector also requires `HAS_ISEL`; feature predicate mismatch would be dangerous.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memmove-power7.S`
- Purpose/integration: POWER7 `memmove` wrapper.
- Symbols/config: exports `__memmove_power7`.
- Risks/study: selected with `ARCH_2_06 + ALTIVEC`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memmove-ppc64.c`
- Purpose/integration: baseline `__memmove_ppc` using generic `string/memmove.c` with PPC wordcopy helpers.
- Symbols/config: remaps `_wordcopy_*` to `_ppc` versions; in SHARED mode forces `memcpy` to `__memcpy_ppc`.
- Risks/study: tight coupling with `wordcopy-ppc64.c` symbols and overlap semantics.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memmove.c`
- Purpose/integration: IFUNC for `memmove` in shared libc.
- Symbols/config: power10 (LE+ISEL+VSX) else power7 else ppc; `strong_alias`/hidden version for public symbol.
- Risks/study: no power8-specific variant; power7 must remain robust as generic accelerated path.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/mempcpy-power7.S`
- Purpose/integration: POWER7 `mempcpy` wrapper.
- Symbols/config: defines `MEMPCPY`, suppresses weak alias export conflicts.
- Risks/study: selected only for `ARCH_2_06 + ALTIVEC`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/mempcpy-ppc64.c`
- Purpose/integration: baseline PPC64 `mempcpy` delegated to PPC32 multiarch source.
- Dependencies: includes `powerpc32/power4/multiarch/mempcpy-ppc32.c`.
- Risks/study: cross-arch code sharing; assumptions in ppc32 file must hold for ppc64 ABI.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/mempcpy.c`
- Purpose/integration: IFUNC redirector for `__mempcpy`/`mempcpy`.
- Symbols/config: redirects both names to avoid inline clashes; selects power7 vs ppc.
- Risks/study: uses `NO_MEMPCPY_STPCPY_REDIRECT`; interaction with stpcpy paths is intentional.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memrchr-power7.S`
- Purpose/integration: POWER7 `memrchr` wrapper.
- Symbols/config: exports `__memrchr_power7`.
- Risks/study: standard thin shim.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memrchr-power8.S`
- Purpose/integration: POWER8 `memrchr` wrapper.
- Symbols/config: exports `__memrchr_power8`.
- Risks/study: selected with `ARCH_2_07 + ALTIVEC`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memrchr-ppc64.c`
- Purpose/integration: baseline `memrchr` from PPC32 shared source.
- Dependencies: includes `memrchr-ppc32.c`.
- Risks/study: shared implementation may hide ppc64-specific tuning opportunities.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memrchr.c`
- Purpose/integration: IFUNC for `memrchr`.
- Symbols/config: power8 -> power7 -> ppc selection; fallback to generic C when not libc.
- Risks/study: dispatch matches list in `ifunc-impl-list.c`; keep synchronized.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memset-power10.S`
- Purpose/integration: POWER10 LE `memset` wrapper.
- Dependencies: `le/power10/memset.S`.
- Risks/study: runtime selector further gates on cache line size 128.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memset-power4.S`
- Purpose/integration: POWER4 `memset` wrapper.
- Symbols/config: exports `__memset_power4`.
- Risks/study: selected only when cacheline size condition matches.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memset-power6.S`
- Purpose/integration: POWER6 `memset` wrapper.
- Symbols/config: exports `__memset_power6`.
- Risks/study: same 128-byte cacheline gating in selector.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memset-power7.S`
- Purpose/integration: POWER7 `memset` wrapper.
- Symbols/config: exports `__memset_power7`.
- Risks/study: requires ARCH_2_06 and cacheline 128 in resolver.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memset-power8.S`
- Purpose/integration: POWER8 `memset` wrapper.
- Symbols/config: exports `__memset_power8`.
- Risks/study: selected with `ARCH_2_07 + ALTIVEC + cacheline=128`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memset-ppc64.S`
- Purpose/integration: baseline PPC64 `memset` wrapper around core asm.
- Symbols/config: shared/libc mode remaps to `__memset_ppc`.
- Risks/study: fallback path for unsupported features or cacheline mismatch.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/memset.c`
- Purpose/integration: shared-libc IFUNC for `memset` with hidden/public alias wiring.
- Symbols/config: strict predicate includes `GLRO(dl_cache_line_size) == 128`; order power10->power8->power7->power6->power4->ppc.
- Risks/study: cacheline gate is correctness/perf sensitive; wrong loader value de-optimizes.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/rawmemchr-power10.S`
- Purpose/integration: POWER10 LE `rawmemchr` wrapper.
- Dependencies: includes `le/power10/rawmemchr.S`.
- Risks/study: selected only for ARCH_3_1+VSX.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/rawmemchr-power7.S`
- Purpose/integration: POWER7 `rawmemchr` wrapper.
- Symbols/config: defines `RAWMEMCHR`.
- Risks/study: baseline optimized variant before ppc fallback.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/rawmemchr-power9.S`
- Purpose/integration: POWER9 LE `rawmemchr` wrapper.
- Dependencies: includes `le/power9/rawmemchr.S`.
- Risks/study: selected with ARCH_3_00 + VSX in LE builds.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/rawmemchr-ppc64.c`
- Purpose/integration: baseline rawmemchr from PPC32 source.
- Dependencies: includes `rawmemchr-ppc32.c`.
- Risks/study: shared implementation path.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/rawmemchr.c`
- Purpose/integration: IFUNC redirect for `__rawmemchr` + weak alias `rawmemchr`.
- Symbols/config: LE: power10->power9; then power7->ppc.
- Risks/study: rawmemchr assumes match exists; resolver must not change semantics.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/rtld-memset.c`
- Purpose/integration: rtld-specific memset source reuse.
- Dependencies: includes `sysdeps/powerpc/powerpc64/rtld-memset.c`.
- Risks/study: dynamic loader uses non-IFUNC-safe implementation during early relocation.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/rtld-strchr.S`
- Purpose/integration: rtld strchr implementation include.
- Dependencies: pulls `powerpc64/strchr.S`.
- Risks/study: avoids multiarch dispatch in loader.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/rtld-strcspn.c`
- Purpose/integration: rtld uses generic `string/strcspn.c`.
- Dependencies: no IFUNC; plain C path.
- Risks/study: ensures loader independence from hwcap init.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/stpcpy-power7.c`
- Purpose/integration: C-composed POWER7 `stpcpy` variant.
- Symbols/config: binds `memcpy`/`strlen` to `__memcpy_power7`/`__strlen_power7`; suppresses aliases/hidden defs.
- Risks/study: relies on tuned dependencies for end-to-end benefit.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/stpcpy-power8.S`
- Purpose/integration: POWER8 assembly `stpcpy` wrapper.
- Symbols/config: `STPCPY __stpcpy_power8`.
- Risks/study: selected by `ARCH_2_07 + ALTIVEC`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/stpcpy-power9.S`
- Purpose/integration: LE POWER9 `stpcpy` wrapper.
- Dependencies: includes `le/power9/stpcpy.S`.
- Risks/study: selected by `ARCH_3_00 + VSX`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/stpcpy-ppc64.c`
- Purpose/integration: baseline PPC `stpcpy` C variant using `__memcpy_ppc` + `__strlen_ppc`.
- Symbols/config: disables weak alias/hide macros to keep variant-local symboling clean.
- Risks/study: correctness inherited from generic `string/stpcpy.c`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/stpcpy.c`
- Purpose/integration: IFUNC-hidden resolver for `__stpcpy`, weak alias to `stpcpy`.
- Symbols/config: LE power9 -> power8 -> power7 -> ppc.
- Risks/study: uses `NO_MEMPCPY_STPCPY_REDIRECT`; resolver only in shared libc.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/stpncpy-power7.S`
- Purpose/integration: POWER7 `stpncpy` asm variant.
- Symbols/config: `USE_AS_STPNCPY`; links to local `__memset_power7` for zero-padding.
- Risks/study: padding path depends on memset symbol locality in shared mode.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/stpncpy-power8.S`
- Purpose/integration: POWER8 `stpncpy` variant.
- Symbols/config: uses `MEMSET __memset_power8` and optional `MEMSET_is_local`.
- Risks/study: shared-mode local memset avoids PLT overhead/recursion issues.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/stpncpy-power9.S`
- Purpose/integration: LE POWER9 `stpncpy` variant.
- Symbols/config: still uses `__memset_power8` helper.
- Risks/study: helper choice is intentional; verify performance/correctness on POWER9.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/stpncpy-ppc64.c`
- Purpose/integration: default `__stpncpy_ppc` from generic C.
- Symbols/config: shared-mode hidden version macro maps to `__GI___stpncpy`.
- Risks/study: minimal wrapper; ABI aliasing is key.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/stpncpy.c`
- Purpose/integration: IFUNC redirect for `__stpncpy` and alias `stpncpy`.
- Symbols/config: LE power9 -> power8 -> power7 -> ppc.
- Risks/study: no `#else` fallback include here; relies on build context providing other definition paths.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcasecmp-power7.S`
- Purpose/integration: POWER7 `strcasecmp` asm wrapper.
- Symbols/config: sets `__strcasecmp` symbol; disables weak alias export.
- Risks/study: locale-insensitive ASCII case-folding logic is in included asm.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcasecmp-power8.S`
- Purpose/integration: POWER8 `strcasecmp` wrapper.
- Symbols/config: `__strcasecmp_power8` from `power8/strcasecmp.S`.
- Risks/study: selected with `ARCH_2_07 + ALTIVEC`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcasecmp-ppc64.c`
- Purpose/integration: baseline `__strcasecmp_ppc` built from generic `string/strcasecmp.c`.
- Symbols/config: `#define strcasecmp __strcasecmp_ppc`.
- Risks/study: fallback implementation for older CPUs.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcasecmp.c`
- Purpose/integration: IFUNC for `__libc_strcasecmp` / `strcasecmp`.
- Symbols/config: power8 -> power7 -> ppc based on hwcaps.
- Risks/study: unlike some files, not wrapped in `IS_IN(libc)` guard here; assumes this source is libc-only build input.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcasecmp_l-power7.S`
- Purpose/integration: POWER7 `strcasecmp_l` variant via reused `strcasecmp.S`.
- Symbols/config: `USE_IN_EXTENDED_LOCALE_MODEL`, `__STRCMP`/`STRCMP` remaps.
- Risks/study: locale model macro contract must match included asm expectations.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcasecmp_l.c`
- Purpose/integration: builds default and IFUNC-selected `strcasecmp_l`.
- Symbols/config: first includes generic `string/strcasecmp_l.c` with `strcasecmp_l` redefined to `__strcasecmp_l_ppc`, then IFUNC to power7.
- Risks/study: two-phase macro/include style is fragile; ordering matters.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcat-power10.c`
- Purpose/integration: LE POWER10 `strcat` variant implemented via generic C using tuned helpers.
- Symbols/config: `STRCAT __strcat_power10`, helper binding `strcpy->__strcpy_power9`, `strlen->__strlen_power10`.
- Risks/study: mixed-generation helper pairing is deliberate; validate no ABI mismatch.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcat-power7.c`
- Purpose/integration: POWER7 `strcat` C variant with tuned `strcpy/strlen`.
- Symbols/config: helper remaps to power7 symbols.
- Risks/study: performance depends on helper quality.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcat-power8.c`
- Purpose/integration: POWER8 `strcat` C variant.
- Symbols/config: helper remaps to `__strcpy_power8` + `__strlen_power8`.
- Risks/study: straightforward composition wrapper.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcat-ppc64.c`
- Purpose/integration: baseline `__strcat_ppc` from generic C with shared hidden-version aliasing.
- Symbols/config: `__hidden_ver1 (__strcat_ppc, __GI_strcat, ...)` when shared.
- Risks/study: symbol-version macro is ABI-critical.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcat.c`
- Purpose/integration: IFUNC redirect for `strcat`.
- Symbols/config: LE power10 -> power8 -> power7 -> ppc, requiring VSX for tuned paths.
- Risks/study: no non-libc fallback include in this file; build-system scoping is assumed.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strchr-power7.S`
- Purpose/integration: POWER7 `strchr` wrapper.
- Symbols/config: `STRCHR __strchr_power7`.
- Risks/study: thin arch shim.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strchr-power8.S`
- Purpose/integration: POWER8 `strchr` wrapper.
- Symbols/config: `STRCHR __strchr_power8`.
- Risks/study: selected with Altivec on ARCH_2_07.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strchr-ppc64.S`
- Purpose/integration: default asm `strchr` wrapper and shared alias to `__GI_strchr`.
- Symbols/config: SHARED block defines `.globl __GI_strchr; __GI_strchr = __strchr_ppc`.
- Risks/study: manual asm aliasing needs exact symbol names.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strchr.c`
- Purpose/integration: shared-libc IFUNC redirect for `strchr`; also aliases `index`.
- Symbols/config: power8 -> power7 -> ppc; uses `__NO_STRING_INLINES`.
- Risks/study: ifunc only for shared libc; static paths use non-multiarch definitions.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strchrnul-power7.S`
- Purpose/integration: POWER7 `strchrnul` wrapper.
- Symbols/config: `STRCHRNUL __strchrnul_power7`, suppresses weak alias.
- Risks/study: thin wrapper.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strchrnul-power8.S`
- Purpose/integration: POWER8 `strchrnul` wrapper.
- Symbols/config: `STRCHRNUL __strchrnul_power8`.
- Risks/study: selected by ARCH_2_07+ALTIVEC.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strchrnul-ppc64.c`
- Purpose/integration: baseline `__strchrnul_ppc` plus aliasing to `__strchrnul`.
- Symbols/config: libc-only build guard, weak alias and shared hidden version.
- Risks/study: alias layering is subtle (`__strchrnul` internal, `strchrnul` public).

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strchrnul.c`
- Purpose/integration: hidden IFUNC for `__strchrnul` and weak alias `strchrnul`.
- Symbols/config: power8 -> power7 -> ppc.
- Risks/study: must match ifunc implementation list and Makefile object set.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcmp-power10.S`
- Purpose/integration: LE/libc-only POWER10 `strcmp` wrapper.
- Symbols/config: compile guards prevent inclusion in unsupported builds.
- Risks/study: newest tier in resolver; guard mismatch would cause unresolved symbol.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcmp-power7.S`
- Purpose/integration: POWER7 `strcmp` wrapper.
- Symbols/config: exports `__strcmp_power7`.
- Risks/study: fallback accelerated path.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcmp-power8.S`
- Purpose/integration: libc-only POWER8 `strcmp` wrapper.
- Symbols/config: gated by `IS_IN(libc)`.
- Risks/study: absent outside libc object set by design.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcmp-power9.S`
- Purpose/integration: LE/libc-only POWER9 `strcmp` wrapper.
- Symbols/config: `STRCMP __strcmp_power9`.
- Risks/study: selected via `ARCH_3_00 + ALTIVEC`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcmp-ppc64.S`
- Purpose/integration: default `strcmp` asm wrapper with shared `__GI_strcmp` alias.
- Symbols/config: SHARED/libc conditional macro aliasing.
- Risks/study: core baseline implementation for all fallback paths.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcmp.c`
- Purpose/integration: shared-libc IFUNC redirect for `strcmp`.
- Symbols/config: LE power10 -> power9 -> power8 -> power7 -> ppc.
- Risks/study: power9 predicate uses ALTIVEC while power10 uses VSX; intentional but worth regression checking.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcpy-power7.c`
- Purpose/integration: POWER7 `strcpy` C variant using tuned `memcpy`/`strlen`.
- Symbols/config: `STRCPY __strcpy_power7`, helper remaps to power7 variants.
- Risks/study: composition-based optimization, no bespoke asm here.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcpy-power8.S`
- Purpose/integration: POWER8 `strcpy` asm wrapper.
- Symbols/config: `STRCPY __strcpy_power8`.
- Risks/study: selected on ARCH_2_07 + ALTIVEC.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcpy-power9.S`
- Purpose/integration: LE/libc-only POWER9 `strcpy` wrapper.
- Symbols/config: `STRCPY __strcpy_power9`.
- Risks/study: guarded build inclusion.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcpy-ppc64.c`
- Purpose/integration: baseline `__strcpy_ppc` from generic C with tuned ppc helpers in shared libc.
- Symbols/config: conditional helper remaps and hidden-version mapping to `__GI_strcpy`.
- Risks/study: in non-shared contexts includes generic source without those remaps.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcpy.c`
- Purpose/integration: IFUNC redirect for `strcpy`.
- Symbols/config: LE power9 -> power8 -> power7 -> ppc; predicates include VSX/ALTIVEC checks.
- Risks/study: resolver and helper implementations (`strcpy-power7.c`) are coupled to `strlen/memcpy` variants.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcspn-power8.S`
- Purpose/integration: POWER8 `strcspn` asm wrapper.
- Symbols/config: defines `STRSPN __strcspn_power8` (macro name reused by shared asm template).
- Risks/study: macro naming is non-obvious but likely expected by included asm.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcspn-ppc64.c`
- Purpose/integration: baseline `__strcspn_ppc` from generic C.
- Symbols/config: shared build disables `libc_hidden_def`.
- Risks/study: fallback correctness path.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strcspn.c`
- Purpose/integration: IFUNC for `__libc_strcspn` / `strcspn`.
- Symbols/config: power8 (requires VSX + ARCH_2_07) else ppc.
- Risks/study: unlike many others, only one optimized tier.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strlen-power10.S`
- Purpose/integration: POWER10 `strlen` wrapper (minimal file).
- Dependencies: includes LE power10 asm.
- Risks/study: no local guards; selector/build system must ensure safe inclusion.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strlen-power7.S`
- Purpose/integration: POWER7 `strlen` wrapper.
- Symbols/config: `STRLEN __strlen_power7`.
- Risks/study: standard shim.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strlen-power8.S`
- Purpose/integration: POWER8 `strlen` wrapper.
- Symbols/config: `STRLEN __strlen_power8`.
- Risks/study: selected via ARCH_2_07 + ALTIVEC.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strlen-power9.S`
- Purpose/integration: POWER9 LE `strlen` wrapper.
- Dependencies: includes `le/power9/strlen.S`.
- Risks/study: chosen on ARCH_3_00 + VSX in LE selector.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strlen-ppc64.S`
- Purpose/integration: default `strlen` wrapper (`__strlen_ppc` in shared libc).
- Symbols/config: hidden builtin macro suppressed for variant build.
- Risks/study: baseline fallback.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strlen.c`
- Purpose/integration: shared-libc IFUNC for `__libc_strlen` and alias to `strlen`.
- Symbols/config: LE power10 -> power9 -> power8 -> power7 -> ppc.
- Risks/study: declares power9/10 unconditionally; relies on object availability from Makefile guards.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncase-power8.S`
- Purpose/integration: POWER8 `strncasecmp` asm wrapper via `strncase.S`.
- Symbols/config: remaps `__strncasecmp`, suppresses weak alias.
- Risks/study: only optimized tier for this family here.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncase-ppc64.c`
- Purpose/integration: baseline `__strncasecmp_ppc` from generic C.
- Symbols/config: macro rename `strncasecmp`.
- Risks/study: fallback implementation.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncase.c`
- Purpose/integration: IFUNC for `__libc_strncasecmp` / `strncasecmp`.
- Symbols/config: selects power8 when ARCH_2_07 + ALTIVEC else ppc.
- Risks/study: simpler 2-tier dispatcher.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncat-power7.c`
- Purpose/integration: POWER7 `strncat` C variant using tuned `strlen/strnlen/memcpy`.
- Symbols/config: helper remaps to power7 symbols.
- Risks/study: composition path, no asm specialization.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncat-power8.c`
- Purpose/integration: POWER8 `strncat` variant.
- Symbols/config: uses `__strlen_power8`, `__strnlen_power8`, but `memcpy` helper bound to `__memcpy_power7`.
- Risks/study: cross-generation helper choice is notable; verify intended perf tradeoff.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncat-ppc64.c`
- Purpose/integration: baseline `__strncat_ppc` from generic C with hidden version in shared mode.
- Symbols/config: `__hidden_ver1(__strncat_ppc, __GI_strncat, ...)`.
- Risks/study: ABI visibility glue.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncat.c`
- Purpose/integration: IFUNC for `strncat` in libc.
- Symbols/config: power8 (ARCH_2_07+VSX) -> power7 (ARCH_2_06+VSX) -> ppc.
- Risks/study: no fallback include; assumes libc-only compile unit.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncmp-power10.S`
- Purpose/integration: LE/libc-only POWER10 `strncmp` wrapper.
- Symbols/config: `STRNCMP __strncmp_power10`.
- Risks/study: newest tier in resolver.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncmp-power8.S`
- Purpose/integration: libc-only POWER8 `strncmp` wrapper.
- Symbols/config: `STRNCMP __strncmp_power8`.
- Risks/study: selected as non-LE optimized fallback.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncmp-power9.S`
- Purpose/integration: LE/libc-only POWER9 `strncmp` wrapper.
- Symbols/config: `STRNCMP __strncmp_power9`.
- Risks/study: selected on ARCH_3_00 + ALTIVEC.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncmp-ppc64.c`
- Purpose/integration: baseline `__strncmp_ppc` via generic C.
- Symbols/config: shared/libc hidden alias to `__GI_strncmp`.
- Risks/study: very minimal wrapper; correctness from generic source.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncmp.c`
- Purpose/integration: shared-libc IFUNC redirect for `strncmp`.
- Symbols/config: LE power10 -> power9 -> power8 -> ppc.
- Risks/study: no POWER7 tier here (unlike `strcmp`), intentional asymmetry to track.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncpy-power7.S`
- Purpose/integration: POWER7 `strncpy` asm wrapper.
- Symbols/config: binds `MEMSET __memset_power7` for padding; `MEMSET_is_local` in shared mode.
- Risks/study: correctness includes zero-fill semantics.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncpy-power8.S`
- Purpose/integration: POWER8 `strncpy` wrapper.
- Symbols/config: uses `MEMSET __memset_power8`.
- Risks/study: comments explicitly note memset padding dependency.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncpy-power9.S`
- Purpose/integration: LE/libc-only POWER9 `strncpy` wrapper.
- Symbols/config: uses `MEMSET __memset_power8` helper.
- Risks/study: helper arch mismatch is deliberate; verify maintenance rationale.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncpy-ppc64.c`
- Purpose/integration: baseline `__strncpy_ppc` from generic C plus alias controls.
- Symbols/config: custom `weak_alias`, shared hidden version mapping to `__GI_strncpy`.
- Risks/study: alias macro correctness is ABI-sensitive.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strncpy.c`
- Purpose/integration: IFUNC redirect for `strncpy`.
- Symbols/config: LE power9 -> power8 -> power7 -> ppc.
- Risks/study: no generic non-libc include in this file; build scoping required.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strnlen-power7.S`
- Purpose/integration: POWER7 `strnlen` wrapper.
- Symbols/config: `STRNLEN __strnlen_power7`, suppresses weak alias.
- Risks/study: standard shim.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strnlen-power8.S`
- Purpose/integration: POWER8 `strnlen` wrapper.
- Symbols/config: sets internal name `__strnlen`.
- Risks/study: name remap differs from other files; check symbol expectations.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strnlen-ppc64.c`
- Purpose/integration: baseline strnlen via PPC32 shared source.
- Dependencies: includes `strnlen-ppc32.c`.
- Risks/study: cross-arch reuse.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strnlen.c`
- Purpose/integration: IFUNC redirect for internal `__strnlen` and alias `strnlen`.
- Symbols/config: power8 -> power7 -> ppc; includes generic fallback when not libc.
- Risks/study: dual redirect of `strnlen` and `__strnlen` avoids inline conflicts.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strrchr-power7.S`
- Purpose/integration: POWER7 `strrchr` wrapper.
- Symbols/config: `STRRCHR __strrchr_power7`.
- Risks/study: thin wrapper.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strrchr-power8.S`
- Purpose/integration: POWER8 `strrchr` wrapper.
- Symbols/config: `STRRCHR __strrchr_power8`.
- Risks/study: selected with ALTIVEC on ARCH_2_07.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strrchr-ppc64.c`
- Purpose/integration: baseline `__strrchr_ppc` from generic C.
- Symbols/config: disables weak alias; shared hidden alias to `__GI_strrchr`.
- Risks/study: symbol plumbing critical for ABI.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strrchr.c`
- Purpose/integration: IFUNC redirect for `strrchr` plus `rindex` alias.
- Symbols/config: power8 -> power7 -> ppc.
- Risks/study: libc-only compile path.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strspn-power8.S`
- Purpose/integration: POWER8 `strspn` asm wrapper.
- Symbols/config: `STRSPN __strspn_power8`.
- Risks/study: only optimized tier provided.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strspn-ppc64.c`
- Purpose/integration: baseline `__strspn_ppc` from generic C.
- Symbols/config: shared mode disables hidden def macro.
- Risks/study: fallback path.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/strspn.c`
- Purpose/integration: IFUNC for `__libc_strspn` / `strspn`.
- Symbols/config: power8 (ARCH_2_07 + VSX) else ppc; defines hidden builtin for public `strspn`.
- Risks/study: as with `strcspn`, predicate uses VSX not Altivec.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc64/multiarch/wordcopy-ppc64.c`
- Purpose/integration: provides PPC64 wordcopy helper symbols by reusing PPC32 multiarch implementation.
- Dependencies: includes `wordcopy-ppc32.c`; consumed by `memmove-ppc64.c`.
- Risks/study: helper ABI/signatures must remain aligned with memmove template expectations.

**Cross-file study notes**
- Core architecture: wrappers (`*-powerX.*` and `*-ppc64.*`) define symbols, while `*.c` selector files implement IFUNC policy.
- Recurrent constraints: many selectors are `SHARED && IS_IN(libc)` only, because static/early startup cannot rely on hwcap initialization.
- Primary risk cluster: predicate drift between `Makefile`, `ifunc-impl-list.c`, and each function’s resolver (especially LE-only POWER9/10, cacheline/ISEL gates, and helper cross-binding choices).

