# Research: sources/base-system/bash/m4/host-cpu-c-abi.m4

- Source path: sources/base-system/bash/m4/host-cpu-c-abi.m4
- Size: 22480 bytes
- Lines: 678
- File type: M4 macro processor script text, ASCII text

## Purpose
Computes canonical `HOST_CPU` and `HOST_CPU_C_ABI` using host tuple plus compile probes/assembly heuristics; also emits ABI indicator macros.

## Important symbols/config
- Primary macros: gl_HOST_CPU_C_ABI,gl_HOST_CPU_C_ABI_32BIT
- AC_REQUIRE dependencies: AC_CANONICAL_HOST,gl_C_ASM
- Checks (AC_CHECK_*): none
- Cache variables: gl_cv_host_cpu_c_abi,gl_cv_host_cpu_c_abi=arm64 gl_cv_host_cpu_c_abi=arm64-ilp32,gl_cv_host_cpu_c_abi=hppa gl_cv_host_cpu_c_abi=hppa64,gl_cv_host_cpu_c_abi=i386 gl_cv_host_cpu_c_abi=ia64,gl_cv_host_cpu_c_abi=ia64-ilp32 gl_cv_host_cpu_c_abi=mips,gl_cv_host_cpu_c_abi=mips64 gl_cv_host_cpu_c_abi=mipsn32,gl_cv_host_cpu_c_abi=powerpc gl_cv_host_cpu_c_abi=powerpc64,gl_cv_host_cpu_c_abi=powerpc64-elfv2 gl_cv_host_cpu_c_abi=s390,gl_cv_host_cpu_c_abi=s390x gl_cv_host_cpu_c_abi=sparc,gl_cv_host_cpu_c_abi=sparc64 gl_cv_host_cpu_c_abi=x86_64,gl_cv_host_cpu_c_abi=x86_64-x32 gl_cv_host_cpu_c_abi_32bit,gl_cv_host_cpu_c_abi_32bit=no gl_cv_host_cpu_c_abi_32bit=yes
- Defines (AC_DEFINE*): __${HOST_CPU_C_ABI}__,__${HOST_CPU}__
- Substitutions (AC_SUBST): HOST_CPU,HOST_CPU_C_ABI

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_CANONICAL_HOST,gl_C_ASM

## Integration role
Foundation for multilib directory selection (`lib-prefix.m4`) and any architecture/ABI-specific source or asm dispatch.

## Risks
- Heavy platform branching plus cross-compilation guesses can misclassify ABI (e.g., x32, armhf, riscv variants), causing wrong library paths or code paths.

## Study notes
For ABI bugs, inspect cached `gl_cv_host_cpu_c_abi*` values and the injected `__<abi>__` config macros.
