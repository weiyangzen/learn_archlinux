# Research: sources/base-system/bash/m4/threadlib.m4

- Source path: sources/base-system/bash/m4/threadlib.m4
- Size: 24747 bytes
- Lines: 664
- File type: M4 macro processor script text, ASCII text

## Purpose
Comprehensive thread API selector covering POSIX, ISO C threads, weak-symbol strategy, and Windows fallback.

## Important symbols/config
- Primary macros: gl_ANYTHREADLIB_EARLY,gl_WEAK_SYMBOLS gl_PTHREADLIB_BODY,gl_PTHREADLIB gl_STDTHREADLIB_BODY,gl_STDTHREADLIB gl_THREADLIB_EARLY,gl_THREADLIB_EARLY_BODY gl_THREADLIB_BODY,gl_THREADLIB gl_DISABLE_THREADS,gl_AVOID_WINPTHREAD
- AC_REQUIRE dependencies: AC_CANONICAL_HOST,AC_USE_SYSTEM_EXTENSIONS gl_ANYTHREADLIB_EARLY,gl_THREADLIB_BODY gl_THREADLIB_EARLY,gl_THREADLIB_EARLY_BODY
- Checks (AC_CHECK_*): FUNCS:thrd_create,HEADER:pthread.h HEADERS_ONCE:threads.h,LIB:c_r LIB:posix4,LIB:pthread LIB:rt,LIB:stdthreads
- Cache variables: gl_cv_have_weak,gl_cv_have_weak="guessing no" gl_cv_have_weak="guessing yes",gl_cv_have_weak=maybe gl_cv_have_weak=no,gl_cv_have_weak=yes
- Defines (AC_DEFINE*): HAVE_PTHREAD_API,HAVE_WEAK_SYMBOLS PTHREAD_IN_USE_DETECTION_HARD,USE_ISOC_AND_POSIX_THREADS USE_ISOC_THREADS,USE_POSIX_THREADS USE_POSIX_THREADS_FROM_LIBC,USE_POSIX_THREADS_WEAK USE_WINDOWS_THREADS
- Substitutions (AC_SUBST): LIBMULTITHREAD,LIBPMULTITHREAD LIBPTHREAD,LIBSTDTHREAD LIBTHREAD,LIB_SCHED_YIELD LTLIBMULTITHREAD,LTLIBTHREAD

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_CANONICAL_HOST,AC_USE_SYSTEM_EXTENSIONS gl_ANYTHREADLIB_EARLY,gl_THREADLIB_BODY gl_THREADLIB_EARLY,gl_THREADLIB_EARLY_BODY

## Integration role
Central threading policy for gnulib/gettext locks, conditions, TLS, and library link flags (`LIBTHREAD`, `LIBMULTITHREAD`).

## Risks
- Highly stateful branching plus host defaults can misselect API, especially with cross builds, weak symbol edge cases, or libc transitions (e.g., glibc 2.34).

## Study notes
Debug by tracking `gl_use_threads`, `gl_threads_api`, and derived `LIB*THREAD` variables in order of macro expansion.
