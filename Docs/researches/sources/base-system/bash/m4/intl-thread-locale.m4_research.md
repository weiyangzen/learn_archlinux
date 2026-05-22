# Research: sources/base-system/bash/m4/intl-thread-locale.m4

- Source path: sources/base-system/bash/m4/intl-thread-locale.m4
- Size: 8078 bytes
- Lines: 219
- File type: M4 macro processor script text, ASCII text

## Purpose
Evaluates thread-locale (`locale_t`/`uselocale`) quality, detects fake/nameless locale models, and sets enhancement flags.

## Important symbols/config
- Primary macros: gt_INTL_THREAD_LOCALE_NAME,gt_FUNC_USELOCALE
- AC_REQUIRE dependencies: AC_CANONICAL_HOST,AC_USE_SYSTEM_EXTENSIONS
- Checks (AC_CHECK_*): FUNCS:getlocalename_l,FUNCS_ONCE:uselocale HEADERS_ONCE:xlocale.h
- Cache variables: gt_cv_func_uselocale_works,gt_cv_func_uselocale_works=no gt_cv_func_uselocale_works=yes,gt_cv_locale_fake gt_cv_locale_fake=no,gt_cv_locale_fake=yes gt_cv_locale_solaris114,gt_cv_locale_solaris114=no gt_cv_locale_solaris114=yes
- Defines (AC_DEFINE*): HAVE_FAKE_LOCALES,HAVE_GOOD_USELOCALE HAVE_NAMELESS_LOCALES,HAVE_SOLARIS114_LOCALES HAVE_WORKING_USELOCALE,LOCALENAME_ENHANCE_LOCALE_FUNCS
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_CANONICAL_HOST,AC_USE_SYSTEM_EXTENSIONS

## Integration role
Directly influences localename and locale override strategy inside gettext/intl on OpenBSD, Solaris, AIX, and others.

## Risks
- Complex runtime probes plus guessed fallbacks can enable unsafe locale APIs or disable valid ones on niche platforms.

## Study notes
Focus on `gt_good_uselocale`, `gt_fake_locales`, and `LOCALENAME_ENHANCE_LOCALE_FUNCS` when locale behavior is inconsistent.
