# Research: sources/base-system/bash/m4/intmax.m4

- Source path: sources/base-system/bash/m4/intmax.m4
- Size: 1123 bytes
- Lines: 36
- File type: M4 macro processor script text, ASCII text

## Purpose
Tests for `intmax_t` presence in `<stdint.h>`/`<inttypes.h>` and defines `HAVE_INTMAX_T`.

## Important symbols/config
- Primary macros: gt_TYPE_INTMAX_T
- AC_REQUIRE dependencies: gl_AC_HEADER_INTTYPES_H,gl_AC_HEADER_STDINT_H
- Checks (AC_CHECK_*): none
- Cache variables: gt_cv_c_intmax_t,gt_cv_c_intmax_t=no gt_cv_c_intmax_t=yes
- Defines (AC_DEFINE*): HAVE_INTMAX_T
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: gl_AC_HEADER_INTTYPES_H,gl_AC_HEADER_STDINT_H

## Integration role
Supports portable integer formatting/parsing and plural evaluation code paths using widest integer types.

## Risks
- Depends on prior header checks; stale cache can preserve wrong assumption after toolchain/header upgrades.

## Study notes
Correlate with `inttypes_h.m4` and `stdint_h.m4` outcomes before adding local typedef fallbacks.
