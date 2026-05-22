# Research: sources/base-system/bash/m4/strtoimax.m4

- Source path: sources/base-system/bash/m4/strtoimax.m4
- Size: 555 bytes
- Lines: 17
- File type: M4 macro processor script text, ASCII text

## Purpose
Checks for `strtoimax` function/decl and pulls in replacement object when missing.

## Important symbols/config
- Primary macros: BASH_FUNC_STRTOIMAX
- AC_REQUIRE dependencies: none
- Checks (AC_CHECK_*): DECLS:strtoimax,FUNCS:strtoimax
- Cache variables: none
- Defines (AC_DEFINE*): none
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: none

## Integration role
Ensures Bash has integer parsing support even on systems lacking complete C99 inttypes APIs.

## Risks
- Function presence without declaration (or vice versa) can still lead to warning or ABI issues if not handled consistently.

## Study notes
Verify `AC_LIBOBJ(strtoimax)` trigger state when link errors mention duplicate or missing symbols.
