# Research: sources/base-system/bash/m4/progtest.m4

- Source path: sources/base-system/bash/m4/progtest.m4
- Size: 3087 bytes
- Lines: 91
- File type: M4 macro processor script text, ASCII text

## Purpose
Provides `AM_PATH_PROG_WITH_TEST` to locate executables that satisfy a custom runtime/behavior test.

## Important symbols/config
- Primary macros: AM_PATH_PROG_WITH_TEST
- AC_REQUIRE dependencies: none
- Checks (AC_CHECK_*): none
- Cache variables: ac_cv_path_$1
- Defines (AC_DEFINE*): none
- Substitutions (AC_SUBST): $1

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: none

## Integration role
Used by PO/gettext tool discovery to reject incompatible vendor binaries with same command names.

## Risks
- Search logic depends on PATH and executable extension handling; cached path can become stale after environment changes.

## Study notes
Clear configure cache when switching gettext toolchains or wrapper scripts.
