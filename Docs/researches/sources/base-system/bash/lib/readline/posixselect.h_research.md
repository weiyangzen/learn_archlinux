# Research: sources/base-system/bash/lib/readline/posixselect.h

## Purpose
Provides consistent `select`-related includes and microsecond-to-`timeval` helpers.

## Important Symbols / Config
- Conditional `HAVE_SELECT` inference when `FD_SET` exists.
- Includes `posixtime.h` when needed for `struct timeval`.
- Constants/macros: `USEC_PER_SEC`, `USEC_TO_TIMEVAL(us, tv)`.

## Dependencies
- `config.h` feature probes and system headers (`sys/select.h`).

## Integration Role
Supports timeout/input-queue code paths in Readline input handling.

## Risks
- Macro-based inference may mis-detect unusual libc environments.

## Study Notes
- Small but central in timeout portability; often indirectly included.
