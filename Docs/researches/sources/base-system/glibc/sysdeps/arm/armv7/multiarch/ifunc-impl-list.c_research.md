# Research: sources/base-system/glibc/sysdeps/arm/armv7/multiarch/ifunc-impl-list.c

Source group: `group-002655-d1cb45988b02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/Makefile`
- **Purpose:** Registers ARMv7 multiarch string routine objects for the `string` subdir build.
- **Important symbols/config:** `sysdep_routines += memcpy_neon memcpy_vfp memchr_neon memcpy_arm memchr_noneon`.
- **Dependencies:** glibc `Makerules`/`subdir` logic.
- **Integration role:** Ensures all runtime-selectable memcpy/memchr backends are compiled and linkable for IFUNC dispatch.
- **Risks/study notes:** Missing an implementation here silently removes it from dispatch candidates.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/aeabi_memcpy.c`
- **Purpose:** Intentionally empty override of generic ARM AEABI memcpy source.
- **Important symbols/config:** No code; comment points to assembly definitions in `memcpy.S` path family.
- **Dependencies:** Symbol provision comes from `memcpy_arm.S` aliases.
- **Integration role:** Prevents duplicate/competing AEABI memcpy definitions.
- **Risks/study notes:** Easy to misread as dead file; it is a build-order override hook.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/ifunc-impl-list.c`
- **Purpose:** Exposes available IFUNC implementations for `memcpy`/`memchr` on ARM.
- **Important symbols/config:** `__libc_ifunc_impl_list`, `IFUNC_IMPL`, `IFUNC_IMPL_ADD`, `GLRO(dl_hwcap)`, `HWCAP_ARM_NEON`, `HWCAP_ARM_VFP`, `__ARM_NEON__`, `__SOFTFP__`.
- **Dependencies:** `ldsodefs.h`, `sysdep.h`, `ifunc-impl-list.h`, runtime hwcap from dynamic loader.
- **Integration role:** Feeds glibc IFUNC introspection/selection tables with NEON/VFP/ARM variants.
- **Risks/study notes:** Compile-time NEON changes symbol mapping (`__memcpy_neon`/`__memchr_neon` aliases), so behavior differs between target builds.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/ifunc-memchr.h`
- **Purpose:** Shared resolver logic for memchr IFUNC.
- **Important symbols/config:** `OPTIMIZE(neon)`, `OPTIMIZE(noneon)`, `IFUNC_SELECTOR(int hwcap)`.
- **Dependencies:** Macros must be defined by includer (`REDIRECT_NAME`, `OPTIMIZE`, `HWCAP_ARM_NEON`).
- **Integration role:** Centralizes policy: NEON if available, else fallback.
- **Risks/study notes:** Header is macro-contract heavy; incorrect includer macro setup breaks symbol binding.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/ifunc-memcpy.h`
- **Purpose:** Shared resolver logic for memcpy IFUNC.
- **Important symbols/config:** `OPTIMIZE(neon|vfp|arm)`, `IFUNC_SELECTOR`, `__SOFTFP__` branch.
- **Dependencies:** hwcap bits and includer-provided resolver macros.
- **Integration role:** Chooses NEON first; on soft-float builds, gates VFP by runtime hwcap and can fall back to pure ARM.
- **Risks/study notes:** ABI-sensitive: soft-float path must avoid unconditional VFP usage.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/memchr.c`
- **Purpose:** Defines memchr IFUNC redirection glue in libc builds without compile-time NEON.
- **Important symbols/config:** `IS_IN(libc)`, `__ARM_NEON__`, `arm_libc_ifunc_redirected`, `arm_libc_ifunc_hidden_def`.
- **Dependencies:** `<arm-ifunc.h>`, `ifunc-memchr.h`, libc-only build context.
- **Integration role:** Binds public `memchr` to resolver-selected backend at runtime.
- **Risks/study notes:** Disabled entirely under `__ARM_NEON__` because NEON assembly can define `memchr` directly.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/memchr_neon.S`
- **Purpose:** High-performance NEON memchr implementation.
- **Important symbols/config:** 32-byte chunk scan, NEON compare (`vceq`), bit-syndrome reduction (`vpadd`), tail index via `rbit`+`clz`.
- **Dependencies:** ARMv7-A + NEON, `sysdep.h`, assembler/CFI support.
- **Integration role:** Serves as `memchr` directly on NEON builds or `__memchr_neon` as IFUNC target otherwise.
- **Risks/study notes:** Very performance-tuned and branch/flags-sensitive; alignment/head-tail masking logic is correctness-critical.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/memchr_noneon.S`
- **Purpose:** Non-NEON memchr backend wrapper.
- **Important symbols/config:** Renames symbol to `__memchr_noneon`, suppresses hidden-builtin macro, includes ARMv6T2 implementation.
- **Dependencies:** `sysdeps/arm/armv6t2/memchr.S`.
- **Integration role:** Provides safe fallback target for IFUNC resolver.
- **Risks/study notes:** Inherits behavior/perf limits of ARMv6T2 implementation.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/memcpy.c`
- **Purpose:** Defines memcpy IFUNC redirection glue for libc when not compiled as NEON-only.
- **Important symbols/config:** `__redirect_memcpy`, `arm_libc_ifunc_redirected`, `ifunc-memcpy.h`.
- **Dependencies:** `<arm-ifunc.h>`, libc build mode.
- **Integration role:** Connects exported `memcpy` to NEON/VFP/ARM runtime selection.
- **Risks/study notes:** File comment mentions `memchr_neon/memchr` (copy-paste typo); code path is memcpy-specific.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/memcpy_arm.S`
- **Purpose:** Builds ARM (non-VFP/NEON-clobbering) memcpy variant and AEABI entry points.
- **Important symbols/config:** `__memcpy_arm`, `strong_alias` to `__aeabi_memcpy{,4,8}`.
- **Dependencies:** `memcpy_impl.S`.
- **Integration role:** Guarantees AEABI memcpy symbols use register-safe ARM backend.
- **Risks/study notes:** ABI correctness depends on “no VFP/NEON clobber” guarantee staying true.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/memcpy_impl.S`
- **Purpose:** Core memcpy engine with compile-time modes: NEON, VFP, or ARM GP-register path.
- **Important symbols/config:** `MEMCPY_NEON`, `MEMCPY_VFP`, `USE_VFP`, `USE_NEON`, `FRAME_SIZE`, `prefetch_lines`, many dispatch macros for tail copies.
- **Dependencies:** `sysdep.h`, `arm-features.h`, ARM state (`.arm`), unaligned access assumptions.
- **Integration role:** Shared implementation included by multiple wrappers (`memcpy_neon.S`, `memcpy_vfp.S`, `memcpy_arm.S`, rtld copy).
- **Risks/study notes:** Complex control flow and macro expansion; high regression risk in alignment/tail/CFI handling. Test across size ranges, alignments, and soft/hard-float variants.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/memcpy_neon.S`
- **Purpose:** NEON wrapper around `memcpy_impl.S`.
- **Important symbols/config:** Defines `MEMCPY_NEON`; under non-`__ARM_NEON__`, symbol renamed to `__memcpy_neon`.
- **Dependencies:** `memcpy_impl.S`.
- **Integration role:** Provides NEON backend for IFUNC or direct exported `memcpy` on NEON builds.
- **Risks/study notes:** Build-mode-dependent exported symbol can confuse tracing/debug symbol lookup.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/memcpy_vfp.S`
- **Purpose:** VFP wrapper backend around shared memcpy core.
- **Important symbols/config:** `MEMCPY_VFP`, exported as `__memcpy_vfp` when not `__ARM_NEON__`; excluded on NEON builds.
- **Dependencies:** `memcpy_impl.S`.
- **Integration role:** Intermediate-performance backend between NEON and pure ARM.
- **Risks/study notes:** Unused in NEON compile mode by design; keep IFUNC tables consistent with this conditional availability.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/rtld-memchr.S`
- **Purpose:** Runtime loader (`rtld`) memchr implementation source selection.
- **Important symbols/config:** Direct include of ARMv6T2 memchr assembly.
- **Dependencies:** `sysdeps/arm/armv6t2/memchr.S`.
- **Integration role:** Gives rtld a simple, early-safe memchr (typically avoiding IFUNC/multiarch complexity during bootstrap).
- **Risks/study notes:** rtld and libc memchr may differ in optimization level/behavioral tuning.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/multiarch/rtld-memcpy.S`
- **Purpose:** Runtime loader memcpy implementation source.
- **Important symbols/config:** Includes `memcpy_impl.S` directly.
- **Dependencies:** Shared memcpy core.
- **Integration role:** Reuses optimized copy logic for loader context without IFUNC indirection.
- **Risks/study notes:** Any `memcpy_impl.S` change impacts both libc and rtld; bootstrap constraints make regressions high impact.

