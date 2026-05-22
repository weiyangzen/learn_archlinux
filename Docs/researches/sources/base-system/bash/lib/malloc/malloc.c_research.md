# Research: sources/base-system/bash/lib/malloc/malloc.c

## Purpose
Primary Bash allocator implementation: bucketed free lists, integrity guards, optional mmap/mremap paths, and debug instrumentation wrappers.

## Important Symbols / Config
- Core metadata: `union mhead` (`mh_alloc`, `mh_index`, `mh_nbytes`, guard bytes).
- Buckets: `NBUCKETS=28`, `binsizes[]`, `nextf[]`, `busy[]`, `pagebucket`, `malloc_mmap_threshold`.
- Allocation flow: `internal_malloc`, `morecore`, `pagealign`, `bsplit`, `bcoalesce`.
- Free/realloc flow: `internal_free`, `internal_realloc`, `internal_remap`, `lesscore`, `xsplit`.
- Safety markers: `ISALLOC`, `ISFREE`, `ISMEMALIGN`, `MAGIC1/2`, end-size guard.
- External API: `malloc/free/realloc/calloc/cfree/memalign/valloc`, `posix_memalign`, `malloc_usable_size`, `sh_*` wrappers.
- Diagnostics: trace/register/watch/stat counters and signal blocking helpers.

## Dependencies
Depends on `getpagesize.h`, `imalloc.h`, and optionally `mstats.h`, `table.h`, `watch.h`; uses `sbrk`, optional `mmap/munmap/mremap`, signals, stdio/errno/string.

## Integration Role
Implements Bash's full custom memory subsystem and provides hook points consumed by shell diagnostics and development tooling.

## Risks
- Non-thread-safe global state (`nextf`, `busy`, stats); only partially hardened for signal reentrancy.
- Boundary checks rely on header/footer guards; memory corruption can still produce hard aborts.
- `sbrk`/`brk` behavior is platform-dependent and legacy.
- `internal_calloc` multiplies `n * s` without explicit overflow guard.

## Study Notes
Read in order: `pagealign` -> `morecore` -> `internal_malloc` -> `internal_free` -> `internal_realloc` to understand lifecycle and bucket economics.
