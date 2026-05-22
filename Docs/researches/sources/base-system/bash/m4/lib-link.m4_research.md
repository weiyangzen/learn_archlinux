# Research: sources/base-system/bash/m4/lib-link.m4

- Source path: sources/base-system/bash/m4/lib-link.m4
- Size: 35723 bytes
- Lines: 813
- File type: M4 macro processor script text, ASCII text

## Purpose
Implements generalized library discovery, dependency expansion, include path derivation, and runtime rpath hardcoding rules.

## Important symbols/config
- Primary macros: AC_LIB_LINKFLAGS,AC_LIB_HAVE_LINKFLAGS AC_LIB_RPATH,AC_LIB_FROMPACKAGE AC_LIB_LINKFLAGS_BODY,AC_LIB_APPENDTOVAR AC_LIB_LINKFLAGS_FROM_LIBS
- AC_REQUIRE dependencies: AC_CANONICAL_HOST,AC_CONFIG_AUX_DIR_DEFAULT AC_LIB_PREPARE_MULTILIB,AC_LIB_PREPARE_PREFIX AC_LIB_PROG_LD,AC_LIB_RPATH AC_PROG_CC
- Checks (AC_CHECK_*): none
- Cache variables: ac_cv_lib,acl_cv_rpath
- Defines (AC_DEFINE*): HAVE_LIB
- Substitutions (AC_SUBST): $1

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_CANONICAL_HOST,AC_CONFIG_AUX_DIR_DEFAULT AC_LIB_PREPARE_MULTILIB,AC_LIB_PREPARE_PREFIX AC_LIB_PROG_LD,AC_LIB_RPATH AC_PROG_CC

## Integration role
Primary engine behind `AC_LIB_LINKFLAGS*` used by iconv/gettext and any optional third-party libs in this tree.

## Risks
- Very complex search/order logic; wrong detection can introduce incorrect `-L/-l/-R` ordering, ABI class mismatches, or overlinking.

## Study notes
For link failures, trace `AC_LIB_LINKFLAGS_BODY` rounds (`names_next_round`) and generated `LIB*`/`LTLIB*` variables.
