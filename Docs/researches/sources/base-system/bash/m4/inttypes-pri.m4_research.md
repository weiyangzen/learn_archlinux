# Research: sources/base-system/bash/m4/inttypes-pri.m4

- Source path: sources/base-system/bash/m4/inttypes-pri.m4
- Size: 1253 bytes
- Lines: 42
- File type: M4 macro processor script text, ASCII text

## Purpose
Detects broken `PRI*` macros in `<inttypes.h>` and sets `PRI_MACROS_BROKEN` substitution/define.

## Important symbols/config
- Primary macros: gt_INTTYPES_PRI
- AC_REQUIRE dependencies: none
- Checks (AC_CHECK_*): HEADERS:inttypes.h
- Cache variables: gt_cv_inttypes_pri_broken,gt_cv_inttypes_pri_broken=no gt_cv_inttypes_pri_broken=yes
- Defines (AC_DEFINE*): PRI_MACROS_BROKEN
- Substitutions (AC_SUBST): PRI_MACROS_BROKEN

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: none

## Integration role
Protects format-string construction in code that relies on C99 `PRI` macros.

## Risks
- Primarily historical edge cases (e.g., old AIX), but wrong detection can break format portability silently.

## Study notes
Check this flag before patching printf format code for platform-specific build failures.
