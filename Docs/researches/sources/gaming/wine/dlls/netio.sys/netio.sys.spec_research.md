# Research: sources/gaming/wine/dlls/netio.sys/netio.sys.spec

Source group: `group-019223-dcee4d9b3a9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/netio.sys/Makefile.in`

- **Purpose:** Defines how Wine builds `netio.sys` (a native-subsystem driver-style module) and its import library `netio`.
- **Important configuration/symbols:**
  - `MODULE = netio.sys`
  - `IMPORTLIB = netio`
  - `IMPORTS = ntoskrnl ws2_32`
  - `EXTRADLLFLAGS = -Wl,--subsystem,native` (targets native subsystem behavior, not regular user-mode Win32 app semantics)
  - `SOURCES = netio.c netio.sys.spec`
- **Dependencies:** Explicitly ties implementation to kernel-facing Wine layer (`ntoskrnl`) plus Winsock (`ws2_32`).
- **Integration role:** Build glue that binds C implementation + export spec into a loadable Wine module exposing `netio.sys` exports.
- **Risks:** If `netio.sys.spec` and `netio.c` drift (missing/incorrect export signatures), runtime callers can fail even if build succeeds.
- **Study notes:** Start here to confirm module boundaries, then inspect `netio.sys.spec` for ABI surface and `netio.c` for actually implemented subset.

---

## FILE: `sources/gaming/wine/dlls/netio.sys/netio.c`

- **Purpose:** Partial Wine implementation of Windows `netio.sys` focused on WSK (Winsock Kernel) provider APIs; maps kernel-style WSK operations to user-mode Winsock async I/O.
- **Important symbols/configuration:**
  - Core state:
    - `struct _WSK_CLIENT` stores registration and client NPI.
    - `struct wsk_socket_internal` wraps `WSK_SOCKET` + native `SOCKET`, dispatch/context, socket metadata, lock, and pending async state.
    - `MAX_PENDING_IO = 10` fixed async slots per socket.
  - Dispatch tables:
    - `wsk_provider_listen_dispatch`
    - `wsk_provider_connection_dispatch`
    - `wsk_dispatch` (`WSK_PROVIDER_DISPATCH`)
  - Async machinery:
    - `allocate_pending_io()`, `find_pending_io()`, `dispatch_pending_io()`
    - Threadpool wait callbacks for accept/connect/send/recv.
  - Exported WSK entry points:
    - Implemented: `WskRegister`, `WskDeregister`, `WskCaptureProviderNPI`, `WskReleaseProviderNPI`
    - Partially implemented via dispatch: `wsk_socket`, `wsk_bind`, `wsk_accept`, `wsk_connect`, `wsk_send`, `wsk_receive`, `wsk_get_address_info`, `wsk_free_address_info`
    - Many others are stubs returning `STATUS_NOT_IMPLEMENTED`.
- **Dependencies:**
  - WSK/DDK headers (`ddk/wdm.h`, `ddk/wsk.h`) for kernel ABI types.
  - Winsock2/WS2TCPIP APIs (`WSASocketW`, `AcceptEx`, `ConnectEx`, `WSASend`, `WSARecv`, `GetAddrInfoExW`, etc.).
  - Wine kernel completion model (`IRP`, `IoCompleteRequest`) and Wine debug channels.
- **Integration role:**
  - Acts as compatibility bridge so Windows components expecting WSK provider behavior can run under Wine.
  - Exposes WSK provider dispatch after `WskCaptureProviderNPI`, with socket operations backed by overlapped Winsock.
  - Supplies driver entry/unload (`DriverEntry`, `driver_unload`) for module lifecycle consistency.
- **Risks / gaps:**
  - **Large unimplemented surface:** control/query/address/name/disconnect/etc. are stubs.
  - **Export ABI hazard:** `wsk_send_ex` / `wsk_receive_ex` are placeholder functions with “no prototype, will crash” note.
  - **Resource/lifecycle concerns:** `WskRegister()` allocates client context before `WSAStartup`; on startup failure, allocation is not cleaned.
  - **Global init behavior:** `AcceptEx`/`ConnectEx` function pointers use static `INIT_ONCE`; first-socket initialization path is critical.
  - **Concurrency/throughput limit:** `MAX_PENDING_IO` hard cap can reject additional async IRPs.
  - **Semantic mismatches:** many calls always complete IRP and return `STATUS_PENDING` on success, which is intentional in parts but easy to misuse by callers expecting strict WSK timing/semantics.
  - **WSA cleanup:** no visible `WSACleanup()` on deregistration.
- **Study notes:**
  - Verify IRP completion semantics per WSK contract (especially sync-fast-path vs pending completion).
  - Audit socket close/cancel ordering under heavy concurrent I/O.
  - Expand stubbed APIs incrementally from highest-used exports in `netio.sys.spec`.

---

## FILE: `sources/gaming/wine/dlls/netio.sys/netio.sys.spec`

- **Purpose:** Defines the exported symbol table for `netio.sys` and calling conventions expected by consumers.
- **Important symbols/configuration:**
  - Vast majority of exports are declared `@ stub ...` (network interface APIs, NSI, WFP, NetBuffer helpers, table APIs, etc.).
  - Active WSK exports wired to implementation:
    - `@ stdcall WskCaptureProviderNPI(ptr long ptr)`
    - `@ stdcall WskDeregister(ptr)`
    - `@ stdcall WskRegister(ptr ptr)`
    - `@ stdcall WskReleaseProviderNPI(ptr)`
  - `WskQueryProviderCharacteristics` remains stubbed.
- **Dependencies:** ABI contract between Wine loader/callers and `netio.c`; signature correctness is critical.
- **Integration role:** Allows binaries to resolve many `netio.sys` symbols even when functionality is not yet implemented; supports progressive compatibility by stubbing.
- **Risks:**
  - Runtime behavior is mostly “symbol exists but not functional,” so callers may fail later with `STATUS_NOT_IMPLEMENTED`.
  - Any signature mismatch in stdcall entries can cause stack/call corruption.
  - Presence of many stubs can mask missing feature coverage until integration/runtime testing.
- **Study notes:**
  - Treat this as compatibility map: implemented surface is currently a small WSK subset.
  - Prioritize replacing stubs based on actual caller demand and traces from target workloads.

