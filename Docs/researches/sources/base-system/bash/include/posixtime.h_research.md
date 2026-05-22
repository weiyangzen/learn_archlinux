# Research: sources/base-system/bash/include/posixtime.h

## Purpose
Unifies time-related includes/types/macros (`time.h`, `sys/time.h`, `gettimeofday`, `timeval/timespec` conversions) across systems.

## Important Symbols / Config
- Include guard: `_POSIXTIME_H_`.
- Includes `<sys/time.h>` conditionally and `<time.h>` unconditionally.
- Defines `CLK_TCK` fallback from `HZ` or hardcoded `60` when `sysconf(_SC_CLK_TCK)` unavailable.
- Fallback `struct timeval` and `gettimeofday` declaration when missing.
- Inline helper: `getnow()` returns current seconds via `gettimeofday`.
- Timer helper macros: `timerclear`, `timerisset`, `timercmp`, `timerisunset`, `timerset`.
- Conversion macros: `TIMEVAL_TO_TIMESPEC`, `TIMESPEC_TO_TIMEVAL`.

## Dependencies
- Feature probes: `HAVE_SYS_TIME_H`, `HAVE_SYSCONF`, `_SC_CLK_TCK`, `HAVE_TIMEVAL`, `HAVE_GETTIMEOFDAY`.

## Integration Role
Base time portability layer used by select/timer and process-time facilities.

## Risks
- Compile-time constants (e.g., `CLK_TCK=60`) may be inaccurate on unusual platforms.
- Macro-heavy conversions can obscure types and promote subtle naming errors.

## Study Notes
- `getnow()` standardizes on `gettimeofday` even when other clocks exist.
