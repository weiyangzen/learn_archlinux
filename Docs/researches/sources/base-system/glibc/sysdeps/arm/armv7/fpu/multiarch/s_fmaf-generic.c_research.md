# Research: sources/base-system/glibc/sysdeps/arm/armv7/fpu/multiarch/s_fmaf-generic.c

Source group: `group-002654-0e44c92ecfef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/fpu/multiarch/Makefile`
- **Purpose:** Registers ARMv7 libm `fma`/`fmaf` multiarch objects when building the `math` subdir.
- **Important symbols/config:** `libm-sysdep_routines += s_fma-generic s_fma-vpfv4 s_fmaf-generic s_fmaf-vpfv4`; per-file flags `CFLAGS-*-vpfv4.c = -mfpu=vfpv4`.
- **Dependencies:** glibc make fragment conventions (`subdir`, `libm-sysdep_routines`, per-object `CFLAGS-*` overrides).
- **Integration role:** Ensures both generic and VFPv4-specialized variants are built so IFUNC resolvers can choose at runtime.
- **Risks:** If `-mfpu=vfpv4` is missing/misapplied, optimized objects may fail to compile or lose hardware-instruction benefit.
- **Study notes:** This file is the build-time half of dispatch; runtime half is in `s_fma.c`/`s_fmaf.c`.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/fpu/multiarch/s_fma-generic.c`
- **Purpose:** Instantiates a generic double-precision `fma` implementation symbol as `__fma_generic`.
- **Important symbols/config:** `#define __fma __fma_generic`; disables alias emission by redefining `libm_alias_double(a,b)` to empty.
- **Dependencies:** Shared implementation include `sysdeps/ieee754/dbl-64/s_fma.c`; alias macro header `libm-alias-double.h`.
- **Integration role:** Produces one concrete backend target for IFUNC selection.
- **Risks:** Macro-based include pattern is fragile; wrong macro state can accidentally emit aliases or wrong symbol names.
- **Study notes:** Common glibc template-instantiation style: reuse one core file with per-translation-unit symbol remapping.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/fpu/multiarch/s_fma-vpfv4.c`
- **Purpose:** Instantiates VFPv4-targeted double `fma` backend symbol `__fma_vpfv4`.
- **Important symbols/config:** `#define __fma __fma_vpfv4`; alias suppression identical to generic file.
- **Dependencies:** Same shared `s_fma.c` core and alias header; compile flags from Makefile provide `-mfpu=vfpv4`.
- **Integration role:** Hardware-optimized backend selected when CPU advertises VFPv4.
- **Risks:** Depends on correct build flags; without them this may not actually use intended instruction set.
- **Study notes:** Diff vs generic TU is only symbol binding + compile flags, not algorithm source.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/fpu/multiarch/s_fma.c`
- **Purpose:** Defines IFUNC resolver/front symbol for double `fma`, dispatching between generic and VFPv4 implementations.
- **Important symbols/config:** `arm_libm_ifunc(__fma, hwcap & HWCAP_ARM_VFPv4 ? __fma_vpfv4 : __fma_generic)`; alias exports via `libm_alias_double` and `libm_alias_double_narrow`.
- **Dependencies:** `arm-ifunc.h`, `math.h`, alias headers, hidden symbol declarations for `__fma_vpfv4`/`__fma_generic`.
- **Integration role:** Runtime CPU-capability gate connecting public `fma` symbol to best backend.
- **Risks:** IFUNC/hwcap paths are architecture- and loader-sensitive; wrong hwcap logic would route all calls to suboptimal path.
- **Study notes:** `NO_MATH_REDIRECT` and temporary macro hiding around `math.h` prevent symbol/redirection conflicts during resolver definition.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/fpu/multiarch/s_fmaf-generic.c`
- **Purpose:** Instantiates generic single-precision `fmaf` backend as `__fmaf_generic`.
- **Important symbols/config:** `#define __fmaf __fmaf_generic`; suppresses `libm_alias_float`.
- **Dependencies:** Includes `sysdeps/ieee754/dbl-64/s_fmaf.c` and `libm-alias-float.h`.
- **Integration role:** Generic fallback target for `fmaf` IFUNC dispatch.
- **Risks:** Shared-source include from `dbl-64` path for float entrypoints can be non-obvious; macro contract must stay exact.
- **Study notes:** Same instantiation pattern as double variant.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/fpu/multiarch/s_fmaf-vpfv4.c`
- **Purpose:** Instantiates VFPv4 single-precision backend as `__fmaf_vpfv4`.
- **Important symbols/config:** `#define __fmaf __fmaf_vpfv4`; alias suppression.
- **Dependencies:** Same `s_fmaf.c` shared source and float alias header; VFPv4 codegen flag supplied in Makefile.
- **Integration role:** Optimized backend for CPUs with VFPv4 capability.
- **Risks:** Same macro/flag fragility as other generated translation units.
- **Study notes:** Designed for symmetry with generic TU so resolver logic can switch cleanly.

### FILE: `sources/base-system/glibc/sysdeps/arm/armv7/fpu/multiarch/s_fmaf.c`
- **Purpose:** IFUNC resolver/front symbol for `fmaf` selecting `__fmaf_vpfv4` vs `__fmaf_generic` based on `HWCAP_ARM_VFPv4`.
- **Important symbols/config:** `arm_libm_ifunc(__fmaf, hwcap & HWCAP_ARM_VFPv4 ? __fmaf_vpfv4 : __fmaf_generic)`.
- **Dependencies:** `arm-ifunc.h`, `math.h`, `libm-alias-float.h`, hidden backend declarations.
- **Integration role:** Runtime dispatch entry for public float FMA API.
- **Risks:** Final alias line is suspicious: `libm_alias_float (__fma, fma)` references `__fma`/`fma` rather than expected `__fmaf`/`fmaf`; this may be a transcription issue or a real defect worth immediate verification.
- **Study notes:** Verify against upstream glibc and local build logs; this line is the highest-priority audit point in this group.

