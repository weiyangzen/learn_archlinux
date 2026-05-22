# Research: sources/base-system/bash/lib/malloc/shmalloc.h

## Purpose
Public-facing shell-side interface for wrapped allocation calls and allocator diagnostics controls.

## Important Symbols / Config
- Wrapped alloc APIs with source context: `sh_malloc`, `sh_realloc`, `sh_free`, `sh_memalign`, `sh_calloc`, `sh_cfree`, `sh_valloc`.
- Diagnostics controls: `malloc_set_trace`, `malloc_set_tracefp`, `malloc_set_tracefn`, `malloc_set_register`.
- Reporting hooks: `print_malloc_stats`, `trace_malloc_stats`, `mregister_dump_table`, `mregister_table_init`.

## Dependencies
Depends on `size_t`/`PTR_T` and implementations in `malloc.c`, `trace.c`, `stats.c`, `table.c`.

## Integration Role
Header boundary used by shell code to inject filename/line metadata and toggle runtime debugging.

## Risks
- Some function declarations are intentionally incomplete (commented as needing stdio prototypes), which can mask type issues if misused.

## Study Notes
This header maps the operational surface Bash uses for allocator observability.
