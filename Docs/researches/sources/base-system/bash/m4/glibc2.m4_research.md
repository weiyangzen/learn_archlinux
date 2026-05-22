# Research: sources/base-system/bash/m4/glibc2.m4

- Source path: sources/base-system/bash/m4/glibc2.m4
- Size: 830 bytes
- Lines: 31
- File type: M4 macro processor script text, ASCII text

## Purpose
Detects whether target libc is glibc >= 2 (excluding uClibc in this check) and sets `GLIBC2`.

## Important symbols/config
- Primary macros: gt_GLIBC2
- AC_REQUIRE dependencies: none
- Checks (AC_CHECK_*): none
- Cache variables: ac_cv_gnu_library_2,ac_cv_gnu_library_2=no ac_cv_gnu_library_2=yes
- Defines (AC_DEFINE*): none
- Substitutions (AC_SUBST): GLIBC2

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: none

## Integration role
Used by intl logic for conditional code paths tuned for glibc feature sets.

## Risks
- Preprocessor-feature checks may not reflect runtime libc in unusual sysroot/container setups.

## Study notes
Pair with `glibc21.m4` results when evaluating legacy libc compatibility assumptions.
