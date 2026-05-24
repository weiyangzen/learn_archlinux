# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/float128-ifunc-redirect-macros.h

Source group: `group-002951-b2cebcc29327`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/Implies](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/Implies)
- Purpose: Declares sysdeps inheritance from `powerpc/powerpc64/fpu/multiarch`.
- Important symbols/configuration: Single line path include; no code symbols.
- Dependencies/integration role: Makes this `le/fpu/multiarch` layer reuse generic `powerpc64/fpu/multiarch` infrastructure.
- Risks/study notes: Very low risk; verify sysdeps resolution order when debugging unexpected symbol selection.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/Makefile](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/Makefile)
- Purpose: Build orchestration for ppc64le multiarch libm, especially `_Float128` IFUNC dual implementations (`power8` baseline + `power9` optimized) and `log` power10 specialization.
- Important symbols/configuration: `do_f128_multiarch`, `gen-libm-f128-ifunc-routines`, `f128-march-routines-*`, generator target `gen-float128-ifuncs.stmp`, per-object `CFLAGS-*-ifunc.c += -fno-builtin-*`, `mcpu-power10` gated `e_log-power10`.
- Dependencies/integration role: Depends on generated templates (`gen-libm-templates.stmp`), IFUNC headers/macros, object-suffix iterator machinery, and CPU feature macros from configure.
- Risks/study notes: Complex generation logic is brittle; large per-function flags list is drift-prone; duplicated entries exist in routine list (`k_casinhf128`, `s_csinhf128` repeated); check variable-name consistency (`no-gnu-attribute(s)-CFLAGS`) during maintenance.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/configure](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/configure)
- Purpose: Autoconf-generated check for compiler acceptance of `-mcpu=power10`.
- Important symbols/configuration: Cache var `libc_cv_mcpu_power10`, config var `mcpu-power10`, define `USE_PPC64_MCPU_POWER10`.
- Dependencies/integration role: Feeds `Makefile` conditionals to decide whether power10 objects are built.
- Risks/study notes: Generated file; edits must be in `configure.ac`, not here.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/configure.ac](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/configure.ac)
- Purpose: Source Autoconf recipe for the power10 compiler capability probe.
- Important symbols/configuration: `AC_CACHE_CHECK`, `AC_COMPILE_IFELSE`, `LIBC_CONFIG_VAR([mcpu-power10], ...)`, `AC_DEFINE(USE_PPC64_MCPU_POWER10)`.
- Dependencies/integration role: Generates `configure`; bridge between toolchain capability and build-time feature gating.
- Risks/study notes: Probe only checks compile acceptance, not runtime execution safety on host CPU.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/e_log-power10.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/e_log-power10.c)
- Purpose: Builds a `power10`-targeted `log` implementation symbol.
- Important symbols/configuration: Macro rename `#define __log __log_power10`; includes shared `dbl-64/e_log.c`.
- Dependencies/integration role: Provides alternate implementation selected by IFUNC in `e_log.c`.
- Risks/study notes: Behavior depends entirely on included generic source plus compile flags (`-mcpu=power10`).

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/e_log-ppc64.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/e_log-ppc64.c)
- Purpose: Builds baseline ppc64 `log` implementation symbol.
- Important symbols/configuration: Macro rename `#define __log __log_ppc64`; includes shared `dbl-64/e_log.c`.
- Dependencies/integration role: Default branch for IFUNC selection in `e_log.c`.
- Risks/study notes: Same source as power10 variant, so differences are codegen/flags-driven.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/e_log.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/e_log.c)
- Purpose: IFUNC resolver wrapper for `__ieee754_log` on ppc64le.
- Important symbols/configuration: `libc_ifunc_redirected`, `hwcap2 & PPC_FEATURE2_ARCH_3_1`, `USE_PPC64_MCPU_POWER10`, fallback `__log_ppc64`, alias `libm_alias_finite`.
- Dependencies/integration role: Runtime dispatch point that selects between baseline and power10 log implementations.
- Risks/study notes: Compile-time and runtime gates must both align; if power10 object isn’t built, resolver compiles without that branch.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/float128-ifunc-macros.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/float128-ifunc-macros.h)
- Purpose: Sanitizes alias/hidden macros so implementation objects do not export ABI directly during IFUNC generation.
- Important symbols/configuration: Undef/redefine `libm_alias_*`, `declare_mgen_*`, `libm_hidden_def/proto` to no-ops; includes `float128-ifunc-redirect-macros.h`.
- Dependencies/integration role: Central macro hygiene layer used by float128 private/math headers before redirect declarations.
- Risks/study notes: Macro side effects are global per TU; include order is critical (comments explicitly warn).

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/float128-ifunc-redirect-macros.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/float128-ifunc-redirect-macros.h)
- Purpose: Defines symbol-redirection macros that append `_power8` or `_power9`.
- Important symbols/configuration: `F128_REDIR_PFX_R`, `F128_SFX_APPEND`, `F128_REDIR_R`, `F128_REDIR`; selection keyed by `_ARCH_PWR9`.
- Dependencies/integration role: Used by redirect header sets to map declarations to architecture-specific implementation symbols.
- Risks/study notes: Relies on compile-time `_ARCH_PWR9`; wrong compile flags could bind to wrong suffix at build time.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/float128-ifunc-redirects-mp.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/float128-ifunc-redirects-mp.h)
- Purpose: Declares redirected math-private/internal `_Float128` symbols shared with `math_private.h`.
- Important symbols/configuration: Long list of `F128_REDIR(...)` and `F128_REDIR_R(...,_r)` for ieee754 and kernel/helper functions.
- Dependencies/integration role: Ensures internal calls in math-private contexts resolve to arch-suffixed implementations.
- Risks/study notes: Coverage completeness matters; missing redirect can silently bypass IFUNC split for internal call paths.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/float128-ifunc-redirects.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/float128-ifunc-redirects.h)
- Purpose: Declares additional redirects for symbols not fully covered by `math_private.h` declarations.
- Important symbols/configuration: `F128_REDIR_PFX_R` declarations, remap macros for `__ldexpf128` and `__w_log1pf128`, explicit `hidden_proto` for `__fpclassifyf128` and `__issignalingf128`.
- Dependencies/integration role: Complements redirect coverage for libm build TUs, preserving direct internal calls where needed.
- Risks/study notes: Header assumes `libm_hidden_proto` was disabled earlier; order-sensitive behavior noted in comments.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/float128-ifunc.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/float128-ifunc.h)
- Purpose: Core macro framework to generate IFUNC exports/aliases for `_Float128` ABI on ppc64le.
- Important symbols/configuration: `_F128_IFUNC2`, `_F128_IFUNC`, `MAKE_IMPL_IFUNC2`, `MAKE_IEEE_IFUNC_R`, `MAKE_IFUNCP_WRAP_R`, many `DECL_ALIAS_*` and `GEN_COMPAT_*` patterns; runtime switch uses `PPC_FEATURE2_HAS_IEEE128`.
- Dependencies/integration role: Consumed by generated `*-ifunc.c` wrappers from Makefile generator; bridges power8/power9 implementation symbols to exported ABI.
- Risks/study notes: Heavy macro metaprogramming with naming conventions (`e_/s_/w_/k_`) is fragile; alias policy changes require coordinated updates across generator + macros.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/float128_private.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/float128_private.h)
- Purpose: Overrides `float128_private.h` under `_F128_ENABLE_IFUNC` to force internal redirects to suffixed implementations.
- Important symbols/configuration: Conditional pass-through when IFUNC disabled; disables `libm_hidden_proto` renaming; sets `NO_MATH_REDIRECT`; declares many `F128_REDIR(...)`; includes both redirect header sets.
- Dependencies/integration role: Key interception layer for private float128 implementation TUs, aligning internal calls with multiarch split.
- Risks/study notes: TU-level macro environment is delicate; includes both manual prototypes and redirect macros to patch missing upstream declarations.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/math-type-macros-float128.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/math-type-macros-float128.h)
- Purpose: Extends float128 math-type macro layer with IFUNC-aware redirects for templated/generated math code.
- Important symbols/configuration: Guards on `_F128_ENABLE_IFUNC`; helper macros `F128_C_REDIR`, `F128_TRIG_REDIR`; large redirect list including complex and wrapper functions; explicit prototypes for weakly-declared wrappers.
- Dependencies/integration role: Connects shared math templates (`math/`) to ppc64le IFUNC naming scheme.
- Risks/study notes: Comments acknowledge non-uniform upstream prototypes; manual prototype maintenance is a regression hotspot.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/math_private.h](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/math_private.h)
- Purpose: Thin wrapper around upstream `math_private.h` adding `_Float128` redirects when IFUNC is enabled.
- Important symbols/configuration: Includes `float128-ifunc-redirects-mp.h` under `_F128_ENABLE_IFUNC`.
- Dependencies/integration role: Ensures private math helpers consistently call suffixed implementations in IFUNC-enabled builds.
- Risks/study notes: Minimal code, but correctness depends on completeness of `redirects-mp` list.

### FILE: [sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/w_log.c](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/fpu/multiarch/w_log.c)
- Purpose: Simple wrapper TU that reuses generic `w_log.c`.
- Important symbols/configuration: Single include `#include <sysdeps/../math/w_log.c>`.
- Dependencies/integration role: Pulls generic log wrapper into this sysdeps layer so local multiarch/IFUNC machinery can apply.
- Risks/study notes: Include-path indirection is intentional but non-obvious; path resolution issues would surface at build time quickly.

