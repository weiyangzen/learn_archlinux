# Research: sources/base-system/bash/lib/malloc/stats.c

## Purpose
Implements runtime stats extraction/printing for the custom allocator and shared trace-file opener helper.

## Important Symbols / Config
- `malloc_bucket_stats`, `malloc_stats`, `print_malloc_stats`, `fprint_malloc_stats`, `trace_malloc_stats`.
- Output includes per-bucket free/used/morecore/lesscore/split/coalesce and total counters.
- `TRACEROOT` default path: `/var/tmp/maltrace/stats.`.
- Utility `_imalloc_fopen` supports `%p` PID expansion in filenames.

## Dependencies
Requires `MALLOC_STATS` data from `malloc.c` (`_mstats`, `malloc_free_blocks`, `malloc_mmap_threshold`), libc stdio/string/getpid.

## Integration Role
Primary diagnostics renderer for allocator health and behavior trends.

## Risks
- Writes trace files to fixed `/var/tmp/maltrace/*`; failure modes are mostly silent (file open may fail quietly).
- Text formatting assumes 32-bit-ish counter prints in places (`%d` for byte totals in some lines).

## Study Notes
Cross-reference `_mstats` fields in `mstats.h` to interpret report columns correctly.
