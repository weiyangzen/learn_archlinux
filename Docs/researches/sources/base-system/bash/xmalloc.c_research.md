# Research: `sources/base-system/bash/xmalloc.c`

## Purpose
Implements Bash's fail-fast allocation wrappers (`xmalloc`, `xrealloc`, `xreallocarray`, `xfree`) and optional debug-wrapper variants when using Bash's custom allocator.

## Important symbols and config
- Core APIs:
- `xmalloc(size_t)`, `xrealloc(void*, size_t)`, `xreallocarray(void*, size_t, size_t)`, `xfree(void*)`.
- Error path:
- `allocerr()` and `fatal_error(...)` terminate on OOM instead of returning `NULL`.
- Overflow protection:
- `xreallocarray` uses `ckd_mul` (`<stdckdint.h>`) before allocation.
- Optional allocator instrumentation (`USING_BASH_MALLOC`):
- `sh_xmalloc`, `sh_xrealloc`, `sh_xreallocarray`, `sh_xfree` with file/line provenance.
- Optional `sbrk` tracking (`HAVE_SBRK`) records allocation footprint for diagnostics.

## Dependencies
- Runtime diagnostics from `error.h`/`bashintl.h`.
- Standard allocators (`malloc/realloc/free`) or Bash allocator shims via `<malloc/shmalloc.h>`.
- Config gates from `config.h` and portability headers.

## Integration role
- Shared allocation substrate across Bash modules, enforcing consistent OOM semantics and reducing repetitive null checks.
- Supports memory debugging by propagating source-location metadata when wrappers are enabled.

## Risks and sharp edges
- Process-aborting allocation policy is intentional but makes graceful recovery impossible in callers.
- `DEBUG` mode warns on zero-size requests; production behavior still allows allocator-defined handling.
- `sbrk`-based diagnostics are platform/allocator dependent and only advisory.

## Study notes
- Distinguish semantic guarantee: these APIs either return usable memory or abort the shell.
- Trace compile-time path (`USING_BASH_MALLOC`, `DISABLE_MALLOC_WRAPPERS`) to understand whether call sites map to standard or instrumented allocators.
