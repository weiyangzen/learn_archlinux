# Research: sources/base-system/bash/m4/gettext.m4

- Source path: sources/base-system/bash/m4/gettext.m4
- Size: 14665 bytes
- Lines: 390
- File type: M4 macro processor script text, ASCII text

## Purpose
Implements Bash-adapted GNU gettext selection flow (`BASH_GNU_GETTEXT`) across libc gettext, external libintl, or included intl.

## Important symbols/config
- Primary macros: BASH_GNU_GETTEXT,AM_GNU_GETTEXT_NEED AM_GNU_GETTEXT_VERSION,AM_GNU_GETTEXT_REQUIRE_VERSION
- AC_REQUIRE dependencies: AC_LIB_PREPARE_PREFIX,AC_LIB_RPATH AM_ICONV_LINKFLAGS_BODY,AM_INTL_SUBDIR AM_NLS,AM_PO_SUBDIRS
- Checks (AC_CHECK_*): none
- Cache variables: none
- Defines (AC_DEFINE*): ENABLE_NLS,HAVE_DCGETTEXT HAVE_GETTEXT
- Substitutions (AC_SUBST): BUILD_INCLUDED_LIBINTL,CATOBJEXT INTLLIBS,LIBINTL LTLIBINTL,POSUB USE_INCLUDED_LIBINTL

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_LIB_PREPARE_PREFIX,AC_LIB_RPATH AM_ICONV_LINKFLAGS_BODY,AM_INTL_SUBDIR AM_NLS,AM_PO_SUBDIRS

## Integration role
Top-level NLS orchestrator wiring `po`, `intl`, iconv, lib-prefix/rpath, and exported variables (`LIBINTL`, `POSUB`, etc.).

## Risks
- Complex branch matrix plus cache variables can hide wrong source selection; mixing libintl/libiconv/thread libs is error-prone on cross or hybrid environments.

## Study notes
Debug by tracing `gt_use_preinstalled_gnugettext`, `USE_INCLUDED_LIBINTL`, and `LIBINTL` in `config.log` alongside `ENABLE_NLS`.
