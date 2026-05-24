# Research: sources/gaming/wine/dlls/dciman32/dciman32.spec

Source group: `group-018719-8034b73d45c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/dciman32/Makefile.in`

### Purpose
Build definition for Wine’s `dciman32` DLL module (DCI Manager compatibility layer).

### Important symbols / configuration
- `MODULE = dciman32.dll`: output PE module name.
- `IMPORTLIB = dciman32`: import library name exposed to linkers.
- `SOURCES = dciman_main.c`: only one C implementation unit is compiled.

### Dependencies
- Implicitly depends on Wine build system conventions for `Makefile.in`.
- Runtime/API surface is defined separately in `dciman32.spec`.

### Integration role
- Wires this DLL into Wine’s DLL build graph.
- Indicates this module is intentionally minimal (single source file, mostly stubs).

### Risks
- If `.spec` exports and C implementations drift, ABI/runtime behavior can break.
- Single-source minimal implementation suggests broad unimplemented API coverage.

### Study notes
- Cross-check this file with `dciman32.spec` to understand expected vs implemented exports.


## FILE: `sources/gaming/wine/dlls/dciman32/dciman32.spec`

### Purpose
Defines exported entry points and calling conventions for `dciman32.dll`.

### Important symbols / configuration
- Exports mostly marked `@ stub`, including:
  - `DCIBeginAccess`, `DCICreateOffscreen`, `DCICreateOverlay`, `DCIDestroy`, `DCIDraw`, `DCIEndAccess`, `DCIEnum`, `DCISet*`, WinWatch APIs, region APIs.
- Implemented/non-stub declarations:
  - `@ stdcall DCIOpenProvider()`
  - `@ stdcall DCICloseProvider(long)`
  - `@ stdcall DCICreatePrimary(long ptr)`
- Private loader entry:
  - `@ stdcall -private DllEntryPoint(long long ptr) DllMain`

### Dependencies
- Depends on matching C-side symbols in `dciman_main.c` (or elsewhere) for non-stub entries.
- Depends on Wine spec/loader machinery for stdcall mapping and private entry handling.

### Integration role
- ABI contract to Windows apps expecting DCI/DCIMAN32 exports.
- Signals compatibility-first strategy: expose legacy API names even when unimplemented.

### Risks
- High stub density means many callers will hit unimplemented behavior.
- Potential confusion: exports exist, but runtime support is mostly absent.

### Study notes
- Prioritize tracing which apps actually call non-stubbed functions.
- Investigate whether remaining stubs are intentional dead APIs or missing work.


## FILE: `sources/gaming/wine/dlls/dciman32/dciman_main.c`

### Purpose
Current implementation of the small subset of `dciman32` exports; primarily returns “not implemented.”

### Important symbols / configuration
- Debug channel: `WINE_DEFAULT_DEBUG_CHANNEL(dciman)`.
- Implemented functions:
  - `HDC WINAPI DCIOpenProvider(void)` → sets `ERROR_CALL_NOT_IMPLEMENTED`, returns `NULL`.
  - `void WINAPI DCICloseProvider(HDC hdc)` → sets `ERROR_CALL_NOT_IMPLEMENTED`.
  - `int WINAPI DCICreatePrimary(HDC hdc, LPDCISURFACEINFO *pDciSurfaceInfo)` → sets `ERROR_CALL_NOT_IMPLEMENTED`, logs `FIXME`, returns `DCI_FAIL_UNSUPPORTED`.

### Dependencies
- Windows/Wine headers: `windef.h`, `winbase.h`, `winerror.h`, `dciman.h`, `wine/debug.h`.
- Uses Win32 error reporting (`SetLastError`) and DCI constants/types (`LPDCISURFACEINFO`, `DCI_FAIL_UNSUPPORTED`).

### Integration role
- Runtime backing for the non-stub exports declared in `.spec`.
- Provides graceful failure semantics rather than missing-symbol failures.

### Risks
- Behavior is effectively non-functional for real DCI operations.
- Mixed failure signaling (`SetLastError` + return codes) may be inconsistently handled by callers.

### Study notes
- Verify caller expectations for `DCICreatePrimary` return contract vs `GetLastError`.
- Check whether `FIXME` logging is enough for diagnostics in app compatibility triage.

