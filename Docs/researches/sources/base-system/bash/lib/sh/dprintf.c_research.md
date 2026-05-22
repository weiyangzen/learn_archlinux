# Research: sources/base-system/bash/lib/sh/dprintf.c

## Purpose
Fallback implementation of `dprintf(3)` using stdio when libc lacks it.

## Important symbols/config
- `dprintf(int fd, const char *format, ...)`:
  - `dup(fd)` then `fdopen(..., "w")`.
  - writes with `vfprintf`, `fflush`, `fclose`.

## Dependencies
- `dup`, `fdopen`, `vfprintf`, `close`, `fclose`.

## Integration role
Provides descriptor-targeted formatted output for portability environments without native `dprintf`.

## Risks
- Return value ignores `fclose` result (`r2` computed but not used).
- stdio buffering semantics may differ from native `dprintf` edge behavior.

## Study notes
Simple compatibility shim; correctness mostly delegated to libc stdio stack.
