# Research: sources/gaming/wine/dlls/winsock.dll16/winsock.dll16.spec

Source group: `group-019792-6ca56ef346ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/winsock.dll16/Makefile.in`
- **Purpose:** Build recipe for Wine’s 16-bit `winsock.dll16` compatibility module.
- **Important configuration:**
  - `MODULE = winsock.dll16`
  - `IMPORTS = ws2_32` (hard dependency on 32-bit Winsock backend)
  - `DELAYIMPORTS = user32` (async message delivery path only when needed)
  - `EXTRADLLFLAGS = -m16 -Wb,--main-module,ws2_32.dll` (16-bit build mode, tied to `ws2_32` as primary module context)
  - `SOURCES = socket.c` (single implementation unit)
- **Dependencies:** Wine build system, `ws2_32`, and late-bound `user32`.
- **Integration role:** Thin adapter DLL that exposes Win16 Winsock exports while delegating real network work to Win32 Winsock.
- **Risks:** Any ABI mismatch between 16-bit wrappers and `ws2_32` behavior breaks legacy app compatibility; delay-loaded `user32` makes async paths sensitive to message subsystem availability.
- **Study notes:** Start here to confirm link/runtime architecture before reading code-level behavior.

## FILE: `sources/gaming/wine/dlls/winsock.dll16/socket.c`
- **Purpose:** Implements Win16 Winsock API surface by forwarding to modern Winsock and translating structures, pointer models, and async semantics.
- **Important symbols/configuration:**
  - **State:** `num_startup`, scratch buffers (`he_buffer`, `se_buffer`, `pe_buffer`) and mapped segment pointers (`*_seg`, `dbuffer_seg`).
  - **16/32 fd_set bridging:** `ws_fdset_16_to_32`, `ws_fdset_32_to_16`.
  - **Entity marshaling:** `ws_hostent_32_to_16`, `ws_protoent_32_to_16`, `ws_servent_32_to_16`, with helpers `list_size`, `list_dup`.
  - **Async framework:** per-query structs, `run_query`, worker thread handlers (`async_get*`), completion via `PostMessageW` + `MAKELPARAM(size, fail)`.
  - **Lifecycle:** `WSAStartup16` increments refcount and maps returned data to `WSADATA16`; `WSACleanup16` refcounted teardown/unmap/free.
  - **Notable stubs/partials:** `WSACancelAsyncRequest16` is stubbed (`FIXME`), `WSARecvEx16` warns partial semantics not fully implemented.
- **Dependencies:** `winsock2.h`, Wine Win16 mapping APIs (`MapLS/UnMapLS`, `SEGPTR`), thread APIs (`CreateThread`), `user32` messaging (`PostMessageW`), standard Winsock calls (`accept`, `select`, `gethostbyname`, etc.).
- **Integration role:** Core compatibility shim used by legacy 16-bit apps; translates pointer width/alignment, keeps Win16-style return conventions, and emulates async query callback model.
- **Risks:**
  - **Thread/cancel gap:** async requests cannot be truly cancelled due to stub.
  - **Static scratch buffers:** shared global buffers imply non-reentrant behavior and potential race hazards under concurrent calls.
  - **Legacy API constraints:** reliance on deprecated resolver APIs (`gethostby*`, `getservby*`) and error propagation assumptions.
  - **Pointer lifetime:** `inet_ntoa16` caches mapped pointer to backend static string; lifetime coupling may surprise callers.
- **Study notes:** Focus on marshaling functions first (highest compatibility risk), then async completion contract (`uMsg`, `wParam=handle`, `lParam=size/error` packing), then startup/cleanup resource lifetime.

## FILE: `sources/gaming/wine/dlls/winsock.dll16/winsock.dll16.spec`
- **Purpose:** Declares exported Win16 ordinal/API map and calling conventions for the DLL.
- **Important symbols/configuration:**
  - Ordinal mappings for classic Winsock (`1–23`, `51–57`), async API (`101–107`), control/error APIs (`108–116`), helper (`151`), and extension (`1107`).
  - `pascal` calling convention and `-ret16` markers define 16-bit ABI behavior.
  - Export names are bound directly to C entry points in `socket.c` (e.g., `accept16`, `WSAStartup16`).
- **Dependencies:** Must stay in lockstep with function signatures/prototypes in `socket.c` and `winsock16.h`.
- **Integration role:** ABI contract for loader/runtime; this is what 16-bit binaries resolve against.
- **Risks:** Ordinal/signature drift causes silent binary breakage; incorrect `segptr/word/ptr/str` typing can corrupt stack or arguments.
- **Study notes:** Use as canonical export/ABI checklist when auditing compatibility regressions.

## FILE: `sources/gaming/wine/dlls/winsock.dll16/winsock16.h`
- **Purpose:** Defines Win16 Winsock data types, packed structures, macros, and prototypes used by the module.
- **Important symbols/configuration:**
  - `#pragma pack(push,1)` enforces 1-byte layout for Win16-compatible structs.
  - Core types: `SOCKET16`, `ws_fd_set16`, `_ws_hostent16`, `_ws_protoent16`, `_ws_servent16`, `_ws_netent16`, `WSADATA16`.
  - FD macros: `WS_FD_CLR16`, `WS_FD_SET16`, `WS_FD_ZERO16`, `WS_FD_ISSET16`.
  - Constant: `INVALID_SOCKET16`.
  - Public prototypes for async and control APIs.
- **Dependencies:** Pulls constants like `FD_SETSIZE`, `WSADESCRIPTION_LEN`, `WSASYS_STATUS_LEN` from Winsock headers; depends on Wine Win16 types (`SEGPTR`, `HANDLE16`, `HWND16`, `FARPROC16`).
- **Integration role:** Shared ABI/schema definition ensuring C implementation and exported Win16 contract match memory layout and signatures.
- **Risks:** Any packing/type mismatch here directly breaks binary compatibility and marshaling logic in `socket.c`.
- **Study notes:** Validate struct sizes/field order against conversion code (`ws_*_32_to_16`) when debugging corrupted resolver results.

