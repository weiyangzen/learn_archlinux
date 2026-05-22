# Research: sources/base-system/bash/m4/intlmacosx.m4

- Source path: sources/base-system/bash/m4/intlmacosx.m4
- Size: 3229 bytes
- Lines: 65
- File type: M4 macro processor script text, ASCII text

## Purpose
Checks CoreFoundation locale-related APIs and sets `INTL_MACOSX_LIBS` framework link flags when needed.

## Important symbols/config
- Primary macros: gt_INTL_MACOSX
- AC_REQUIRE dependencies: none
- Checks (AC_CHECK_*): none
- Cache variables: gt_cv_func_CFLocaleCopyPreferredLanguages,gt_cv_func_CFLocaleCopyPreferredLanguages=no gt_cv_func_CFLocaleCopyPreferredLanguages=yes,gt_cv_func_CFPreferencesCopyAppValue gt_cv_func_CFPreferencesCopyAppValue=no,gt_cv_func_CFPreferencesCopyAppValue=yes
- Defines (AC_DEFINE*): HAVE_CFLOCALECOPYPREFERREDLANGUAGES,HAVE_CFPREFERENCESCOPYAPPVALUE
- Substitutions (AC_SUBST): INTL_MACOSX_LIBS

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: none

## Integration role
Augments gettext/libintl link flags on macOS where CoreFoundation is required for locale preference functions.

## Risks
- Framework detection is compile/link-based and can fail with nonstandard SDK paths or cross SDK targeting.

## Study notes
Verify whether `INTL_MACOSX_LIBS` is appended to final `LIBINTL`/`LTLIBINTL` in NLS-enabled builds.
