# File Research: sources/base-system/bash/lib/sh/zwrite.c

## Purpose
Robust write helper that retries interrupted writes and handles partial writes.

## Important Symbols/Config
- `zwrite(int fd, char *buf, size_t nb)`
- Retries on `EINTR`; tolerates up to 3 zero-length writes

## Dependencies
- System `write`, `errno`

## Integration Role
Used by fd-output utilities (e.g., `zcatfd`) to normalize write behavior under signal interruptions.

## Risks
- Returns `int` while handling `size_t`; very large writes could exceed `int` range semantics.

## Study Notes
Return value is bytes written (or `-1`), not POSIX `ssize_t` style signature.
