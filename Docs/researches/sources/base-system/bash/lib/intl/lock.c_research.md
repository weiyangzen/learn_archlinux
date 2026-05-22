# Research: sources/base-system/bash/lib/intl/lock.c

## Purpose
Implements portable lock primitives declared in `lock.h` for C11 threads and POSIX threads, including rwlocks, recursive locks, and once-execution helpers.

## Important Symbols / Config
- C11 paths: `glthread_lock_*`, `glthread_rwlock_*`, `glthread_recursive_lock_*` using `mtx_t`/`cnd_t`.
- POSIX paths:
  - `glthread_rwlock_init_for_glibc()` workaround for glibc rwlock writer-preference bug context.
  - `*_multithreaded` fallbacks when static initializers or native primitives are limited.
  - Manual writer-preference rwlock algorithm (`runcount`, waiting reader/writer queues).
  - Recursive lock fallback for platforms lacking native recursive mutexes.
- Once logic: `glthread_once_singlethreaded()` plus `glthread_once_multithreaded()` ENOSYS fallback.

## Dependencies
- `lock.h` compile-time feature matrix.
- POSIX `pthread_*` and/or C11 `<threads.h>`.

## Integration Role
Runtime implementation backing all intl synchronization wrappers used by alias tables, locale caches, and log helpers.

## Risks
- Many feature-branch combinations increase platform test burden.
- Writer-preference policy can increase reader latency under write-heavy contention.
- One-byte trick in single-thread once emulation is subtle and ABI-sensitive to `pthread_once_t` representation assumptions.

## Study Notes
- Code is deliberately defensive with error propagation (`EINVAL`, `EAGAIN`, `ENOMEM`, etc.) rather than aborting directly; abort wrappers live in `lock.h` macros.
