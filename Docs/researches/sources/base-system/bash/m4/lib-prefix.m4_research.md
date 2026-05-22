# Research: sources/base-system/bash/m4/lib-prefix.m4

- Source path: sources/base-system/bash/m4/lib-prefix.m4
- Size: 12197 bytes
- Lines: 323
- File type: M4 macro processor script text, ASCII text

## Purpose
Manages prefix-based include/lib search policy and multilib directory heuristics (`lib`, `lib32`, `lib64`, etc.).

## Important symbols/config
- Primary macros: AC_LIB_PREFIX,AC_LIB_PREPARE_PREFIX AC_LIB_WITH_FINAL_PREFIX,AC_LIB_PREPARE_MULTILIB
- AC_REQUIRE dependencies: AC_CANONICAL_HOST,AC_LIB_PREPARE_MULTILIB AC_LIB_PREPARE_PREFIX,AC_PROG_CC gl_HOST_CPU_C_ABI_32BIT
- Checks (AC_CHECK_*): none
- Cache variables: acl_cv_libdirstems,gl_cv_elf gl_cv_elf=no,gl_cv_elf=yes
- Defines (AC_DEFINE*): none
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_CANONICAL_HOST,AC_LIB_PREPARE_MULTILIB AC_LIB_PREPARE_PREFIX,AC_PROG_CC gl_HOST_CPU_C_ABI_32BIT

## Integration role
Feeds `lib-link.m4` with directory stems and helps align dependency lookup with host ABI and installation prefix.

## Risks
- ABI/multilib heuristics can diverge from distro conventions; wrong stem selection causes missing or wrong-arch libraries.

## Study notes
Validate `acl_cv_libdirstems` and `HOST_CPU_C_ABI_32BIT` when cross or mixed-arch link issues occur.
