# Research: sources/base-system/bash/include/ocache.h

## Purpose
Defines a lightweight macro-based object cache for reusable heap-allocated objects to reduce allocation churn.

## Important Symbols / Config
- Include guard: `_OCACHE_H_`.
- Cache struct: `sh_obj_cache_t { PTR_T data; int cs; int nc; }`.
- API macros:
  - `ocache_create`, `ocache_destroy`, `ocache_flush`
  - `ocache_alloc`, `ocache_free`
- `OC_MEMSET` micro-optimized memset for tiny buffers (`<=32` bytes), else falls back to `memset`.
- `ocache_free` scrubs object bytes with `0xdf` before caching.

## Dependencies
- Expects `xmalloc`/`xfree` and `memset` to be available in including context.
- Uses `PTR_T` convention.

## Integration Role
Reusable allocator/cache helper likely used by high-frequency parser/execution data structures.

## Risks
- Macro API can hide side effects and type assumptions.
- Not thread-safe.
- Scrubbing value `0xdf` is debug-oriented, not secure erase.

## Study Notes
- Designed for small fixed-size object pools; no eviction policy beyond simple capacity cap.
