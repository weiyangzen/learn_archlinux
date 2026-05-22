# File Research: sources/base-system/bash/lib/sh/zcatfd.c

## Purpose
Copies all data from one file descriptor to another using shell-safe read/write wrappers.

## Important Symbols/Config
- `zcatfd(int fd, int ofd, const char *fn)`
- Buffer size macro: `ZBUFSIZ` (default 4096)

## Dependencies
- `zread`, `zwrite`

## Integration Role
Reusable utility for streaming fd content in shell internals.

## Risks
- Minimal error reporting (`-1` only), `fn` currently unused.

## Study Notes
Behavior inherits EINTR/timeout semantics from `zread` and `zwrite`.
