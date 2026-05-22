# Research: sources/base-system/bash/m4/locale_h.m4

- Source path: sources/base-system/bash/m4/locale_h.m4
- Size: 6126 bytes
- Lines: 174
- File type: M4 macro processor script text, ASCII text

## Purpose
Builds portability model for `<locale.h>` / `locale_t`, including xlocale quirks and lconv completeness fallbacks.

## Important symbols/config
- Primary macros: gl_LOCALE_H,gl_LOCALE_T gl_LOCALE_MODULE_INDICATOR,gl_LOCALE_H_REQUIRE_DEFAULTS gl_LOCALE_H_DEFAULTS
- AC_REQUIRE dependencies: AC_CANONICAL_HOST,gl_LOCALE_H_DEFAULTS gl_LOCALE_T,gl_STDDEF_H gl_USE_SYSTEM_EXTENSIONS
- Checks (AC_CHECK_*): HEADERS_ONCE:xlocale.h
- Cache variables: gl_cv_header_locale_h_posix2001,gl_cv_header_locale_h_posix2001=no gl_cv_header_locale_h_posix2001=yes,gl_cv_header_locale_has_locale_t gl_cv_header_locale_has_locale_t=no,gl_cv_header_locale_has_locale_t=yes gl_cv_sys_struct_lconv_ok,gl_cv_sys_struct_lconv_ok=no gl_cv_sys_struct_lconv_ok=yes
- Defines (AC_DEFINE*): _LCONV_C99
- Substitutions (AC_SUBST): HAVE_DUPLOCALE,HAVE_FREELOCALE HAVE_NEWLOCALE,HAVE_XLOCALE_H LOCALENAME_ENHANCE_LOCALE_FUNCS,REPLACE_DUPLOCALE REPLACE_FREELOCALE,REPLACE_LOCALECONV REPLACE_NEWLOCALE,REPLACE_SETLOCALE REPLACE_STRUCT_LCONV

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_CANONICAL_HOST,gl_LOCALE_H_DEFAULTS gl_LOCALE_T,gl_STDDEF_H gl_USE_SYSTEM_EXTENSIONS

## Integration role
Used by gettext/gnulib locale modules to decide whether to replace locale APIs or structures.

## Risks
- Platform-specific quirks (Solaris `_LCONV_C99`, Windows/MSVC lconv gaps) can produce subtle locale formatting differences.

## Study notes
Check `REPLACE_STRUCT_LCONV`, `HAVE_XLOCALE_H`, and `HAVE_LOCALE_T` values before touching locale wrappers.
