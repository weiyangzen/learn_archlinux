# Research: sources/base-system/bash/m4/visibility.m4

- Source path: sources/base-system/bash/m4/visibility.m4
- Size: 3265 bytes
- Lines: 77
- File type: M4 macro processor script text, ASCII text

## Purpose
Tests compiler support for hidden/default symbol visibility attributes and `-fvisibility=hidden`.

## Important symbols/config
- Primary macros: gl_VISIBILITY
- AC_REQUIRE dependencies: AC_PROG_CC
- Checks (AC_CHECK_*): none
- Cache variables: gl_cv_cc_vis_werror,gl_cv_cc_vis_werror=no gl_cv_cc_vis_werror=yes,gl_cv_cc_visibility gl_cv_cc_visibility=no,gl_cv_cc_visibility=yes
- Defines (AC_DEFINE*): HAVE_VISIBILITY
- Substitutions (AC_SUBST): CFLAG_VISIBILITY,HAVE_VISIBILITY

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_PROG_CC

## Integration role
Controls symbol export hygiene in intl/shared-library builds via `CFLAG_VISIBILITY` and `HAVE_VISIBILITY`.

## Risks
- Toolchain warnings treated as errors can change detection outcome; mixed compiler/linker setups may not honor visibility consistently.

## Study notes
Inspect both `gl_cv_cc_vis_werror` and `gl_cv_cc_visibility` when exported symbol sets are wrong.
