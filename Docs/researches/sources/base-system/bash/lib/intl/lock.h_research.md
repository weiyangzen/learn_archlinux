# Research: sources/base-system/bash/lib/intl/lock.h

## Purpose
Cross-platform synchronization abstraction header for libintl/gnulib: normal locks, rwlocks, recursive locks, and once primitives.

## Important Symbols / Config
- Type families and macros: `gl_lock_t`, `gl_rwlock_t`, `gl_recursive_lock_t`, `gl_once_t`.
- API pairs:
  - low-level error-returning (`glthread_*`)
  - high-level abort-on-error (`gl_lock_*`, `gl_rwlock_*`, etc.).
- Thread backend selectors:
  - ISO C threads (`USE_ISOC_THREADS` / hybrid)
  - POSIX threads (`USE_POSIX_THREADS`, weak references, `pthread_in_use()` detection)
  - Windows threads wrappers (`windows-mutex.h`, `windows-rwlock.h`, etc.)
  - no-thread dummy no-op backend.

## Dependencies
- `config.h` feature macros via inclusion chain.
- Optional pthread, threads.h, Win32 glue headers.

## Integration Role
Defines the single synchronization API layer consumed across intl sources, insulating code from backend-specific primitives.

## Risks
- Macro-heavy API can hide control flow and complicate debugging.
- Weak pthread detection logic depends on toolchain/linker behavior.
- ABI/semantics vary by backend; subtle differences may surface under edge contention.

## Study Notes
- Includes explicit runtime-detection support for platforms where pthread availability may differ at load time.
- Documents usage patterns and matching init/lock/unlock/destroy lifecycle clearly at top of file.
