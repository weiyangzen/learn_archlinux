# Research: sources/base-system/bash/m4/extern-inline.m4

- Source path: sources/base-system/bash/m4/extern-inline.m4
- Size: 5023 bytes
- Lines: 115
- File type: M4 macro processor script text, ASCII text

## Purpose
Publishes gnulib inline policy macros (`_GL_INLINE`, `_GL_EXTERN_INLINE`, header pragmas) for compiler/platform combinations.

## Important symbols/config
- Primary macros: gl_EXTERN_INLINE
- AC_REQUIRE dependencies: none
- Checks (AC_CHECK_*): none
- Cache variables: none
- Defines (AC_DEFINE*): none
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: none

## Integration role
Central portability header block used by intl/gnulib code that relies on inline definitions in headers.

## Risks
- Incorrect inline mode can cause duplicate symbols or missing references, especially across GCC/Clang and system header quirks.

## Study notes
When link errors involve inline functions, inspect generated `config.h` and this macro expansion first.
