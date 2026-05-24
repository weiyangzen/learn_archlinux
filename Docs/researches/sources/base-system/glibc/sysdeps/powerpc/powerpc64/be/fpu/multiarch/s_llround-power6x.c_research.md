# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/fpu/multiarch/s_llround-power6x.c

Source group: `group-002904-95daa1ce0e46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/fpu/multiarch/Implies`
- Purpose: declares that this BE ppc64 FPU multiarch layer implies `powerpc/powerpc64/fpu/multiarch`, so it inherits common ppc64 multiarch machinery.
- Integration/risk: dependency-order control only; if this implied path changes, IFUNC build/link expectations here can silently break.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/be/fpu/multiarch/Makefile`
- Purpose: registers math multiarch objects for libc/libm, including shared `modf/modff` objects needed by `printf`.
- Key config: `sysdep_calls`, `sysdep_routines`, `libm-sysdep_routines`; per-file `CFLAGS-*` set `-mcpu=` tuning (`power5+`, `power6x`, `power7`, `power8`), plus `$(config-cflags-signaling-nans)` for ppc64 `modf/modff`.
- Integration: drives which variant objects exist for IFUNC resolvers in companion `.c` files.
- Risks/study notes: object-list drift vs resolver externs is high-risk; signaling-NaN behavior depends on build flags and is explicitly guarded here.

### FILE: `.../s_ceil-power5+.c`
- Purpose: builds POWER5+ implementation symbol by macro-renaming `__ceil` to `__ceil_power5plus`.
- Dependencies/integration: includes shared algorithm from `sysdeps/powerpc/fpu/s_ceil.c`; selected by IFUNC in `s_ceil.c`.
- Risk: wrapper-only file; correctness entirely tied to included upstream implementation.

### FILE: `.../s_ceil-ppc64.c`
- Purpose: builds baseline ppc64 variant `__ceil_ppc64`.
- Integration: same include-based reuse pattern; IFUNC fallback target.
- Risk: minimal local logic; ABI/symbol naming must stay aligned with resolver externs.

### FILE: `.../s_ceil.c`
- Purpose: IFUNC dispatcher for `__ceil` on ppc64.
- Key symbols/config: `libc_ifunc(__ceil, hwcap & PPC_FEATURE_POWER5_PLUS ? __ceil_power5plus : __ceil_ppc64)`, `libm_alias_double(__ceil, ceil)`.
- Dependencies: `init-arch.h` for `hwcap`, alias macros from `libm-alias-double.h`.
- Risks/study notes: runtime dispatch correctness depends on hwcap bits; alias macro behavior is central to exported symbol wiring.

### FILE: `.../s_ceilf-power5+.c`
- Purpose: builds POWER5+ float variant `__ceilf_power5plus` via include wrapper.
- Integration: selected by `s_ceilf.c` IFUNC.
- Risk: symbol-name coupling with resolver.

### FILE: `.../s_ceilf-ppc64.c`
- Purpose: builds baseline float variant `__ceilf_ppc64`.
- Integration: IFUNC fallback implementation.
- Risk: wrapper-only.

### FILE: `.../s_ceilf.c`
- Purpose: IFUNC dispatcher for `__ceilf`.
- Key symbols: dispatch on `PPC_FEATURE_POWER5_PLUS`; `libm_alias_float(__ceil, ceil)` (glibc float alias macro uses base-name pattern).
- Dependencies: `init-arch.h`, `libm-alias-float.h`.
- Risks/study notes: alias macro naming is non-obvious and worth cross-checking when auditing symbol exports.

### FILE: `.../s_floor-power5+.c`
- Purpose: emits `__floor_power5plus` from shared ppc floor code.
- Integration: optimized branch target for IFUNC.
- Risk: wrapper only.

### FILE: `.../s_floor-ppc64.c`
- Purpose: emits baseline `__floor_ppc64`.
- Integration: fallback in IFUNC.
- Risk: wrapper only.

### FILE: `.../s_floor.c`
- Purpose: IFUNC resolver for `__floor`.
- Key symbols: runtime select POWER5+ vs ppc64; exports via `libm_alias_double`.
- Dependencies: `math_ldbl_opt.h`, `shlib-compat.h`, `init-arch.h`.
- Risks/study notes: long-double/shlib headers imply ABI-compat sensitivity even if logic is simple.

### FILE: `.../s_floorf-power5+.c`
- Purpose: builds `__floorf_power5plus`.
- Integration: IFUNC fast path.
- Risk: wrapper only.

### FILE: `.../s_floorf-ppc64.c`
- Purpose: builds `__floorf_ppc64`.
- Integration: IFUNC fallback.
- Risk: wrapper only.

### FILE: `.../s_floorf.c`
- Purpose: IFUNC resolver for `__floorf`.
- Key symbols: POWER5+ dispatch; float alias export.
- Dependencies: `math_ldbl_opt.h`, `shlib-compat.h`, `init-arch.h`, `libm-alias-float.h`.
- Risks/study notes: same base-name float alias pattern; easy to misread as typo during reviews.

### FILE: `.../s_llrint-power6x.c`
- Purpose: builds `__llrint_power6x`.
- Integration: mid-tier CPU target selected in `s_llrint.c`.
- Risk: wrapper only.

### FILE: `.../s_llrint-power8.c`
- Purpose: builds `__llrint_power8`.
- Integration: highest-priority target for ARCH_2_07 hardware.
- Risk: wrapper only.

### FILE: `.../s_llrint-ppc64.c`
- Purpose: builds baseline `__llrint_ppc64`.
- Integration: IFUNC fallback.
- Risk: wrapper only.

### FILE: `.../s_llrint.c`
- Purpose: IFUNC resolver for `llrint` family plus `lrint` aliasing on ppc64.
- Key symbols/config: dispatch priority `PPC_FEATURE2_ARCH_2_07` > `PPC_FEATURE_POWER6_EXT` > baseline; `strong_alias(__llrint, __lrint)` because `long == long long` on ppc64.
- Dependencies: `init-arch.h`, shlib/alias headers; temporary macro renames avoid type-mismatch warnings.
- Risks/study notes: tightly ABI-coupled; any incorrect aliasing affects both `llrint` and `lrint`.

### FILE: `.../s_llrintf.c`
- Purpose: float-entry IFUNC for `llrintf`/`lrintf`, reusing double implementations due ppc64 ABI register behavior.
- Key symbols: extern targets intentionally reference `__llrint_*` (not separate `__llrintf_*` implementations); `strong_alias(__llrintf, __lrintf)`.
- Dependencies: `init-arch.h`, `libm-alias-float.h`.
- Risks/study notes: ABI assumption is explicit in comment; portability to non-ppc64 ABIs would not hold.

### FILE: `.../s_llround-power5+.c`
- Purpose: builds `__llround_power5plus`.
- Integration: one IFUNC target in `s_llround.c`.
- Risk: wrapper only.

### FILE: `.../s_llround-power6x.c`
- Purpose: builds `__llround_power6x`.
- Integration: IFUNC target.
- Risk: wrapper only.

### FILE: `.../s_llround-power8.c`
- Purpose: builds `__llround_power8`.
- Integration: top IFUNC target.
- Risk: wrapper only.

### FILE: `.../s_llround-ppc64.c`
- Purpose: builds baseline `__llround_ppc64`.
- Integration: IFUNC fallback.
- Risk: wrapper only.

### FILE: `.../s_llround.c`
- Purpose: IFUNC resolver for `llround` plus `lround` alias on ppc64.
- Key symbols/config: four-level dispatch (`power8` > `power6x` > `power5+` > baseline); `strong_alias(__llround, __lround)`.
- Dependencies: `init-arch.h`, shlib/alias headers; temporary hidden-name macros around include.
- Risks/study notes: dispatch table must match objects listed in Makefile; aliasing couples two APIs to one backend.

### FILE: `.../s_llroundf-ppc64.c`
- Purpose: builds baseline `__llroundf_ppc64`.
- Integration: fallback for `s_llroundf.c` resolver.
- Risk: wrapper only.

### FILE: `.../s_llroundf.c`
- Purpose: float-entry IFUNC for `llroundf`/`lroundf`, reusing double backends for power6x/power8.
- Key symbols: dispatch to `__llround_power8`, `__llround_power6x`, else `__llroundf_ppc64`; strong alias to `__lroundf`.
- Dependencies: `init-arch.h`, `libm-alias-float.h`.
- Risks/study notes: mixed use of `__llround*` and `__llroundf*` symbols is intentional but easy to mis-maintain.

### FILE: `.../s_logb-power7.c`
- Purpose: builds optimized `__logb_power7`.
- Integration: selected when `PPC_FEATURE_ARCH_2_06` is present.
- Risk: wrapper only.

### FILE: `.../s_logb-ppc64.c`
- Purpose: baseline `__logb_ppc64` from generic dbl-64 implementation.
- Dependencies: `sysdeps/ieee754/dbl-64/s_logb.c`.
- Risks/study notes: comment says “PowerPC32/POWER7 version” but file path is ppc64; likely stale comment, not logic.

### FILE: `.../s_logb.c`
- Purpose: IFUNC resolver for double `logb`.
- Key symbols: chooses POWER7 (`ARCH_2_06`) vs baseline; exports via `libm_alias_double`.
- Dependencies: `init-arch.h`, compatibility headers.
- Risks/study notes: relies on accurate `ARCH_2_06` feature detection.

### FILE: `.../s_logbf-power7.c`
- Purpose: builds optimized float `__logbf_power7`.
- Integration: IFUNC high-performance target.
- Risk: wrapper only.

### FILE: `.../s_logbf-ppc64.c`
- Purpose: baseline float `__logbf_ppc64` via generic flt-32 source.
- Key config: suppresses `weak_alias` before include to avoid unintended alias emission in this multiarch context.
- Integration: IFUNC fallback.
- Risks/study notes: macro suppression is subtle; removing it can create duplicate/incorrect symbol bindings.

### FILE: `.../s_logbf.c`
- Purpose: IFUNC resolver for `logbf`.
- Key symbols: POWER7 dispatch; float alias export with base-name macro pattern.
- Dependencies: `init-arch.h`, `libm-alias-float.h`, compat headers.
- Risks/study notes: same alias-macro readability hazard as other float dispatchers.

### FILE: `.../s_logbl-power7.c`
- Purpose: builds optimized long-double `__logbl_power7`.
- Integration: high-end IFUNC branch.
- Risk: wrapper only.

### FILE: `.../s_logbl-ppc64.c`
- Purpose: baseline long-double `__logbl_ppc64` from `ldbl-128ibm` backend.
- Dependencies: IBM 128-bit long-double implementation path.
- Risks/study notes: strongly tied to ppc64 long-double format choice; format migrations are high-impact.

### FILE: `.../s_logbl.c`
- Purpose: IFUNC resolver for `__logbl` and long-double symbol export.
- Key symbols: dispatch on `PPC_FEATURE_ARCH_2_06`; uses `long_double_symbol(libm, __logbl, logbl)` instead of `libm_alias_*`.
- Dependencies: `init-arch.h`, shlib/long-double compat headers.
- Risks/study notes: long-double symbol versioning/ABI is delicate; this file is central to that wiring.

### FILE: `.../s_lrint.c`
- Purpose: stub marker indicating `__lrint` implementation is provided by `s_llrint.c`.
- Integration: avoids duplicate logic/object.
- Risk: easy to overlook during file-based audits.

### FILE: `.../s_lround.c`
- Purpose: stub marker indicating `__lround` lives in `s_llround.c`.
- Integration: same consolidation pattern as `s_lrint.c`.
- Risk: reviewers may expect code here and miss aliasing in `s_llround.c`.

### FILE: `.../s_modf-power5+.c`
- Purpose: builds POWER5+ `__modf_power5plus` from generic dbl-64 implementation.
- Integration: optimized branch for IFUNC.
- Risk: wrapper only.

### FILE: `.../s_modf-ppc64.c`
- Purpose: baseline `__modf_ppc64`.
- Dependencies: includes `math_ldbl_opt.h` plus dbl-64 backend include.
- Integration: IFUNC fallback.
- Risks/study notes: Makefile adds signaling-NaN flags for this source; behavior is build-flag sensitive.

### FILE: `.../s_modf.c`
- Purpose: IFUNC resolver/export for `modf` with compatibility mapping to `modfl` under `LONG_DOUBLE_COMPAT`.
- Key symbols: POWER5+ dispatch, `libm_alias_double(__modf, modf)`, optional `compat_symbol` for GLIBC_2_0.
- Dependencies: `init-arch.h`, shlib compat headers.
- Risks/study notes: combines runtime dispatch and symbol-version compatibility, so regressions can be ABI-visible.

### FILE: `.../s_modff-power5+.c`
- Purpose: builds POWER5+ `__modff_power5plus`.
- Integration: IFUNC target.
- Risk: wrapper only.

### FILE: `.../s_modff-ppc64.c`
- Purpose: baseline float `__modff_ppc64`.
- Key config: disables `weak_alias` macro before including generic flt-32 source.
- Integration: IFUNC fallback.
- Risks/study notes: same alias-suppression subtlety as `s_logbf-ppc64.c`.

### FILE: `.../s_modff.c`
- Purpose: IFUNC resolver for float `modff`.
- Key symbols: dispatch on POWER5+; exports via `libm_alias_float(__modf, modf)` base-name style.
- Dependencies: `init-arch.h`, `libm-alias-float.h`.
- Risks/study notes: alias macro pattern can look inconsistent unless familiar with glibc conventions.

### FILE: `.../s_round-power5+.c`
- Purpose: builds optimized `__round_power5plus`.
- Integration: IFUNC fast path.
- Risk: wrapper only.

### FILE: `.../s_round-ppc64.c`
- Purpose: builds baseline `__round_ppc64`.
- Integration: IFUNC fallback.
- Risk: wrapper only.

### FILE: `.../s_round.c`
- Purpose: IFUNC resolver for double `round`.
- Key symbols: POWER5+ dispatch, `libm_alias_double`.
- Dependencies: `NO_MATH_REDIRECT`, compat headers, `init-arch.h`.
- Risks/study notes: math-redirect control indicates symbol-resolution sensitivity in this build context.

### FILE: `.../s_roundf-power5+.c`
- Purpose: builds `__roundf_power5plus`.
- Integration: IFUNC target.
- Risk: wrapper only.

### FILE: `.../s_roundf-ppc64.c`
- Purpose: builds baseline `__roundf_ppc64`.
- Integration: IFUNC fallback.
- Risk: wrapper only.

### FILE: `.../s_roundf.c`
- Purpose: IFUNC resolver for float `roundf`.
- Key symbols: POWER5+ dispatch and float alias export.
- Dependencies: `NO_MATH_REDIRECT`, `init-arch.h`, `libm-alias-float.h`.
- Risks/study notes: same alias-macro naming pattern as other float files.

### FILE: `.../s_trunc-power5+.c`
- Purpose: builds optimized `__trunc_power5plus`.
- Integration: IFUNC fast path.
- Risk: wrapper only.

### FILE: `.../s_trunc-ppc64.c`
- Purpose: builds baseline `__trunc_ppc64`.
- Integration: IFUNC fallback.
- Risk: wrapper only.

### FILE: `.../s_trunc.c`
- Purpose: IFUNC resolver for double `trunc`.
- Key symbols: POWER5+ dispatch and `libm_alias_double`.
- Dependencies: `NO_MATH_REDIRECT`, compatibility headers, `init-arch.h`.
- Risks/study notes: ABI wiring is straightforward but tightly coupled to Makefile object presence.

### FILE: `.../s_truncf-power5+.c`
- Purpose: builds `__truncf_power5plus`.
- Integration: IFUNC target.
- Risk: wrapper only.

### FILE: `.../s_truncf-ppc64.c`
- Purpose: builds baseline `__truncf_ppc64`.
- Integration: IFUNC fallback.
- Risk: wrapper only.

### FILE: `.../s_truncf.c`
- Purpose: IFUNC resolver for float `truncf`.
- Key symbols: POWER5+ dispatch and float alias export.
- Dependencies: `NO_MATH_REDIRECT`, `init-arch.h`, `libm-alias-float.h`.
- Risks/study notes: same base-name float alias convention; maintainers should verify generated symbol names, not just macro arguments.

