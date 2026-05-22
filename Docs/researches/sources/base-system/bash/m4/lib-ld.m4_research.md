# Research: sources/base-system/bash/m4/lib-ld.m4

- Source path: sources/base-system/bash/m4/lib-ld.m4
- Size: 5368 bytes
- Lines: 168
- File type: M4 macro processor script text, ASCII text

## Purpose
Finds linker executable (`LD`) and detects GNU ld compatibility (`with_gnu_ld`).

## Important symbols/config
- Primary macros: AC_LIB_PROG_LD_GNU,AC_LIB_PROG_LD
- AC_REQUIRE dependencies: AC_CANONICAL_HOST,AC_PROG_CC
- Checks (AC_CHECK_*): none
- Cache variables: acl_cv_path_LD,acl_cv_prog_gnu_ld
- Defines (AC_DEFINE*): none
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_CANONICAL_HOST,AC_PROG_CC

## Integration role
Prerequisite for rpath/link-flag logic in `lib-link.m4` and broader gettext/libintl linking decisions.

## Risks
- Compiler-provided `-print-prog-name=ld` and PATH scanning can pick unexpected linker wrappers in custom toolchains.

## Study notes
Inspect `acl_cv_path_LD` and `acl_cv_prog_gnu_ld` when link flags behave differently across hosts.
