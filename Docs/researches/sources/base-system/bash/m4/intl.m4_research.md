# Research: sources/base-system/bash/m4/intl.m4

- Source path: sources/base-system/bash/m4/intl.m4
- Size: 11478 bytes
- Lines: 295
- File type: M4 macro processor script text, ASCII text

## Purpose
Configures prerequisites for building/using the `intl` subdirectory, including type checks, thread locks, iconv, bison, and Windows-specific knobs.

## Important symbols/config
- Primary macros: AM_INTL_SUBDIR,gt_INTL_SUBDIR_CORE gt_GL_ATTRIBUTE
- AC_REQUIRE dependencies: AC_CANONICAL_HOST,AC_C_FLEXIBLE_ARRAY_MEMBER AC_C_INLINE,AC_FUNC_ALLOCA AC_FUNC_MMAP,AC_PROG_CC AC_PROG_INSTALL,AC_PROG_MKDIR_P AC_PROG_RANLIB,AC_TYPE_LONG_LONG_INT AC_TYPE_SIZE_T,gl_AC_HEADER_INTTYPES_H gl_AC_HEADER_STDINT_H,gl_AC_TYPE_UINTMAX_T gl_EXTERN_INLINE,gl_FCNTL_O_FLAGS gl_LOCALE_H_DEFAULTS,gl_LOCK gl_VISIBILITY,gl_XSIZE gt_GLIBC2,gt_GL_ATTRIBUTE gt_INTDIV0,gt_INTL_MACOSX gt_INTL_SUBDIR_CORE,gt_INTL_THREAD_LOCALE_NAME gt_PRINTF_POSIX,gt_TYPE_INTMAX_T gt_TYPE_WCHAR_T,gt_TYPE_WINT_T
- Checks (AC_CHECK_*): DECLS:_snprintf, _snwprintf,DECLS:feof_unlocked, fgets_unlocked DECLS:getc_unlocked,FUNCS:localeconv HEADERS:features.h stddef.h stdlib.h string.h,HEADERS:inttypes.h unistd.h sys/param.h TOOL:AR,TOOL:WINDRES TYPE:ptrdiff_t
- Cache variables: none
- Defines (AC_DEFINE*): HAVE_BUILTIN_EXPECT,ptrdiff_t
- Substitutions (AC_SUBST): AR,ARFLAGS ENHANCE_LOCALE_FUNCS,HAVE_ASPRINTF HAVE_NEWLOCALE,HAVE_POSIX_PRINTF HAVE_SNPRINTF,HAVE_WPRINTF INTL_DEFAULT_VERBOSITY,WOE32 WOE32DLL

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_CANONICAL_HOST,AC_C_FLEXIBLE_ARRAY_MEMBER AC_C_INLINE,AC_FUNC_ALLOCA AC_FUNC_MMAP,AC_PROG_CC AC_PROG_INSTALL,AC_PROG_MKDIR_P AC_PROG_RANLIB,AC_TYPE_LONG_LONG_INT AC_TYPE_SIZE_T,gl_AC_HEADER_INTTYPES_H gl_AC_HEADER_STDINT_H,gl_AC_TYPE_UINTMAX_T gl_EXTERN_INLINE,gl_FCNTL_O_FLAGS gl_LOCALE_H_DEFAULTS,gl_LOCK gl_VISIBILITY,gl_XSIZE gt_GLIBC2,gt_GL_ATTRIBUTE gt_INTDIV0,gt_INTL_MACOSX gt_INTL_SUBDIR_CORE,gt_INTL_THREAD_LOCALE_NAME gt_PRINTF_POSIX,gt_TYPE_INTMAX_T gt_TYPE_WCHAR_T,gt_TYPE_WINT_T

## Integration role
Core glue between gettext macros and libintl source tree; sets many substitution vars consumed by intl makefiles and C sources.

## Risks
- Large dependency fan-in means ordering matters; missing early macro calls can produce subtle header or threading misconfiguration.

## Study notes
Trace `AM_INTL_SUBDIR` and `gt_INTL_SUBDIR_CORE` expansions together when generated `config.h`/Makefile values look inconsistent.
