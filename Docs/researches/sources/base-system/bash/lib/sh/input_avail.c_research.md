# Research: sources/base-system/bash/lib/sh/input_avail.c

## Purpose
Checks read-availability on file descriptors and optionally blocks until N bytes become available.

## Important symbols/config
- `input_avail(int fd)`:
  - nonblocking `select` when available; else `ioctl(FIONREAD)` fallback.
- `nchars_avail(int fd, int nchars)`:
  - loops with `pselect/select` and optional `FIONREAD` threshold checking.
  - attempts SIGCHLD-safe blocking pattern.

## Dependencies
- `select`/`pselect`, `ioctl(FIONREAD)`, signal mask APIs.

## Integration role
Supports shell I/O wait logic where Bash must avoid blocking reads or coordinate readiness.

## Risks
- Semantics vary by compile path (`select` vs `FIONREAD` vs none).
- Signal-mask choreography is subtle and platform-sensitive.

## Study notes
Returns conventions differ: `input_avail` returns count/boolean-ish; `nchars_avail` returns status code.
