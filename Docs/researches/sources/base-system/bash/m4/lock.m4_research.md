# Research: sources/base-system/bash/m4/lock.m4

- Source path: sources/base-system/bash/m4/lock.m4
- Size: 1567 bytes
- Lines: 47
- File type: M4 macro processor script text, ASCII text

## Purpose
Configures lock primitive availability from thread library, including rwlock and recursive mutex support defines.

## Important symbols/config
- Primary macros: gl_LOCK,gl_PREREQ_LOCK
- AC_REQUIRE dependencies: gl_THREADLIB
- Checks (AC_CHECK_*): TYPE:pthread_rwlock_t
- Cache variables: none
- Defines (AC_DEFINE*): HAVE_PTHREAD_MUTEX_RECURSIVE,HAVE_PTHREAD_RWLOCK
- Substitutions (AC_SUBST): none

## Dependencies
- Relies on standard Autoconf test primitives and gnulib/gettext macro layers visible in AC_REQUIRE and check invocations.
- Direct dependency surface in this file: gl_THREADLIB

## Integration role
Prerequisite for glthread lock implementation used by intl and other gnulib synchronized code.

## Risks
- Feature presence does not always equal correctness on old OS releases; macro includes explicit FreeBSD/macOS caveats.

## Study notes
Pair with `pthread_rwlock_rdlock.m4` and threadlib results when lock behavior/regressions appear.
