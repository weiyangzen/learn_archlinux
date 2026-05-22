# Research: sources/base-system/bash/CWRU/misc/hpux10-dlfcn.h

## Purpose
Compatibility shim that maps `dlopen`-style APIs to HP-UX 10 `shl_*` APIs so code written for `dlfcn.h` can build/run on older HP-UX.

## Important symbols/config
- Include guard: `__HPUX10_DLFCN_H__`.
- Includes: `<dl.h>`, `<errno.h>`.
- Flag mappings:
- `RTLD_LAZY -> BIND_DEFERRED`
- `RTLD_NOW -> BIND_IMMEDIATE`
- `RTLD_GLOBAL -> DYNAMIC_PATH`
- Global pointer scratch var: `char *bash_global_sym_addr;`
- Macro adapters:
- `dlopen(file,mode)` calls `shl_load`.
- `dlclose(handle)` calls `shl_unload`.
- `dlsym(handle,name)` uses `shl_findsym` and returns stored symbol address.
- `dlerror()` returns `strerror(errno)`.

## Dependencies
- HP-UX 10 runtime/linker interfaces from `<dl.h>`.
- `errno` and `strerror` behavior for error reporting.
- Build-time assumptions noted in comments: potential dummy `libdl.a`, linker flags like `-dld` and `-E`.

## Integration role
Acts as a portability layer for bash loadable builtins or dynamic module code expecting POSIX-like dynamic loader calls on systems that predate native `dl*` support.

## Risks
- Macro-based API substitution can introduce subtle type/side-effect issues.
- Uses global scratch variable for `dlsym`, not thread-safe.
- Comment explicitly states untested status; behavior may diverge from real `dl*` semantics.
- Error path fidelity is limited to `errno` text.

## Study notes
- Important artifact for historical UNIX portability strategy.
- Demonstrates low-level adaptation approach rather than autoconf feature parity.
