# Research: sources/base-system/bash/lib/malloc/trace.c

## Purpose
Implements runtime allocation/free event tracing controls and sink management.

## Important Symbols / Config
- Toggle API: `malloc_set_trace(int)` (0 off, 1 compact, >1 verbose).
- Sink APIs: `malloc_set_tracefp(FILE *)`, `malloc_set_tracefn(char *, char *)`.
- Event writers (when `MALLOC_TRACE`): `mtrace_alloc`, `mtrace_free`.
- Bucket-selective tracing: `malloc_trace_bin(int)` via `_malloc_trace_buckets[]`.
- Default trace root: `/var/tmp/maltrace/trace.`.

## Dependencies
Uses `imalloc.h`; depends on globals from `malloc.c` and `_imalloc_fopen` helper from `stats.c`.

## Integration Role
Provides low-overhead textual event stream consumed by tools like `xleaktrace`.

## Risks
- Global trace state and file pointer are not synchronized.
- Unchecked index in `malloc_trace_bin` can write out of bounds if caller misuses API.

## Study Notes
Compact format lines (`alloc:ptr:size:file:line`, `free:...`) are the canonical input for leak postprocessing.
