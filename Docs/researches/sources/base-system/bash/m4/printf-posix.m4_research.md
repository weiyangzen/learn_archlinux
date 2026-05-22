# Research: sources/base-system/bash/m4/printf-posix.m4

- Source path: sources/base-system/bash/m4/printf-posix.m4
- Size: 1581 bytes
- Lines: 48
- File type: M4 macro processor script text, ASCII text

## Purpose
Runtime-checks whether `printf` supports positional (`%2$d`) formats and sets `HAVE_POSIX_PRINTF`.

## Important symbols/config
- Primary macros: gt_PRINTF_POSIX
- AC_REQUIRE dependencies: AC_PROG_CC
- Checks (AC_CHECK_*): none
- Cache variables: gt_cv_func_printf_posix,gt_cv_func_printf_posix="guessing no" gt_cv_func_printf_posix="guessing yes",gt_cv_func_printf_posix=no gt_cv_func_printf_posix=yes
- Defines (AC_DEFINE*): HAVE_POSIX_PRINTF
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_PROG_CC

## Integration role
Controls intl formatting compatibility assumptions for translated format strings.

## Risks
- Cross-compiles rely on heuristics for some OS families; false positives can trigger runtime formatting failures.

## Study notes
Use `gt_cv_func_printf_posix` and host-guess branch in `config.log` to explain formatting anomalies.
