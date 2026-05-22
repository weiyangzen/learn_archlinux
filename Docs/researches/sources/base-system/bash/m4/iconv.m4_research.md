# Research: sources/base-system/bash/m4/iconv.m4

- Source path: sources/base-system/bash/m4/iconv.m4
- Size: 9542 bytes
- Lines: 283
- File type: M4 macro processor script text, ASCII text

## Purpose
Discovers iconv implementation/location, validates runtime correctness, and normalizes signature constness via `ICONV_CONST`.

## Important symbols/config
- Primary macros: AM_ICONV_LINKFLAGS_BODY,AM_ICONV_LINK AM_ICONV
- AC_REQUIRE dependencies: AC_CANONICAL_HOST,AC_LIB_PREPARE_PREFIX AC_LIB_RPATH,AM_ICONV_LINKFLAGS_BODY gl_ICONV_H_DEFAULTS
- Checks (AC_CHECK_*): none
- Cache variables: am_cv_func_iconv,am_cv_func_iconv=yes am_cv_func_iconv_works,am_cv_func_iconv_works=yes am_cv_lib_iconv=yes,gl_cv_iconv_nonconst gl_cv_iconv_nonconst=no,gl_cv_iconv_nonconst=yes
- Defines (AC_DEFINE*): HAVE_ICONV,ICONV_CONST
- Substitutions (AC_SUBST): LIBICONV,LTLIBICONV

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_CANONICAL_HOST,AC_LIB_PREPARE_PREFIX AC_LIB_RPATH,AM_ICONV_LINKFLAGS_BODY gl_ICONV_H_DEFAULTS

## Integration role
Supplies `LIBICONV`/`LTLIBICONV` and `HAVE_ICONV` for gettext and intl character conversion pipelines.

## Risks
- Runtime bug probes rely on execution and may fall back to host guesses in cross builds; link order with libiconv/libintl is fragile.

## Study notes
When conversion crashes or wrong errno occur, check `am_cv_func_iconv_works` and `gl_cv_iconv_nonconst` decisions.
