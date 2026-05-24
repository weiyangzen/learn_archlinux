# Folder Research: sources/base-system/bash/lib/malloc

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 19
- Recursive files: 19
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bash/lib/malloc/Makefile.in`

- Status: `OK`
- Autoconf-templated Makefile for building Bash's `libmalloc.a` either as full allocator (`malloc`) or stub variant (`stubmalloc`).
- - Substitutions: `@CC@`, `@CFLAGS@`, `@MALLOC_SRC@`, `@ALLOCA@`, `@BUILD_DIR@`.

### `sources/base-system/bash/lib/malloc/alloca.c`

- Status: `OK`
- Portable fallback implementation of `alloca()` for compilers/systems lacking native support.
- - Compiled only when `!defined(__GNUC__) || __GNUC__ < 2` and `alloca` is undefined.

### `sources/base-system/bash/lib/malloc/getpagesize.h`

- Status: `OK`
- Compatibility header to emulate `getpagesize()` across varied Unix-like systems.
- - Prefers `sysconf(_SC_PAGESIZE/_SC_PAGE_SIZE)` when available.

### `sources/base-system/bash/lib/malloc/i386-alloca.s`

- Status: `OK`
- AT&T-syntax x86 assembly `alloca` implementation for i386 toolchains.
- - Global symbol: `alloca`.

### `sources/base-system/bash/lib/malloc/imalloc.h`

- Status: `OK`
- Internal shared header for allocator modules, exposing feature toggles, pointer macros, fast copy/zero helpers, and signal helper prototypes.
- - Debug bundle: `MALLOC_DEBUG` enables `MALLOC_STATS`, `MALLOC_TRACE`, `MALLOC_REGISTER`, `MALLOC_WATCH`.

### `sources/base-system/bash/lib/malloc/malloc.c`

- Status: `OK`
- Primary Bash allocator implementation: bucketed free lists, integrity guards, optional mmap/mremap paths, and debug instrumentation wrappers.
- - Core metadata: `union mhead` (`mh_alloc`, `mh_index`, `mh_nbytes`, guard bytes).

### `sources/base-system/bash/lib/malloc/mstats.h`

- Status: `OK`
- Declarations and structures for allocator statistics reporting.
- - Guarded by `MALLOC_STATS`.

### `sources/base-system/bash/lib/malloc/sbrk.c`

- Status: `OK`
- Compatibility `sbrk` implementation layered over `brk` for systems with `brk(2)` but without libc `sbrk(3)`.
- - Active under `HAVE_BRK && !HAVE_SBRK`.

### `sources/base-system/bash/lib/malloc/shmalloc.h`

- Status: `OK`
- Public-facing shell-side interface for wrapped allocation calls and allocator diagnostics controls.
- - Wrapped alloc APIs with source context: `sh_malloc`, `sh_realloc`, `sh_free`, `sh_memalign`, `sh_calloc`, `sh_cfree`, `sh_valloc`.

### `sources/base-system/bash/lib/malloc/stats.c`

- Status: `OK`
- Implements runtime stats extraction/printing for the custom allocator and shared trace-file opener helper.
- - `malloc_bucket_stats`, `malloc_stats`, `print_malloc_stats`, `fprint_malloc_stats`, `trace_malloc_stats`.

### `sources/base-system/bash/lib/malloc/stub.c`

- Status: `OK`
- Minimal placeholder object for building stub malloc library variants.
- - Single exported function: `bash_malloc_stub()` with empty body.

### `sources/base-system/bash/lib/malloc/table.c`

- Status: `OK`
- Allocation bookkeeping/registration subsystem used for debug tracking of allocations, frees, and allocation source locations.
- - Active mostly under `MALLOC_REGISTER`.

### `sources/base-system/bash/lib/malloc/table.h`

- Status: `OK`
- Header for malloc registration data structures, APIs, and hash-mixing macro.
- - Enabled section under `MALLOC_REGISTER`.

### `sources/base-system/bash/lib/malloc/trace.c`

- Status: `OK`
- Implements runtime allocation/free event tracing controls and sink management.
- - Toggle API: `malloc_set_trace(int)` (0 off, 1 compact, >1 verbose).

### `sources/base-system/bash/lib/malloc/watch.c`

- Status: `OK`
- Address watchpoint subsystem that emits warnings when specific pointers are allocated, freed, or reallocated.
- - Internal list capacity: `WATCH_MAX = 32`.

### `sources/base-system/bash/lib/malloc/watch.h`

- Status: `OK`
- Defines watchpoint event constants and checker prototype for allocator watch subsystem.
- - Guarded by `MALLOC_WATCH`.

### `sources/base-system/bash/lib/malloc/x386-alloca.s`

- Status: `OK`
- MASM-syntax `alloca` implementation for SCO Xenix/386 environments.
- - Exported symbol: `_alloca`.

### `sources/base-system/bash/lib/malloc/xleaktrace`

- Status: `OK`
- AWK postprocessor that reports pointers allocated but not freed from compact malloc trace logs.
- - Expects colon-delimited lines from `malloc_set_trace(1)`.

### `sources/base-system/bash/lib/malloc/xmalloc.c`

- Status: `OK`
- Fail-fast wrappers around allocation APIs that abort the process on OOM.
- - Helpers: `xmalloc`, `xrealloc`, `xfree`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
