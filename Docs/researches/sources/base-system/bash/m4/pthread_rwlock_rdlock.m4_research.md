# Research: sources/base-system/bash/m4/pthread_rwlock_rdlock.m4

- Source path: sources/base-system/bash/m4/pthread_rwlock_rdlock.m4
- Size: 6963 bytes
- Lines: 185
- File type: M4 macro processor script text, ASCII text

## Purpose
Determines whether `pthread_rwlock_rdlock` prefers waiting writers over readers and defines corresponding capability macro.

## Important symbols/config
- Primary macros: gl_PTHREAD_RWLOCK_RDLOCK_PREFER_WRITER
- AC_REQUIRE dependencies: AC_CANONICAL_HOST,gl_THREADLIB_EARLY
- Checks (AC_CHECK_*): none
- Cache variables: gl_cv_pthread_rwlock_rdlock_prefer_writer,gl_cv_pthread_rwlock_rdlock_prefer_writer=no gl_cv_pthread_rwlock_rdlock_prefer_writer=yes
- Defines (AC_DEFINE*): HAVE_PTHREAD_RWLOCK_RDLOCK_PREFER_WRITER
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: AC_CANONICAL_HOST,gl_THREADLIB_EARLY

## Integration role
Influences lock fairness assumptions in glthread lock implementation.

## Risks
- Cross-build guesses by OS/libc can be wrong; fairness semantics vary even within POSIX implementations.

## Study notes
Consult this macro when diagnosing starvation or lock ordering behavior differences across platforms.
