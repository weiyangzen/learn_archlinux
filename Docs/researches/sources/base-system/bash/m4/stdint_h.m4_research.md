# Research: sources/base-system/bash/m4/stdint_h.m4

- Source path: sources/base-system/bash/m4/stdint_h.m4
- Size: 995 bytes
- Lines: 27
- File type: M4 macro processor script text, ASCII text

## Purpose
Checks whether `<stdint.h>` is usable with `<sys/types.h>` and declares `uintmax_t`.

## Important symbols/config
- Primary macros: gl_AC_HEADER_STDINT_H
- AC_REQUIRE dependencies: none
- Checks (AC_CHECK_*): none
- Cache variables: gl_cv_header_stdint_h,gl_cv_header_stdint_h=no gl_cv_header_stdint_h=yes
- Defines (AC_DEFINE*): HAVE_STDINT_H_WITH_UINTMAX
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: none

## Integration role
Foundational integer header probe used before many wider-type portability decisions.

## Risks
- Feature macro context can alter header visibility; rerun configure if toolchain flags change.

## Study notes
Interpret with `inttypes_h.m4` to decide whether local typedef fallbacks are expected.
