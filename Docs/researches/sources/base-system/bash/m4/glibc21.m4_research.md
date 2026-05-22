# Research: sources/base-system/bash/m4/glibc21.m4

- Source path: sources/base-system/bash/m4/glibc21.m4
- Size: 907 bytes
- Lines: 34
- File type: M4 macro processor script text, ASCII text

## Purpose
Detects glibc >= 2.1 or uClibc and sets `GLIBC21`.

## Important symbols/config
- Primary macros: gl_GLIBC21
- AC_REQUIRE dependencies: none
- Checks (AC_CHECK_*): none
- Cache variables: ac_cv_gnu_library_2_1,ac_cv_gnu_library_2_1=no ac_cv_gnu_library_2_1=yes
- Defines (AC_DEFINE*): none
- Substitutions (AC_SUBST): GLIBC21

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: none

## Integration role
Feeds compatibility branching in gettext/intl where older libc behavior matters.

## Risks
- Compile-time headers can misrepresent final deployment libc during cross builds.

## Study notes
Verify both `GLIBC2` and `GLIBC21` in generated config artifacts when triaging libc-gated code.
