# Research: sources/gaming/wine/dlls/websocket/websocket.spec

Source group: `group-019620-7a41448d837a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/websocket/Makefile.in`

- **Purpose**: Build definition for Wine’s `websocket.dll` module.
- **Important symbols/configuration**:
  - `MODULE = websocket.dll`: declares produced DLL name.
  - `EXTRADLLFLAGS = -Wb,--prefer-native`: requests native DLL preference behavior in Wine build tooling.
  - `SOURCES = websocket.c`: only one compilation unit is included.
- **Dependencies**:
  - Wine build system/macros (`Makefile.in` conventions).
  - Source file `websocket.c`.
- **Integration role**:
  - Minimal packaging layer that registers this DLL in Wine and compiles its current implementation.
- **Risks**:
  - Single-source stub implementation means successful build does not imply functional WebSocket runtime support.
  - `--prefer-native` can mask builtin behavior during runtime testing if native overrides exist.
- **Study notes**:
  - Confirm how this DLL is loaded by dependent Windows apps in Wine and whether native override is expected for compatibility.
  - Cross-check with `websocket.spec` to ensure exported ABI matches implementation progress.

## `sources/gaming/wine/dlls/websocket/websocket.c`

- **Purpose**: Initial/stub C implementation of selected Win32 WebSocket API entry points.
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(websocket)`: enables categorized debug logging.
  - Implemented exports:
    - `WebSocketCreateClientHandle(...)` logs `FIXME` and returns `E_NOTIMPL`.
    - `WebSocketAbortHandle(...)` logs `FIXME` only.
    - `WebSocketDeleteHandle(...)` logs `FIXME` only.
  - Uses `WINAPI`, `HRESULT`, `VOID`, `WEB_SOCKET_HANDLE`, `PWEB_SOCKET_PROPERTY` from included headers.
- **Dependencies**:
  - `wine/debug.h` for `FIXME` logging and debug channel support.
  - `websocket.h` for API types/prototypes/constants (not shown in snippet).
- **Integration role**:
  - Provides ABI-visible entry points so programs can link/load, but behavior is non-functional.
  - Acts as a scaffold for future protocol/handle lifecycle implementation.
- **Risks**:
  - Runtime callers receive `E_NOTIMPL` or no-op behavior, likely breaking apps expecting functional WebSocket operations.
  - No handle validation/state management; potential silent failures rather than explicit errors in abort/delete paths.
- **Study notes**:
  - Prioritize implementation order around handle creation/destruction and action loop APIs referenced in `.spec`.
  - Review expected Windows semantics (especially property validation and error codes) before filling stubs.

## `sources/gaming/wine/dlls/websocket/websocket.spec`

- **Purpose**: Export specification for `websocket.dll` functions and calling conventions in Wine.
- **Important symbols/configuration**:
  - Declares exported APIs, mostly marked `@ stub`.
  - Non-stub exports mapped to stdcall implementations:
    - `WebSocketAbortHandle(long)`
    - `WebSocketCreateClientHandle(ptr long ptr)`
    - `WebSocketDeleteHandle(long)`
  - Additional declared stubs include handshake/action/send/receive/global property/server handle APIs.
- **Dependencies**:
  - Wine spec/loader system for generating export tables and call thunks.
  - Matching C implementations must exist for non-`stub` declarations.
- **Integration role**:
  - Defines module ABI surface for application compatibility and progressive implementation tracking.
- **Risks**:
  - Broad API surface is currently declared but mostly unimplemented, increasing compatibility gaps.
  - Type signatures in `.spec` (`long`, `ptr`) must stay aligned with header prototypes to avoid ABI/calling mismatches.
- **Study notes**:
  - Use this file as implementation checklist; each `@ stub` is a backlog item.
  - Verify ordinal/name stability expectations if upstream Windows behavior requires strict export compatibility.

