# File Research: sources/base-system/bash/lib/sh/strnlen.c

## Purpose
Fallback `strnlen` for platforms without libc support.

## Important Symbols/Config
- `strnlen(const char *s, size_t maxlen)`
- Compiled only under `!HAVE_STRNLEN`.

## Dependencies
- Minimal C runtime and portability headers.

## Integration Role
Ensures bounded length scans are available to other shell code.

## Risks
- None notable beyond standard C pointer validity assumptions.

## Study Notes
Simple linear scan; performance is predictable and portable.
