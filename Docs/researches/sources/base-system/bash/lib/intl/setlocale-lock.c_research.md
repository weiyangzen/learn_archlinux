# Research: sources/base-system/bash/lib/intl/setlocale-lock.c

## Purpose
Provides a process-global lock accessor used by `setlocale_null` helpers to make locale queries thread-safe on platforms where needed.

## Important Symbols / Config
- Exported function: `gl_get_setlocale_null_lock()`.
- Per-platform lock types:
  - Windows: `CRITICAL_SECTION` with lazy init guard.
  - POSIX: `pthread_mutex_t` static initializer.
  - C11 threads: `mtx_t` initialized via `call_once`.
- Build-time omit path: `OMIT_SETLOCALE_LOCK`.

## Dependencies
- Depends on platform threading APIs and `windows-initguard.h` on Windows.
- Linked with `setlocale_null.c` which imports this symbol.

## Integration Role
Centralizes lock object so static-link scenarios keep a single authoritative lock instance.

## Risks / Edge Cases
- Incorrect platform macro configuration can break ABI/import expectations.
- Windows import shim section handles non-MSVC link behavior; fragile if toolchain assumptions change.

## Study Notes
- This file intentionally exists as separate TU to avoid duplicate lock instances.
