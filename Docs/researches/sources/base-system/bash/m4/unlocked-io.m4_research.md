# Research: sources/base-system/bash/m4/unlocked-io.m4

- Source path: sources/base-system/bash/m4/unlocked-io.m4
- Size: 1064 bytes
- Lines: 31
- File type: M4 macro processor script text, ASCII text

## Purpose
Checks declarations of unlocked stdio functions and ensures system extensions are enabled before probing.

## Important symbols/config
- Primary macros: BASH_FUNC_UNLOCKED_IO
- AC_REQUIRE dependencies: AC_USE_SYSTEM_EXTENSIONS
- Checks (AC_CHECK_*): DECLS_ONCE:clearerr_unlocked,DECLS_ONCE:feof_unlocked DECLS_ONCE:ferror_unlocked,DECLS_ONCE:fflush_unlocked DECLS_ONCE:fgets_unlocked,DECLS_ONCE:fputc_unlocked DECLS_ONCE:fputs_unlocked,DECLS_ONCE:fread_unlocked DECLS_ONCE:fwrite_unlocked,DECLS_ONCE:getc_unlocked DECLS_ONCE:getchar_unlocked,DECLS_ONCE:putc_unlocked DECLS_ONCE:putchar_unlocked
- Cache variables: none
- Defines (AC_DEFINE*): none
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_USE_SYSTEM_EXTENSIONS

## Integration role
Lets Bash/intl code opportunistically use unlocked I/O APIs when declared by libc headers.

## Risks
- Declaration checks do not guarantee semantic thread-safety or performance characteristics across libc variants.

## Study notes
Use declaration macros rather than assuming function availability by platform name.
