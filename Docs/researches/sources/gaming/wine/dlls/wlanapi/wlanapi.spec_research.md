# Research: sources/gaming/wine/dlls/wlanapi/wlanapi.spec

Source group: `group-019808-28c4a2677c5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wlanapi/Makefile.in`
- **Purpose**: Build definition for Wine’s `wlanapi.dll` module.
- **Important configuration**
  - `MODULE = wlanapi.dll`: names the produced PE DLL.
  - `IMPORTLIB = wlanapi`: generates import library for linkers.
  - `EXTRADLLFLAGS = -Wb,--prefer-native`: asks Wine loader/build logic to prefer native implementation when available.
  - `SOURCES = main.c`: only one C translation unit is compiled.
- **Dependencies**: Wine build system conventions (`MODULE`, `IMPORTLIB`, `.spec`-driven exports) and `main.c`.
- **Integration role**: Declares this DLL as a minimal, mostly-stubbed component in Wine’s DLL set.
- **Risks**
  - Single-source module means all behavior is concentrated in one stub-heavy file.
  - `--prefer-native` can hide builtin behavior differences during runtime debugging.
- **Study notes**
  - Start here to confirm build/runtime intent before reading implementation details.
  - Cross-check with `wlanapi.spec` to see effective API surface.

### `sources/gaming/wine/dlls/wlanapi/main.c`
- **Purpose**: Partial Wine implementation of Windows WLAN API entry points; mostly scaffolding/stubs.
- **Important symbols / behavior**
  - `WLAN_MAGIC` and `handle_table[16]`: fixed-size pseudo-handle registry.
  - `handle_index()` / `handle_new()`: map Win32 `HANDLE` values to table entries.
  - Implemented (non-stub) APIs:
    - `WlanOpenHandle`: validates version (`1` or `2`), allocates table slot, returns fake handle.
    - `WlanCloseHandle`: clears slot (`magic = 0`).
    - `WlanEnumInterfaces`: validates handle, returns allocated empty interface list (`dwNumberOfItems = 0`).
    - `WlanAllocateMemory` / `WlanFreeMemory`: process-heap wrappers with basic error handling.
  - Stubbed APIs return `ERROR_CALL_NOT_IMPLEMENTED` with `FIXME` logging (e.g., `WlanScan`, `WlanRegisterNotification`, `WlanQueryInterface`, hosted network query functions).
- **Dependencies**
  - Wine/Win32 headers: `windef.h`, `winbase.h`, `wlanapi.h`.
  - Wine debug macros: `WINE_DEFAULT_DEBUG_CHANNEL`, `TRACE`, `FIXME`, `wine_dbgstr_guid`.
  - Win32 heap APIs: `GetProcessHeap`, `HeapAlloc`, `HeapFree`, `SetLastError`.
- **Integration role**
  - Provides enough API presence for apps that only probe/open/close/enumerate at a basic level.
  - Acts as placeholder for broader WLAN functionality expected by Windows software.
- **Risks**
  - **Concurrency**: `handle_table` has no locking; races possible with multi-threaded callers.
  - **Capacity**: max 16 concurrent handles; overrun returns `ERROR_REMOTE_SESSION_LIMIT_EXCEEDED` (may be semantically odd but intentional fallback).
  - **Functional gaps**: most operational WLAN calls unimplemented, likely breaking real network management flows.
  - **Behavioral limitation**: always reports zero interfaces, so apps may treat WLAN as unavailable.
- **Study notes**
  - This file is best read as API contract scaffolding, not functional WLAN stack logic.
  - Error-code choices and stub coverage indicate compatibility-first incremental implementation.

### `sources/gaming/wine/dlls/wlanapi/wlanapi.spec`
- **Purpose**: Export table for `wlanapi.dll`; defines callable entry points and calling conventions.
- **Important symbols / configuration**
  - `@ stdcall ...`: exported APIs wired to implemented C functions.
  - `@ stub ...`: declared exports intentionally unimplemented.
  - Implemented exports align with `main.c`: `WlanOpenHandle`, `WlanCloseHandle`, `WlanEnumInterfaces`, `WlanAllocateMemory`, `WlanFreeMemory`, plus several functions currently implemented as runtime stubs in C.
- **Dependencies**
  - Wine spec-file tooling that generates PE export glue.
  - Signature consistency with `main.c` function prototypes and Windows WLAN ABI expectations.
- **Integration role**
  - Ensures applications can resolve expected WLAN symbols at load time, even when behavior is stubbed.
  - Acts as ABI surface contract between Wine and Windows-targeted binaries.
- **Risks**
  - Exported-but-stubbed functions can defer failure to runtime instead of load time.
  - Signature/calling-convention drift between `.spec` and C would cause hard ABI bugs.
- **Study notes**
  - Use this file as the authoritative list of supported vs placeholder API surface.
  - Pair with runtime logs (`FIXME`) to identify which unresolved APIs affect a target app.

