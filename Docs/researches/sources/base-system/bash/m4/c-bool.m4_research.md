# Research: sources/base-system/bash/m4/c-bool.m4

- Source path: sources/base-system/bash/m4/c-bool.m4
- Size: 805 bytes
- Lines: 27
- File type: M4 macro processor script text, ASCII text

## Purpose
Checks whether `bool`, `true`, and `false` behave per modern C semantics and records support in `HAVE_C_BOOL`.

## Important symbols/config
- Primary macros: gl_C_BOOL
- AC_REQUIRE dependencies: none
- Checks (AC_CHECK_*): HEADERS_ONCE:stdbool.h
- Cache variables: gl_cv_c_bool,gl_cv_c_bool=no gl_cv_c_bool=yes
- Defines (AC_DEFINE*): HAVE_C_BOOL
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: none

## Integration role
Feeds compile-time portability guards for C code that expects standards-conforming boolean tokens and `stdbool.h`.

## Risks
- Compiler mode flags can change outcome; cached result may hide changes between toolchains unless cache is cleared.

## Study notes
Compare with gnulib boolean fallback usage if portability bugs appear in strict or legacy C modes.
