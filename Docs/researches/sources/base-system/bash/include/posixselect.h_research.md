# Research: sources/base-system/bash/include/posixselect.h

## Purpose
Wrapper around `select(2)` availability and time conversion helpers for microsecond timeouts.

## Important Symbols / Config
- Include guard: `_POSIXSELECT_H_`.
- Infers `HAVE_SELECT` when `FD_SET` exists (non-Windows fallback).
- Includes `posixtime.h` where needed to ensure `struct timeval` availability.
- Optional include: `<sys/select.h>`.
- Constants/macros:
  - `USEC_PER_SEC` (1,000,000)
  - `USEC_TO_TIMEVAL(us, tv)`

## Dependencies
- `HAVE_SELECT`, `HAVE_SYS_SELECT_H`, `M_UNIX`, `_WIN32` feature/platform macros.
- Depends on `posixtime.h` abstraction.

## Integration Role
Common include for timeout/select code paths (including timer facilities) with consistent timeval conversion.

## Risks
- `HAVE_SELECT` inference from `FD_SET` is heuristic and may not fully guarantee API behavior.

## Study Notes
- Tight coupling with Bash’s time wrapper layer avoids repeated system-header order issues.
