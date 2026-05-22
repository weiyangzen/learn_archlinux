# Research: sources/base-system/bash/m4/stat-time.m4

- Source path: sources/base-system/bash/m4/stat-time.m4
- Size: 2254 bytes
- Lines: 61
- File type: M4 macro processor script text, ASCII text

## Purpose
Detects available `struct stat` timestamp field variants and whether `st_atim` is `struct timespec`.

## Important symbols/config
- Primary macros: BASH_STAT_TIME
- AC_REQUIRE dependencies: AC_C_INLINE
- Checks (AC_CHECK_*): HEADERS_ONCE:sys/time.h,MEMBERS:struct stat.st_atim.st__tim.tv_nsec MEMBERS:struct stat.st_atim.tv_nsec,MEMBERS:struct stat.st_atimensec MEMBERS:struct stat.st_atimespec.tv_nsec
- Cache variables: ac_cv_typeof_struct_stat_st_atim_is_struct_timespec,ac_cv_typeof_struct_stat_st_atim_is_struct_timespec=no ac_cv_typeof_struct_stat_st_atim_is_struct_timespec=yes
- Defines (AC_DEFINE*): TYPEOF_STRUCT_STAT_ST_ATIM_IS_STRUCT_TIMESPEC
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_C_INLINE

## Integration role
Bash-specific stat/time portability shim for filesystem timestamp handling.

## Risks
- Field availability differs by feature-test macros and OS; compile-time member checks may not match all target libc modes.

## Study notes
Use resulting member macros to select correct timestamp accessor path in Bash sources.
