# Research: sources/base-system/bash/lib/readline/xmalloc.c

## Purpose
Provides allocation wrappers (`xmalloc`, `xrealloc`) that fail-fast with error output and process exit when memory allocation fails.

## Important symbols and config
- Internal helper: `memory_error_and_abort` prints `"<func>: out of virtual memory"` and exits with status `2`.
- APIs: `xmalloc(size_t)`, `xrealloc(void *, size_t)`.

## Dependencies
- Standard libc allocation (`malloc`, `realloc`) and `stdio` for error output.
- Public declarations in `xmalloc.h`.

## Integration role
Acts as the default allocator contract for Readline internals, allowing callers to omit repetitive null checks and assume allocation success or immediate termination.

## Risks
- Hard process exit on OOM may be undesirable for embedders wanting recovery.
- Error path writes to `stderr`; in constrained environments this may not be ideal.

## Study notes
- Straightforward implementation; behavior contract (abort-on-failure) is the important part.
