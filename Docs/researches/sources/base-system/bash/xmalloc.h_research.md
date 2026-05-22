# Research: `sources/base-system/bash/xmalloc.h`

## Purpose
Declares safe allocation APIs and optional macro wrappers that transparently route `malloc/free` and `x*` calls through Bash allocator shims with source-location tracking.

## Important symbols and config
- Base declarations: `xmalloc`, `xrealloc`, `xreallocarray`, `xfree`.
- Generic pointer typedef fallback: `PTR_T` as `void *` if unset.
- Conditional wrapper mode (`USING_BASH_MALLOC` and not `DISABLE_MALLOC_WRAPPERS`):
- Declares `sh_xmalloc`, `sh_xrealloc`, `sh_xreallocarray`, `sh_xfree`, `sh_malloc`.
- Redefines `xmalloc/xrealloc/xreallocarray/xfree` and even `malloc/free` macros to inject `__FILE__`/`__LINE__`.

## Dependencies
- Includes `stdc.h` and `bashansi.h` for compatibility types/prototypes.
- Coupled to implementations in `xmalloc.c` and optional Bash malloc subsystem.

## Integration role
- Central header for allocation behavior consistency; callers include this to get fail-fast semantics and optional debug instrumentation without changing call sites.

## Risks and sharp edges
- Macro replacement of `malloc/free` can surprise external code if include boundaries are not controlled.
- Mixed translation units (some with wrappers, some without) can complicate memory tracing.

## Study notes
- When debugging allocations, first verify whether wrapper macros are active in the target build.
