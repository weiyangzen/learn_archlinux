# Research: sources/gaming/wine/dlls/wintab32/wintab_internal.h

Source group: `group-019800-d612515e114b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wintab32/Makefile.in`
- **Purpose**: Build recipe for Wine’s `wintab32.dll` (WinTab API shim/implementation).
- **Important symbols/config**:
  - `MODULE = wintab32.dll`
  - `IMPORTLIB = wintab32`
  - `IMPORTS = user32 advapi32 win32u`
  - `SOURCES = context.c manager.c wintab32.c`
- **Dependencies**:
  - Direct runtime linkage to `user32`, `advapi32`, `win32u`.
- **Integration role**:
  - Assembles three source units into one DLL exposing WinTab exports (per `.spec`).
- **Risks**:
  - `advapi32` appears imported though little visible use in shown code; could be historical or required by other compilation units/macros.
- **Study notes**:
  - Cross-check `wintab32.spec` with `SOURCES` to ensure each exported ordinal has an implementation (or deliberate stub).

## `sources/gaming/wine/dlls/wintab32/context.c`
- **Purpose**: Core WinTab context lifecycle + packet queue handling + `WT*` API behavior (info/open/close/get/set/queue/data).
- **Important symbols/config**:
  - Globals: `gOpenContexts` (linked list), `gTopContext` (synthetic handle allocator starting at `0xc00`).
  - Conversion helpers: `LOGCONTEXTAtoW`, `LOGCONTEXTWtoA`.
  - Driver bridge: `DriverInfo()` and `WTInfoT()` via `NtUserMessageCall(...NtUserWintabDriverCall...)`.
  - Context management exports: `WTOpen[A/W]`, `WTClose`, `WTEnable`, `WTOverlap`, `WTGet/WTSet`.
  - Queue/data exports: `WTPacketsGet`, `WTPacketsPeek`, `WTPacket`, `WTDataGet`, `WTDataPeek`, `WTQueueSizeGet/Set`, `WTQueuePacketsEx`.
  - Synchronization: global `csTablet` critical section.
- **Dependencies**:
  - Internal: `wintab_internal.h` structs (`OPENCONTEXT`, `WTPACKET`), shared `csTablet`, helper funcs from `wintab32.c`.
  - Platform/Wine internals: `NtUserMessageCall`, `GetSystemMetrics`, `PostMessageA`, charset conversion APIs.
- **Integration role**:
  - Acts as the stateful midpoint between low-level packet ingestion (`wintab32.c` window proc) and app-visible WinTab API calls.
  - Normalizes/filters packet fields according to each context’s `lcPktData` and coordinate transforms.
- **Risks**:
  - `DUMPBITS()` uses a stack buffer then returns `wine_dbg_sprintf`; safe for tracing path but easy to misread.
  - `WTQueueSizeSet` uses `realloc` without NULL-check; potential queue loss/corruption path on allocation failure.
  - Several APIs are stubs (`WTConfig`, `WTExtGet/Set`, `WTSave`, `WTRestore`) returning `ERROR_CALL_NOT_IMPLEMENTED`.
  - Overlap ordering is mostly TODO; status flags change but true z-order semantics are not implemented.
  - Handle generation is monotonic in-process only; no ownership/security enforcement beyond TODO comments.
- **Study notes**:
  - Follow packet path end-to-end: `WT_PACKET` -> `AddPacketToContextQueue` -> `WTPacketsGet/WTPacket/WTData*`.
  - Verify struct packing/field-size assumptions in A/W conversion comments (`memcpy` tail-copy).
  - Review queue semantics carefully (`WTPacket` consumes up to matched serial index, not just one packet).

## `sources/gaming/wine/dlls/wintab32/manager.c`
- **Purpose**: Manager-level WinTab API surface (`WTMgr*`) placeholder implementation.
- **Important symbols/config**:
  - Exports like `WTMgrOpen`, `WTMgrContextEnum`, `WTMgrExt`, hook/config functions are all stubbed.
  - Every function logs `FIXME`, sets `ERROR_CALL_NOT_IMPLEMENTED`, returns failure/null/0.
- **Dependencies**:
  - Basic Win32 headers + `wintab.h` type definitions.
- **Integration role**:
  - Satisfies export table/ABI compatibility while deferring full manager feature support.
- **Risks**:
  - Applications relying on manager APIs (driver config, hooks, cursor mappings) will fail functionally.
  - Potential silent degradation if callers do not check return values.
- **Study notes**:
  - Treat this file as compatibility scaffolding; feature completeness work would start here with shared state model design.

## `sources/gaming/wine/dlls/wintab32/wintab32.c`
- **Purpose**: DLL bootstrap, internal hidden tablet window, message dispatch from driver callbacks into context queue.
- **Important symbols/config**:
  - Globals: `wintab_instance`, `hwndTablet`, `csTablet`.
  - One-time init: `TABLET_GetInternalWindow()` with `InitOnceExecuteOnce`.
  - Window class: `"WineTabletClass"`; window created as `HWND_MESSAGE`.
  - `DllMain`: sets instance, disables thread callbacks, destroys window/unregisters class on detach.
  - `TABLET_WindowProc`: handles `WT_PACKET` and `WT_PROXIMITY`, fetches packet via `NtUserWintabPacket`, enqueues via `AddPacketToContextQueue`, posts app notifications.
- **Dependencies**:
  - Strong coupling to `context.c` (`AddPacketToContextQueue`, `TABLET_PostTabletMessage`) and Wine `NtUserWintab*` message-call path.
- **Integration role**:
  - Event ingress point: translates driver-originated tablet events into per-context queues and user-window messages.
- **Risks**:
  - Internal window creation failure only logs error; later tablet operations depend on it.
  - Message routing differs between `WT_PACKET` (`lParam` hwnd) and `WT_PROXIMITY` (`wParam` hwnd), worth careful compatibility testing.
- **Study notes**:
  - This file defines threading/synchronization boundary and lifetime of the subsystem; pair-read with `LoadTablet()` in `context.c`.

## `sources/gaming/wine/dlls/wintab32/wintab32.spec`
- **Purpose**: Wine export/ordinal specification for `wintab32.dll`.
- **Important symbols/config**:
  - Declares ordinal mappings for ANSI/Unicode and manager APIs (`20..206`, `1020+`).
  - Includes many functions implemented in `context.c`, plus manager stubs in `manager.c`.
- **Dependencies**:
  - Must remain consistent with function signatures in C sources and WinTab ABI expectations.
- **Integration role**:
  - ABI contract for apps loading `wintab32.dll` by name/ordinal.
- **Risks**:
  - Signature or ordinal drift would cause hard compatibility breaks.
  - Exposed stubs are ABI-present but behavior-incomplete.
- **Study notes**:
  - Useful as a coverage checklist: implemented vs stubbed export surface.

## `sources/gaming/wine/dlls/wintab32/wintab_internal.h`
- **Purpose**: Internal data model and shared declarations for Wine’s WinTab implementation.
- **Important symbols/config**:
  - Info structs: `WTI_INTERFACE_INFO`, `WTI_STATUS_INFO`, `WTI_EXTENSIONS_INFO`.
  - Packet/context structs: `WTPACKET`, `OPENCONTEXT`.
  - Shared APIs: `TABLET_GetInternalWindow`, `TABLET_PostTabletMessage`, `AddPacketToContextQueue`.
  - Shared lock: `extern CRITICAL_SECTION csTablet`.
- **Dependencies**:
  - Relies on public `wintab.h` types (`HCTX`, `LOGCONTEXTW`, `WTPKT`, `ORIENTATION`, etc.).
- **Integration role**:
  - Contract between `wintab32.c` and `context.c`; centralizes queue/context representation.
- **Risks**:
  - Internal structs must stay layout-consistent with usage assumptions (copy/serialization code in `context.c`).
  - Large fixed buffers (`WINTABID[1024]`, extension names) invite careful bounds discipline in future writes.
- **Study notes**:
  - `OPENCONTEXT` fields directly drive API semantics; tracing each field’s mutation gives quick behavioral understanding.

