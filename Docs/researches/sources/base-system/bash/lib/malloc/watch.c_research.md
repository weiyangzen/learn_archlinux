# Research: sources/base-system/bash/lib/malloc/watch.c

## Purpose
Address watchpoint subsystem that emits warnings when specific pointers are allocated, freed, or reallocated.

## Important Symbols / Config
- Internal list capacity: `WATCH_MAX = 32`.
- State: `_malloc_nwatch`, `_malloc_watch_list[]` (under `MALLOC_WATCH`).
- Event checker: `_malloc_ckwatch(addr,file,line,type,data)`.
- Public controls: `malloc_watch(addr)`, `malloc_unwatch(addr)`.
- Event labels map to `W_ALLOC`, `W_FREE`, `W_REALLOC`, `W_RESIZED`.

## Dependencies
Includes `watch.h` and `imalloc.h`; invoked from `malloc.c` paths.

## Integration Role
Targeted debug mechanism for suspicious pointers without full tracing.

## Risks
- Fixed small watch list; oldest entry evicted when full.
- Linear scans on each event (acceptable for debug, not for heavy production tracing).

## Study Notes
`malloc_unwatch(NULL)` clears all watchpoints and returns `NULL` by design.
