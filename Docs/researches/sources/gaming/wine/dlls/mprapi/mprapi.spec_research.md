# Research: sources/gaming/wine/dlls/mprapi/mprapi.spec

Source group: `group-019043-7c91f2de1ec8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/mprapi/Makefile.in`
- **Purpose**: Build definition for Wine’s `mprapi.dll` shim.
- **Important symbols/config**:
  - `MODULE = mprapi.dll`
  - `IMPORTLIB = mprapi` (import library name for linkers)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native Windows DLL over builtin when available)
  - `SOURCES = mprapi.c` (single C implementation unit)
- **Dependencies**: Wine build system (`Makefile.in` conventions, `-Wb` Wine build flags).
- **Integration role**: Registers a minimal DLL in Wine with ABI presence but very limited behavior.
- **Risks**: `--prefer-native` can hide builtin behavior differences during testing; builtin path may be under-tested.
- **Study notes**: This file confirms scope is intentionally tiny; functional depth is determined almost entirely by `mprapi.c` + `mprapi.spec`.

### `sources/gaming/wine/dlls/mprapi/mprapi.c`
- **Purpose**: Current builtin implementation of a few `mprapi` exports; effectively a stub layer.
- **Important symbols/config**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(mprapi)` enables targeted logging.
  - Implemented exports:
    - `MprAdminGetErrorString(DWORD, LPWSTR*)`: logs `FIXME`, sets `*localstr = NULL`, returns `ERROR_MR_MID_NOT_FOUND`.
    - `MprAdminIsServiceRunning(LPWSTR)`: logs `FIXME`, returns `FALSE`.
    - `MprConfigServerConnect(LPWSTR, HANDLE*)`: logs `FIXME`, sets `*hmprconfig = NULL`, returns `ERROR_NOT_SUPPORTED`.
- **Dependencies**:
  - Windows/Wine headers: `windef.h`, `winbase.h`, `mprapi.h`.
  - Wine debug helpers: `wine/debug.h`, `debugstr_w`.
- **Integration role**: Provides runtime symbols for a subset of declared exports so apps can load/link, but not actually manage RRAS/MPR services.
- **Risks**:
  - Behavior gaps are explicit; apps needing real MPR admin/config APIs will fail functionally.
  - No pointer validation before writing `*localstr` / `*hmprconfig`; invalid caller pointers could crash.
  - Return codes may not match nuanced native behavior expected by some installers/tools.
- **Study notes**:
  - This is a compatibility scaffold, not partial feature support.
  - If extending, preserve API contracts documented in comments (e.g., allocation ownership for returned strings).

### `sources/gaming/wine/dlls/mprapi/mprapi.spec`
- **Purpose**: Export specification for `mprapi.dll` ABI surface in Wine.
- **Important symbols/config**:
  - Large list of `@ stub ...` exports for MPR/RAS admin/config APIs.
  - Only three non-stub `stdcall` bindings mapped to C implementations:
    - `MprAdminGetErrorString(long ptr)`
    - `MprAdminIsServiceRunning(wstr)`
    - `MprConfigServerConnect(wstr ptr)`
- **Dependencies**: Wine spec-file toolchain that generates export tables/thunks from `.spec`.
- **Integration role**: Ensures broad symbol availability for binaries expecting `mprapi.dll`, even when functionality is unimplemented.
- **Risks**:
  - ABI presence without behavior can cause late runtime failures rather than load-time failures.
  - Signature correctness in `.spec` is critical; mismatches can corrupt stack/calls on 32-bit stdcall paths.
- **Study notes**:
  - Good indicator of implementation backlog: most API surface is intentionally placeholder.
  - Cross-checking this file against `mprapi.c` quickly identifies what is truly implemented vs. advertised.

