# Research: sources/base-system/bash/lib/malloc/xmalloc.c

## Purpose
Fail-fast wrappers around allocation APIs that abort the process on OOM.

## Important Symbols / Config
- Helpers: `xmalloc`, `xrealloc`, `xfree`.
- Error path: `memory_error_and_abort()` prints to stderr then `exit(2)`.

## Dependencies
Uses libc `malloc/realloc/free`, stdio, stdlib headers.

## Integration Role
Shared utility for callers that prefer immediate termination over propagating allocation failures.

## Risks
- Hard process exit may be undesirable in library contexts.
- Error reporting is fixed English stderr string, no recovery hooks.

## Study Notes
This file is independent of most custom allocator internals; it wraps whichever allocator is linked.
