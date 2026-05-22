# Research: sources/base-system/bash/m4/bison.m4

- Source path: sources/base-system/bash/m4/bison.m4
- Size: 3664 bytes
- Lines: 92
- File type: M4 macro processor script text, ASCII text

## Purpose
Provides `gl_PROG_BISON` and `gl_BISON` to select a minimum Bison version and to normalize `YACC`/`YFLAGS` behavior for parser generation.

## Important symbols/config
- Primary macros: gl_PROG_BISON,gl_BISON
- AC_REQUIRE dependencies: none
- Checks (AC_CHECK_*): PROGS:$1
- Cache variables: none
- Defines (AC_DEFINE*): none
- Substitutions (AC_SUBST): $1

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: none

## Integration role
Used by gettext intl generation (notably `plural.y` in `intl.m4`) and by any Bash build path that requires Bison-specific grammar features.

## Risks
- Version detection parses `--version` output and may fail on unusual vendor strings; fallback to `:` can silently disable parser regeneration.

## Study notes
Track where `INTLBISON` or other Bison variables are consumed in make rules when diagnosing parser rebuild issues.
