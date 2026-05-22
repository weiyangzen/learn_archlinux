# Research: sources/base-system/bash/m4/nls.m4

- Source path: sources/base-system/bash/m4/nls.m4
- Size: 1234 bytes
- Lines: 32
- File type: M4 macro processor script text, ASCII text

## Purpose
Defines `AM_NLS` option handling and `USE_NLS` substitution for enabling/disabling localization.

## Important symbols/config
- Primary macros: AM_NLS
- AC_REQUIRE dependencies: none
- Checks (AC_CHECK_*): none
- Cache variables: none
- Defines (AC_DEFINE*): none
- Substitutions (AC_SUBST): USE_NLS

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: none

## Integration role
Gatekeeper macro consumed by gettext/po setup and top-level translation pipeline.

## Risks
- Simple switch, but downstream scripts may assume default-on NLS unless explicitly disabled.

## Study notes
Confirm `USE_NLS` before investigating missing catalog build outputs.
