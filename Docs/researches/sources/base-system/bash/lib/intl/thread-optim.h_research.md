# Research: sources/base-system/bash/lib/intl/thread-optim.h

## Purpose
Defines a lightweight multithreading check macro used to skip lock overhead in known single-threaded execution.

## Important Symbols / Config
- Macro API: `gl_multithreaded()`.
- On glibc >= 2.32 (`<sys/single_threaded.h>`): expands to `!__libc_single_threaded`.
- Fallback: always `1` (assume multithreaded).

## Dependencies
- Feature test macro `HAVE_SYS_SINGLE_THREADED_H`.

## Integration Role
Micro-optimization helper for lock-heavy code paths where single-thread startup performance matters.

## Risks / Edge Cases
- Caller must avoid creating threads between `gl_multithreaded()` evaluation and conditional lock usage.
- Not valid for inter-process synchronization locks.

## Study Notes
- Header comments clearly define safe usage pattern and constraints.
