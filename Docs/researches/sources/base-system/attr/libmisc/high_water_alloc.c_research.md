# Research: sources/base-system/attr/libmisc/high_water_alloc.c

## Purpose
Provides `high_water_alloc`, a reusable grow-only buffer allocator for persistent scratch buffers.

## Important Symbols / Config
- `int high_water_alloc(void **buf, size_t *bufsize, size_t newsize)`:
  - grows `*buf` only when `newsize > *bufsize`.
  - rounds allocation upward in `CHUNK_SIZE` (256-byte) chunks.
  - uses `realloc`; returns `0` success, `1` allocation failure.
- `#define CHUNK_SIZE 256` in function scope.

## Dependencies
- C runtime: `realloc` from `<stdlib.h>`.
- Declared in `include/misc.h`; used by `next_line`, `quote`, `getfattr`, `setfattr`.

## Integration Role
Central memory growth primitive for tools that repeatedly parse or encode variable-length data. Reduces allocator churn by retaining the peak buffer size.

## Risks
- Caller must maintain valid `buf/bufsize` pairing; misuse can corrupt state.
- Not thread-safe when shared static buffers in callers rely on it.
- No shrink path; peak memory usage persists for process lifetime.

## Study Notes
- The “high-water” strategy is deliberate for command-line utility performance.
- Return convention (`1` on failure) differs from common `-1` errno style; callers consistently check non-zero.
