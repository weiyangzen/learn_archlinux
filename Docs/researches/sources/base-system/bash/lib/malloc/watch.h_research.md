# Research: sources/base-system/bash/lib/malloc/watch.h

## Purpose
Defines watchpoint event constants and checker prototype for allocator watch subsystem.

## Important Symbols / Config
- Guarded by `MALLOC_WATCH`.
- Event constants: `W_ALLOC`, `W_FREE`, `W_REALLOC`, `W_RESIZED`.
- Exposes `_malloc_nwatch` and `_malloc_ckwatch(...)`.

## Dependencies
Includes `imalloc.h` for `PTR_T`.

## Integration Role
Shared contract between `malloc.c` call sites and `watch.c` implementation.

## Risks
Minimal; correctness depends on consistent event usage by allocator code.

## Study Notes
Tiny header; semantic meaning of events is implemented entirely in `watch.c`.
