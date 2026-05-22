# Research: sources/base-system/bash/m4/po.m4

- Source path: sources/base-system/bash/m4/po.m4
- Size: 19009 bytes
- Lines: 454
- File type: M4 macro processor script text, ASCII text, with very long lines (603)

## Purpose
Configures PO subdirectory tooling (`msgfmt`, `xgettext`, `msgmerge`) and generates per-language makefile data.

## Important symbols/config
- Primary macros: AM_PO_SUBDIRS,AM_POSTPROCESS_PO_MAKEFILE AM_XGETTEXT_OPTION_INIT,AM_XGETTEXT_OPTION
- AC_REQUIRE dependencies: AC_PROG_INSTALL,AC_PROG_MAKE_SET AC_PROG_MKDIR_P,AC_PROG_SED AM_NLS,AM_XGETTEXT_OPTION_INIT
- Checks (AC_CHECK_*): none
- Cache variables: none
- Defines (AC_DEFINE*): none
- Substitutions (AC_SUBST): GMSGFMT_015,MSGMERGE_FOR_MSGFMT_OPTION XGETTEXT_015,XGETTEXT_EXTRA_OPTIONS

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_PROG_INSTALL,AC_PROG_MAKE_SET AC_PROG_MKDIR_P,AC_PROG_SED AM_NLS,AM_XGETTEXT_OPTION_INIT

## Integration role
Owns translation catalog build/install matrix and postprocessing for multiple output formats (`.gmo`, Qt, Java, C# etc.).

## Risks
- Heavy shell/sed generation logic is sensitive to path quoting and locale files; tool version mismatches degrade silently.

## Study notes
For catalog generation issues, inspect generated `POTFILES`, `CATALOGS`, and `XGETTEXT_EXTRA_OPTIONS` expansion.
