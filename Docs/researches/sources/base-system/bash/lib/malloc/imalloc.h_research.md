# Research: sources/base-system/bash/lib/malloc/imalloc.h

## Purpose
Internal shared header for allocator modules, exposing feature toggles, pointer macros, fast copy/zero helpers, and signal helper prototypes.

## Important Symbols / Config
- Debug bundle: `MALLOC_DEBUG` enables `MALLOC_STATS`, `MALLOC_TRACE`, `MALLOC_REGISTER`, `MALLOC_WATCH`.
- Behavior toggles: `MALLOC_WRAPFUNCS`, `USE_LESSCORE`.
- Utility macros: `FASTCOPY`, `MALLOC_BZERO`, `MALLOC_MEMSET`, `MALLOC_MEMCPY`, `CPP_STRING`.
- Signal hooks: `_malloc_block_signals`, `_malloc_unblock_signals`.

## Dependencies
Requires `config.h` first; uses libc `memcpy/memmove/memset` and `sigset_t`.

## Integration Role
Central compile-time contract for `malloc.c`, `stats.c`, `trace.c`, `table.c`, `watch.c`.

## Risks
- Contains an apparently malformed `MALLOC_ZERO` macro (unused, syntactically suspect), suggesting dead or stale code.
- Macro-heavy optimizations can complicate debugging and portability.

## Study Notes
Feature flags here explain why many companion modules compile to no-ops unless debug/trace modes are enabled.
