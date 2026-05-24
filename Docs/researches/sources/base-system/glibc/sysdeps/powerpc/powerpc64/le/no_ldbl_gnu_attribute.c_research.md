# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/no_ldbl_gnu_attribute.c

Source group: `group-002949-d8754954c3b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/Implies`
- Purpose: Declares sysdeps inheritance for `powerpc64le`; pulls in common `powerpc/powerpc64` layer.
- Important symbols/configuration: Single line `powerpc/powerpc64` controls makefile/sysdeps resolution order.
- Dependencies: Relies on glibc sysdeps mechanism (`Implies` chaining).
- Integration role: Ensures little-endian ppc64 variant reuses ppc64 baseline code before LE-specific overrides.
- Risks: Wrong inheritance target would silently alter selected implementations across many subsystems.
- Study notes: Read together with `Implies-before` to understand full type/ABI baseline for this port.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/Implies-before`
- Purpose: Forces floating-point and long-double sysdeps selection before other lookups.
- Important symbols/configuration: `ldbl-128ibm-compat`, `ldbl-128ibm`, `ldbl-opt`, `dbl-64`, `flt-32`, `float128`.
- Dependencies: Tied to glibc multi-format long-double infrastructure and IEEE/IBM compatibility layers.
- Integration role: Establishes ABI/math type model used by later Makefile flag logic and symbol routing.
- Risks: Ordering mistakes can break ABI compatibility or select mismatched math/string conversion routines.
- Study notes: This file explains why later build logic has mixed `ieeelongdouble` vs `ibmlongdouble` handling.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/Makefile`
- Purpose: Central build-flag orchestration for ppc64le float128/long-double behavior, compatibility tests, and hwcaps test artifacts.
- Important symbols/configuration: `type-float128-CFLAGS=-mfloat128`; conditional `ibm128-abi-CFLAGS=-mabi=ibmlongdouble`; global shared build path adds `-mabi=ieeelongdouble -Wno-psabi`; many per-subdir/per-target `CFLAGS` and `sysdep-CFLAGS` filters.
- Dependencies: GCC flag support (`-mabi=*`, `-mno-gnu-attribute`, `-mgnu-attribute`, `-mno-float128`), `objcopy`, glibc subdir make variables (`subdir`, `all-object-suffixes`, `objpfx`), test framework build rules.
- Integration role: Bridges default ieee128-internal build with selected ibm128 objects/tests; patches `.gnu.attributes` in shared libs; wires `tst-glibc-hwcaps` extra module copies under `glibc-hwcaps/power9` and `power10`.
- Risks: Highly order/condition sensitive; flag filtering can regress specific tests; `.gnu.attributes` replacement is brittle if toolchain behavior changes.
- Study notes: Key theme is coexistence of two long-double ABIs plus historical GCC workarounds (BZ 84914, 94080, PR94200 notes).

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/configure`
- Purpose: Generated configure fragment that enforces compiler/target minimums for ppc64le.
- Important symbols/configuration: Cache vars `libc_cv_target_power8_ok`, `libc_cv_no_gnu_attr_ok`, `libc_cv_compiler_powerpc64le_ice`, `libc_cv_compiler_powerpc64le_ldbl128_mabi`; accumulates `critic_missing` then hard-fails.
- Dependencies: Autoconf runtime helpers (`ac_fn_c_try_compile`), compiler support for `_ARCH_PWR8`, `-mno-gnu-attribute`, `-mabi=ieeelongdouble`, `-mlong-double-128`.
- Integration role: Build-time guardrail before any compile; prevents unsupported toolchain/CPU-target combinations.
- Risks: As generated file, manual edits are lost; stale regeneration could desync from `configure.ac`.
- Study notes: Signbit probe specifically guards older GCC ICE/bug behavior for 128-bit long double paths.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/configure.ac`
- Purpose: Source autoconf logic for ppc64le capability checks later emitted into `configure`.
- Important symbols/configuration: Same checks as generated file, expressed via `AC_CACHE_CHECK`, `AC_COMPILE_IFELSE`, `AS_IF`, `AC_MSG_ERROR`.
- Dependencies: Autoconf macros and glibc top-level configure flow (`critic_missing` aggregation).
- Integration role: Authoritative place to modify toolchain/arch policy; `configure` is derived artifact.
- Risks: Tight coupling to GCC bug history; removing checks prematurely may allow broken builds.
- Study notes: Comments document historical compiler defects (PR83862, PR94200), useful for archaeology when modernizing constraints.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/dl-hwcap-check.h`
- Purpose: Runtime loader safety checks that abort if running CPU lacks ISA/features assumed by build options.
- Important symbols/configuration: `dl_hwcap_check()`, `GLRO(dl_hwcap2)`, feature bits `PPC_FEATURE2_ARCH_3_00`, `PPC_FEATURE2_HAS_IEEE128`, `PPC_FEATURE2_ARCH_3_1`, `PPC_FEATURE2_MMA`; compile-time gates from `gcc-macros.h` (`GCCMACRO_*`).
- Dependencies: Dynamic loader internals (`ldsodefs.h`, `_dl_fatal_printf`) and kernel-provided hwcap bits.
- Integration role: Last-chance runtime guard for binaries/glibc built with POWER9/10 or float128/MMA assumptions.
- Risks: Intentional hard-fail path; mismatch between compiler macros and actual deploy CPU causes startup abort.
- Study notes: Comment notes PCREL fault may happen before this check for POWER10-targeted builds on POWER9.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/dl-hwcaps-subdirs.c`
- Purpose: Declares hwcaps directory preference and computes which subdirs are active on current CPU.
- Important symbols/configuration: `_dl_hwcaps_subdirs = "power10:power9"`; `subdirs_count=2`; `_dl_hwcaps_subdirs_active()` increments `active` as POWER9 then POWER10 requirements pass.
- Dependencies: `dl-hwcaps.h`, loader globals `GLRO(dl_hwcap2)`, feature flags (`ARCH_3_00`, `HAS_IEEE128`, `ARCH_3_1`, `MMA`).
- Integration role: Drives loader selection of optimized DSOs under `glibc-hwcaps/`.
- Risks: Feature predicate changes can alter DSO resolution order; must stay consistent with compiler assumptions and test fixtures.
- Study notes: Reverse-testing comment clarifies ABI baseline already implies Altivec/VSX for ppc64le.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/no_ldbl_gnu_attribute.c`
- Purpose: Generates an object carrying a neutral `.gnu.attributes` section for later injection into shared libs.
- Important symbols/configuration: Dummy `long double _not_used;` plus `foo(double)` to force section emission on older GCC.
- Dependencies: Consumed by Makefile rule that builds object and extracts `.gnu.attributes` via `objcopy`.
- Integration role: Supports mixed ibm128/ieee128 glibc build strategy by overriding problematic attribute metadata.
- Risks: Relies on compiler/linker section-generation behavior; fragile across toolchain changes.
- Study notes: Not functional runtime code; it is a build artifact seed.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/tst-glibc-hwcaps.c`
- Purpose: Validates hwcaps-based DSO selection for ppc64le using marker libraries.
- Important symbols/configuration: `compute_level()` maps `AT_PLATFORM` (`power8/9/10/11`) to numeric level; `do_test()` asserts `marker2()` and `marker3()` results via `TEST_COMPARE` and `MIN`.
- Dependencies: `getauxval(AT_PLATFORM)`, glibc support test framework (`support/check.h`, `support/test-driver.c`), external test DSOs exporting `marker2/marker3`.
- Integration role: Regression test for loader choosing baseline vs `power9`/`power10` hwcaps variants.
- Risks: Assumes platform string conventions; unknown future values are treated as POWER11 with warning, which may mask edge mismatches.
- Study notes: Expected return formula (`MIN(level-7,2/3)`) encodes progressive override depth across hwcaps directories.

