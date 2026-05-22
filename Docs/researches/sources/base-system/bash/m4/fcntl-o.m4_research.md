# Research: sources/base-system/bash/m4/fcntl-o.m4

- Source path: sources/base-system/bash/m4/fcntl-o.m4
- Size: 4766 bytes
- Lines: 140
- File type: M4 macro processor script text, ASCII text

## Purpose
Runtime-tests `O_NOATIME` and `O_NOFOLLOW` behavior and sets `HAVE_WORKING_O_NOATIME` / `HAVE_WORKING_O_NOFOLLOW`.

## Important symbols/config
- Primary macros: gl_FCNTL_O_FLAGS
- AC_REQUIRE dependencies: AC_CANONICAL_HOST,AC_USE_SYSTEM_EXTENSIONS
- Checks (AC_CHECK_*): FUNCS_ONCE:symlink,HEADERS_ONCE:unistd.h
- Cache variables: gl_cv_header_working_fcntl_h,gl_cv_header_working_fcntl_h=yes
- Defines (AC_DEFINE*): HAVE_WORKING_O_NOATIME,HAVE_WORKING_O_NOFOLLOW
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_CANONICAL_HOST,AC_USE_SYSTEM_EXTENSIONS

## Integration role
Protects security and correctness assumptions in file-opening logic that depends on these flags.

## Risks
- Cross-compiles degrade to host-based guesses; conservative `0` may disable optimizations while optimistic guesses can be unsafe.

## Study notes
Check `config.log` exit-code branches (4/64/68) to distinguish which flag failed on a target.
