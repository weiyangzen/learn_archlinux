# Research: sources/base-system/bash/include/unlocked-io.h

## Purpose
Redirects standard stdio operations to faster non-thread-safe `*_unlocked` variants when available, while preserving compatibility fallbacks.

## Important Symbols / Config
- Include guard: `UNLOCKED_IO_H`.
- Includes `<stdio.h>`.
- Macro remaps for many APIs (`clearerr`, `feof`, `ferror`, `fflush`, `fgets`, `fputc`, `fputs`, `fread`, `fwrite`, `getc`, `getchar`, `putc`, `putchar`) based on `HAVE_DECL_*_UNLOCKED` probes.
- Defines missing unlocked forms as aliases to locked equivalents.
- Neutralizes stdio locking calls:
  - `flockfile(x) -> ((void) 0)`
  - `ftrylockfile(x) -> 0`
  - `funlockfile(x) -> ((void) 0)`

## Dependencies
- Configure-time declaration probes for unlocked functions.

## Integration Role
Performance optimization layer for Bash’s effectively single-threaded runtime.

## Risks
- Unsafe in multithreaded contexts if reused outside Bash assumptions.
- Global macro remapping can surprise external/embedded consumers if include scope is broad.

## Study Notes
- Adapted from gnulib; intentionally trades thread-safety for throughput.
