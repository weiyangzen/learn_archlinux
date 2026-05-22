# Research: sources/base-system/bash/lib/malloc/mstats.h

## Purpose
Declarations and structures for allocator statistics reporting.

## Important Symbols / Config
- Guarded by `MALLOC_STATS`.
- `NBUCKETS` (must match `malloc.c`).
- `struct _malstats`: global and per-bucket counters (`nmalloc`, `nmorecore`, `nsbrk`, `bytesreq`, split/coalesce, mmap stats).
- `struct bucket_stats` plus APIs: `malloc_bucket_stats`, `malloc_stats`, `print_malloc_stats`, `trace_malloc_stats`.

## Dependencies
Includes `imalloc.h` for types/macros.

## Integration Role
Shared ABI between `malloc.c` counter producer and `stats.c` reporter.

## Risks
- Explicit comment notes lockstep dependency with `malloc.c`; mismatches would corrupt interpretation.

## Study Notes
Useful schema reference when decoding allocator telemetry output.
