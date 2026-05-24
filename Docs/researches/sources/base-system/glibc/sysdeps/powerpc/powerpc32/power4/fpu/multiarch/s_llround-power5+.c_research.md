# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/fpu/multiarch/s_llround-power5+.c

Source group: `group-002873-4d30384b9baa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/fpu/multiarch/Makefile`
- **Purpose/role:** Registers PowerPC32 multiarch math objects and per-CPU variants for libm when `subdir == math`.
- **Symbols/config/deps:** Populates `sysdep_routines`/`libm-sysdep_routines`; sets per-file `CFLAGS-*` (`-mcpu=power4/power5+/power6/power6x/power7`); adds `$(config-cflags-signaling-nans)` for `s_modf*-ppc32`.
- **Risks/study notes:** Build-time CPU flags must match runtime IFUNC expectations; signaling-NaN behavior for modf depends on that explicit flag.

### `.../s_ceil-power5+.c`
- **Purpose/role:** POWER5+ ceil variant wrapper.
- **Symbols/config/deps:** `#define __ceil __ceil_power5plus`; includes `sysdeps/powerpc/fpu/s_ceil.c`.
- **Risks/study notes:** Thin wrapper; correctness inherited from shared implementation.

### `.../s_ceil-ppc32.c`
- **Purpose/role:** Baseline PPC32 ceil variant wrapper.
- **Symbols/config/deps:** Renames to `__ceil_ppc32`; includes same shared ceil body.
- **Risks/study notes:** Must stay ABI-compatible with IFUNC resolver symbol names.

### `.../s_ceil.c`
- **Purpose/role:** IFUNC dispatcher for `ceil`.
- **Symbols/config/deps:** Uses `hwcap & PPC_FEATURE_POWER5_PLUS` from `init-arch.h`; selects `__ceil_power5plus` vs `__ceil_ppc32`; exports via `libm_alias_double`.
- **Risks/study notes:** Runtime dispatch correctness depends on HWCAP; `NO_MATH_REDIRECT` avoids macro redirection surprises.

### `.../s_ceilf-power5+.c`
- **Purpose/role:** POWER5+ ceilf variant wrapper.
- **Symbols/config/deps:** `__ceilf -> __ceilf_power5plus`; includes shared float ceil source.
- **Risks/study notes:** Wrapper-only file.

### `.../s_ceilf-ppc32.c`
- **Purpose/role:** Baseline PPC32 ceilf variant wrapper.
- **Symbols/config/deps:** `__ceilf -> __ceilf_ppc32`; includes shared source.
- **Risks/study notes:** Symbol naming must remain aligned with resolver.

### `.../s_ceilf.c`
- **Purpose/role:** IFUNC dispatcher for `ceilf`.
- **Symbols/config/deps:** Chooses POWER5+ vs PPC32 via `PPC_FEATURE_POWER5_PLUS`; float alias exported with `libm_alias_float`.
- **Risks/study notes:** Same dispatch risks as `s_ceil.c`; alias macro usage is subtle and worth checking when refactoring.

### `.../s_floor-power5+.c`
- **Purpose/role:** POWER5+ floor wrapper.
- **Symbols/config/deps:** `__floor -> __floor_power5plus`; includes `sysdeps/powerpc/fpu/s_floor.c`.
- **Risks/study notes:** No local logic.

### `.../s_floor-ppc32.c`
- **Purpose/role:** PPC32 floor wrapper.
- **Symbols/config/deps:** `__floor -> __floor_ppc32`; includes shared floor body.
- **Risks/study notes:** Resolver symbol contract is key.

### `.../s_floor.c`
- **Purpose/role:** IFUNC dispatch for `floor`.
- **Symbols/config/deps:** Dispatch bit `PPC_FEATURE_POWER5_PLUS`; exports `floor` via `libm_alias_double`.
- **Risks/study notes:** Dispatch/ABI sensitivity similar to ceil.

### `.../s_floorf-power5+.c`
- **Purpose/role:** POWER5+ floorf wrapper.
- **Symbols/config/deps:** `__floorf -> __floorf_power5plus`; includes shared float impl.
- **Risks/study notes:** Wrapper-only.

### `.../s_floorf-ppc32.c`
- **Purpose/role:** PPC32 floorf wrapper.
- **Symbols/config/deps:** `__floorf -> __floorf_ppc32`.
- **Risks/study notes:** Thin indirection layer.

### `.../s_floorf.c`
- **Purpose/role:** IFUNC dispatch for `floorf`.
- **Symbols/config/deps:** Uses `PPC_FEATURE_POWER5_PLUS`; exports via `libm_alias_float`.
- **Risks/study notes:** Same runtime-hwcap dependency; alias macro semantics are easy to misread.

### `.../s_llrint-power6.c`
- **Purpose/role:** POWER6 `llrint` variant wrapper.
- **Symbols/config/deps:** `__llrint -> __llrint_power6`; includes PPC32 llrint core.
- **Risks/study notes:** Must be compiled with `-mcpu=power6` (from Makefile) to realize intended codegen.

### `.../s_llrint-ppc32.c`
- **Purpose/role:** Baseline `llrint` variant wrapper.
- **Symbols/config/deps:** `__llrint -> __llrint_ppc32`.
- **Risks/study notes:** Baseline fallback path in resolver.

### `.../s_llrint.c`
- **Purpose/role:** IFUNC dispatch for `llrint`.
- **Symbols/config/deps:** Selects POWER6 when `PPC_FEATURE_ARCH_2_05`; exports `llrint` alias.
- **Risks/study notes:** CPU feature threshold is architecture-level (2.05), not “power6” string matching.

### `.../s_llrintf-power6.c`
- **Purpose/role:** POWER6 `llrintf` variant wrapper without re-exporting aliases.
- **Symbols/config/deps:** Temporarily redefines `libm_alias_float` to empty before including shared `s_llrintf.c`.
- **Risks/study notes:** Alias suppression is intentional to avoid duplicate symbols; fragile if include file alias patterns change.

### `.../s_llrintf-ppc32.c`
- **Purpose/role:** PPC32 `llrintf` wrapper with alias suppression.
- **Symbols/config/deps:** Same macro trick as POWER6 wrapper, symbol renamed to `__llrintf_ppc32`.
- **Risks/study notes:** Same duplicate-alias prevention risk profile.

### `.../s_llrintf.c`
- **Purpose/role:** IFUNC dispatch for `llrintf`.
- **Symbols/config/deps:** Uses `PPC_FEATURE_ARCH_2_05`; exports float alias.
- **Risks/study notes:** Consistency with wrapper-level alias suppression is important.

### `.../s_llround-power5+.c`
- **Purpose/role:** POWER5+ `llround` wrapper.
- **Symbols/config/deps:** `__llround -> __llround_power5plus`; includes shared PPC32 body.
- **Risks/study notes:** Depends on per-file `-mcpu=power5+`.

### `.../s_llround-power6.c`
- **Purpose/role:** POWER6 `llround` wrapper.
- **Symbols/config/deps:** `__llround -> __llround_power6`.
- **Risks/study notes:** Included core must remain macro-safe for multi-instantiation.

### `.../s_llround-ppc32.c`
- **Purpose/role:** Baseline `llround` wrapper.
- **Symbols/config/deps:** `__llround -> __llround_ppc32`.
- **Risks/study notes:** Default fallback target.

### `.../s_llround.c`
- **Purpose/role:** 3-way IFUNC dispatch for `llround`.
- **Symbols/config/deps:** Priority: `ARCH_2_05` -> power6, else `POWER5_PLUS` -> power5+, else ppc32.
- **Risks/study notes:** Branch ordering encodes performance policy; changing order can regress newer CPUs.

### `.../s_llroundf.c`
- **Purpose/role:** IFUNC for `llroundf`, reusing double implementations.
- **Symbols/config/deps:** Declares `__llroundf` type but binds to `__llround_*` implementations; explicit comment says safe.
- **Risks/study notes:** Cross-precision reuse is efficient but non-obvious; verify exception/rounding behavior remains conformant.

### `.../s_logb-power7.c`
- **Purpose/role:** POWER7 `logb` wrapper.
- **Symbols/config/deps:** `__logb -> __logb_power7`; includes PPC FPU-optimized source.
- **Risks/study notes:** Requires power7-targeted compilation.

### `.../s_logb-ppc32.c`
- **Purpose/role:** Baseline PPC32 `logb` implementation wrapper.
- **Symbols/config/deps:** Renames to `__logb_ppc32`; includes generic IEEE754 dbl-64 implementation.
- **Risks/study notes:** Comment says POWER7 version but file is fallback; minor doc inconsistency.

### `.../s_logb.c`
- **Purpose/role:** IFUNC dispatch for `logb`.
- **Symbols/config/deps:** Uses `PPC_FEATURE_ARCH_2_06` to choose POWER7 path.
- **Risks/study notes:** Architecture-bit gating is strict; wrong HWCAP parsing would silently choose slower path.

### `.../s_logbf-power7.c`
- **Purpose/role:** POWER7 `logbf` wrapper.
- **Symbols/config/deps:** `__logbf -> __logbf_power7`; includes PPC FPU source.
- **Risks/study notes:** Thin wrapper.

### `.../s_logbf-ppc32.c`
- **Purpose/role:** Baseline `logbf` wrapper using generic IEEE float impl.
- **Symbols/config/deps:** Suppresses `weak_alias` before include; renames to `__logbf_ppc32`.
- **Risks/study notes:** Alias suppression avoids symbol collisions in multiarch build.

### `.../s_logbf.c`
- **Purpose/role:** IFUNC dispatch for `logbf`.
- **Symbols/config/deps:** POWER7 selected on `ARCH_2_06`; float alias exported.
- **Risks/study notes:** Same dispatch and alias-macro subtlety as other `*f` dispatchers.

### `.../s_logbl-power7.c`
- **Purpose/role:** POWER7 `logbl` wrapper.
- **Symbols/config/deps:** `__logbl -> __logbl_power7`; includes PPC long-double FPU source.
- **Risks/study notes:** Dependent on IBM long-double model details in surrounding tree.

### `.../s_logbl-ppc32.c`
- **Purpose/role:** Baseline `logbl` wrapper.
- **Symbols/config/deps:** `__logbl -> __logbl_ppc32`; includes IEEE754 `ldbl-128ibm` implementation.
- **Risks/study notes:** ABI-sensitive to long-double format (IBM 128-bit).

### `.../s_logbl.c`
- **Purpose/role:** IFUNC dispatch for `logbl`.
- **Symbols/config/deps:** Selects POWER7 on `ARCH_2_06`; exports with `long_double_symbol`.
- **Risks/study notes:** Long-double symbol plumbing is more fragile than float/double alias helpers.

### `.../s_lrint-power6x.S`
- **Purpose/role:** POWER6x assembly `lrint` variant wrapper.
- **Symbols/config/deps:** Renames symbol to `__lrint_power6x`; disables alias/compat macros before including shared POWER6x asm.
- **Risks/study notes:** Macro suppression is required to prevent duplicate exported symbols from included asm unit.

### `.../s_lrint-ppc32.c`
- **Purpose/role:** Baseline C `lrint` wrapper.
- **Symbols/config/deps:** `__lrint -> __lrint_ppc32`; includes generic PPC32 C implementation.
- **Risks/study notes:** Fallback for CPUs lacking POWER6 extensions.

### `.../s_lrint.c`
- **Purpose/role:** IFUNC dispatch for `lrint`.
- **Symbols/config/deps:** Uses `PPC_FEATURE_POWER6_EXT`; exports with `libm_alias_double`.
- **Risks/study notes:** Distinguishes POWER6 extensions from ARCH_2_05 used by related functions.

### `.../s_lrintf.c`
- **Purpose/role:** IFUNC for `lrintf`, reusing double backends.
- **Symbols/config/deps:** Declares float signature, targets `__lrint_*` implementations.
- **Risks/study notes:** Type-punning via `__typeof` is deliberate; keep an eye on strict ABI expectations.

### `.../s_lround-power5+.c`
- **Purpose/role:** POWER5+ `lround` wrapper.
- **Symbols/config/deps:** `__lround -> __lround_power5plus`.
- **Risks/study notes:** Variant chosen only when POWER6_EXT absent.

### `.../s_lround-power6x.S`
- **Purpose/role:** POWER6x assembly `lround` variant wrapper.
- **Symbols/config/deps:** Similar alias/compat macro suppression as `s_lrint-power6x.S`; includes shared POWER6x asm.
- **Risks/study notes:** Assembly include contracts must stay stable.

### `.../s_lround-ppc32.c`
- **Purpose/role:** Baseline `lround` wrapper.
- **Symbols/config/deps:** `__lround -> __lround_ppc32`.
- **Risks/study notes:** Default branch in IFUNC chain.

### `.../s_lround.c`
- **Purpose/role:** 3-way IFUNC dispatch for `lround`.
- **Symbols/config/deps:** Priority: POWER6_EXT -> power6x; else POWER5_PLUS -> power5+; else ppc32.
- **Risks/study notes:** Mixed C+asm backend set; regression risk if feature bits or compile flags drift.

### `.../s_lroundf.c`
- **Purpose/role:** IFUNC for `lroundf`, reusing double `lround` variants.
- **Symbols/config/deps:** Declares `__lroundf` typed externs mapped to `__lround_*`.
- **Risks/study notes:** Same cross-precision reuse caveat as `llroundf`.

### `.../s_modf-power5+.c`
- **Purpose/role:** POWER5+ `modf` wrapper using generic dbl-64 body.
- **Symbols/config/deps:** `__modf -> __modf_power5plus`; includes IEEE754 dbl-64 `s_modf.c`.
- **Risks/study notes:** Unlike ceil/floor, optimization comes from compile flags/CPU scheduling, not alternate algorithm source.

### `.../s_modf-ppc32.c`
- **Purpose/role:** Baseline `modf` wrapper.
- **Symbols/config/deps:** Includes `math_ldbl_opt.h`; maps to `__modf_ppc32`; generic dbl-64 core.
- **Risks/study notes:** Built with signaling-NaN flags per Makefile to preserve sNaN semantics.

### `.../s_modf.c`
- **Purpose/role:** IFUNC dispatch for `modf` plus legacy symbol compatibility.
- **Symbols/config/deps:** Selects POWER5+ via `PPC_FEATURE_POWER5_PLUS`; `libm_alias_double`; optional `compat_symbol(... modfl, GLIBC_2_0)` under `LONG_DOUBLE_COMPAT`.
- **Risks/study notes:** Backward-compat symbol versioning is critical for old binaries.

### `.../s_modff-power5+.c`
- **Purpose/role:** POWER5+ `modff` wrapper.
- **Symbols/config/deps:** `__modff -> __modff_power5plus`; includes IEEE float core.
- **Risks/study notes:** Thin variant wrapper.

### `.../s_modff-ppc32.c`
- **Purpose/role:** Baseline `modff` wrapper.
- **Symbols/config/deps:** Suppresses `weak_alias`; `__modff -> __modff_ppc32`; includes generic float core.
- **Risks/study notes:** Alias suppression prevents duplicate aliases in multiarch link.

### `.../s_modff.c`
- **Purpose/role:** IFUNC dispatch for `modff`.
- **Symbols/config/deps:** POWER5+ gating; exports float alias.
- **Risks/study notes:** Ensure consistency with Makefile signaling-NaN handling for ppc32 path.

### `.../s_round-power5+.c`
- **Purpose/role:** POWER5+ `round` wrapper.
- **Symbols/config/deps:** `__round -> __round_power5plus`; includes PPC FPU round source.
- **Risks/study notes:** Wrapper-only.

### `.../s_round-ppc32.c`
- **Purpose/role:** Baseline `round` wrapper.
- **Symbols/config/deps:** `__round -> __round_ppc32`.
- **Risks/study notes:** Fallback target.

### `.../s_round.c`
- **Purpose/role:** IFUNC dispatch for `round`.
- **Symbols/config/deps:** `NO_MATH_REDIRECT`; POWER5+ feature check; double alias export.
- **Risks/study notes:** Similar dispatch pattern to ceil/floor/trunc family.

### `.../s_roundf-power5+.c`
- **Purpose/role:** POWER5+ `roundf` wrapper.
- **Symbols/config/deps:** `__roundf -> __roundf_power5plus`.
- **Risks/study notes:** Thin indirection.

### `.../s_roundf-ppc32.c`
- **Purpose/role:** PPC32 `roundf` wrapper.
- **Symbols/config/deps:** `__roundf -> __roundf_ppc32`.
- **Risks/study notes:** Symbol name contract with IFUNC resolver.

### `.../s_roundf.c`
- **Purpose/role:** IFUNC dispatch for `roundf`.
- **Symbols/config/deps:** Uses `PPC_FEATURE_POWER5_PLUS`; exports with `libm_alias_float`.
- **Risks/study notes:** Float alias macro semantics are subtle but standard in glibc.

### `.../s_trunc-power5+.c`
- **Purpose/role:** POWER5+ `trunc` wrapper.
- **Symbols/config/deps:** `__trunc -> __trunc_power5plus`; includes PPC trunc implementation.
- **Risks/study notes:** Wrapper-only file.

### `.../s_trunc-ppc32.c`
- **Purpose/role:** Baseline `trunc` wrapper.
- **Symbols/config/deps:** `__trunc -> __trunc_ppc32`.
- **Risks/study notes:** Fallback backend binding.

### `.../s_trunc.c`
- **Purpose/role:** IFUNC dispatch for `trunc`.
- **Symbols/config/deps:** `NO_MATH_REDIRECT`; dispatch on POWER5+; `libm_alias_double`.
- **Risks/study notes:** Same HWCAP/ABI concerns as other double dispatchers.

### `.../s_truncf-power5+.c`
- **Purpose/role:** POWER5+ `truncf` wrapper.
- **Symbols/config/deps:** `__truncf -> __truncf_power5plus`.
- **Risks/study notes:** Thin wrapper.

### `.../s_truncf-ppc32.c`
- **Purpose/role:** Baseline `truncf` wrapper.
- **Symbols/config/deps:** `__truncf -> __truncf_ppc32`.
- **Risks/study notes:** No local behavior.

### `.../s_truncf.c`
- **Purpose/role:** IFUNC dispatch for `truncf`.
- **Symbols/config/deps:** POWER5+ check; float alias export.
- **Risks/study notes:** Final part of the ceil/floor/round/trunc multiarch family; study together with Makefile CPU flags and `init-arch.h` HWCAP definitions.

