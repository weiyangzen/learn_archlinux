# Research: sources/base-system/bash/lib/readline/posixtime.h

## Purpose
Time API compatibility wrapper for `time.h`/`sys/time.h`, plus helper macros and `getnow()`.

## Important Symbols / Config
- Fallback definitions for `CLK_TCK`, `struct timeval`, `gettimeofday` prototype.
- Inline `getnow()` uses `gettimeofday` for current seconds.
- Timer utility macros: `timerclear`, `timerisset`, `timercmp`, `timerisunset`, `timerset`.
- Conversion helpers: `TIMEVAL_TO_TIMESPEC`, `TIMESPEC_TO_TIMEVAL`.

## Dependencies
- `config.h` probes (`HAVE_SYS_TIME_H`, `HAVE_TIMEVAL`, `HAVE_GETTIMEOFDAY`, etc.).

## Integration Role
Feeds timeout/scheduling paths in input and event processing.

## Risks
- Fallback struct/prototype declarations can conflict with exotic system headers if probes are wrong.

## Study Notes
- `getnow()` standardizes time retrieval across the codebase.
