# Research: sources/base-system/bash/lib/sh/fpurge.c

## Purpose
Portable implementation of `fpurge(3)` to discard pending stdio buffer contents across differing libc internals.

## Important symbols/config
- Provides `fpurge(FILE *fp)` when missing.
- Contains multiple struct-layout branches for BSD-derived stdio internals and glibc extensions (`stdio_ext.h`).
- Resets read/write counters and ungetc buffers based on detected libc flavor.

## Dependencies
- libc-specific internal FILE representations (compile-time conditional maze).

## Integration role
Used where Bash needs deterministic clearing of stream buffers independent of host libc API completeness.

## Risks
- Fragile against libc internal struct changes.
- Portability complexity is high; wrong branch can corrupt stream state.

## Study notes
This is a classic low-level compatibility shim: powerful but maintenance-heavy due to private ABI assumptions.
