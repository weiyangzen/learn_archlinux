# Research: sources/base-system/bash/lib/intl/setlocale_null.c

## Purpose
Implements thread-safe locale-name queries (`setlocale(category, NULL)` equivalent) with explicit caller buffers and optional locking.

## Important Symbols / Config
- Public APIs: `setlocale_null_r`, `setlocale_null`.
- Internal worker: `setlocale_null_unlocked` (+ Android fallback helper).
- Conditional lock wrapper `setlocale_null_with_lock` using Windows/POSIX/C11 APIs via `gl_get_setlocale_null_lock`.
- Buffer sizing behavior aligns with constants in `setlocale_null.h`; returns `EINVAL`/`ERANGE`/0.

## Dependencies
- `setlocale_null.h`, system locale/thread APIs, and lock-provider TU `setlocale-lock.c`.
- Macro controls for thread-safety assumptions (`SETLOCALE_NULL_ALL_MTSAFE`, `SETLOCALE_NULL_ONE_MTSAFE`).

## Integration Role
Safe query primitive used where plain `setlocale(..., NULL)` is not reliably thread-safe.

## Risks / Edge Cases
- Correctness depends on project-wide discipline: all threads must avoid unsafe concurrent locale operations.
- Truncation behavior on small buffers requires caller checking of return code.
- Category-index mapping in static-buffer path must stay synchronized with available `LC_*` macros.

## Study Notes
- Prefer `setlocale_null_r` in new code for explicit error handling and deterministic storage.
