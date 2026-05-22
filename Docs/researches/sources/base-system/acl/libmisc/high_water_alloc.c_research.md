# Research: sources/base-system/acl/libmisc/high_water_alloc.c

## Purpose
Provides `__acl_high_water_alloc`, a reusable grow-only buffer allocator that rounds allocations to fixed chunks to reduce frequent reallocations.

## Important symbols/config
- `int __acl_high_water_alloc(void **buf, size_t *bufsize, size_t newsize)`
- `CHUNK_SIZE` set to `256` bytes.
- Allocation policy: if `newsize` exceeds current `*bufsize`, round up to next 256-byte boundary and call `realloc`.
- Return contract:
  - `0` on success (including no-op when existing buffer is large enough)
  - `1` on allocation failure

## Dependencies
- Standard C: `realloc` from `<stdlib.h>`.
- Declared in local `misc.h`; consumed by multiple helpers (`next_line`, `quote`).

## Integration role
Core utility for amortized buffer growth in this library; centralizes allocation behavior and error convention.

## Risks
- Nonstandard error code style (`1` vs typical `-1`/`errno`) requires callers to follow this specific contract.
- Potential integer rounding edge case if `newsize` is near `SIZE_MAX` (overflow not explicitly guarded).

## Study notes
- Behavior is intentionally monotonic for buffer capacity (never shrinks), suitable for static reusable buffers.
- Callers must preserve both pointer and size state across invocations.
