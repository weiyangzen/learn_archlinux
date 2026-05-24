# Research: sources/gaming/wine/dlls/ws2_32/Makefile.in

Source group: `group-019841-5f28f3ddb0ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ws2_32/Makefile.in`
- **Purpose:** Build definition for Wine’s `ws2_32` Winsock DLL plus Unix sidecar.
- **Important symbols/configuration:** `MODULE=ws2_32.dll`, `UNIXLIB=ws2_32.so`, `IMPORTLIB=ws2_32`, `EXTRADEFS=-D_WS2_32_`, `VER_PRODUCTVERSION=5,1,2600,5512`.
- **Dependencies:** Delay-loads `dnsapi`, `advapi32`, `iphlpapi`, `user32`; links pthreads via `UNIX_LIBS=$(PTHREAD_LIBS)`.
- **Integration role:** Assembles source set (`async.c`, `inaddr.c`, `protocol.c`, `socket.c`, `unixlib.c`, resources) into the exported Winsock implementation.
- **Risks:** Delay-import failures change runtime behavior late; resource/data-file consistency depends on `rsrc.rc`.
- **Study notes:** Good entry point for module boundaries and platform split (Win32-facing DLL + Unix backend).

## FILE: `sources/gaming/wine/dlls/ws2_32/async.c`
- **Purpose:** Implements classic async Winsock lookup APIs (`WSAAsyncGet*`) using threadpool callbacks and window messages.
- **Important symbols/configuration:** `async_query_header` + typed query structs; `run_query()` handle generator; `async_worker()` posts completion via `PostMessageW`; copy helpers `copy_he/copy_pe/copy_se`.
- **Dependencies:** Uses internal `gethostby*`, `getproto*`, `getserv*`; Win32 threadpool (`TrySubmitThreadpoolCallback`) and messaging (`HWND`, `uMsg`).
- **Integration role:** Bridges synchronous resolver/database routines into WinSock 1.x async message model.
- **Risks:** `WSACancelAsyncRequest` is stubbed; no real cancellation/handle tracking; potential app-compat gaps around cancellation and lifetime expectations.
- **Study notes:** Completion payload is `MAKELPARAM(needed_or_0, error)` pattern; buffer sizing semantics matter for compatibility.

## FILE: `sources/gaming/wine/dlls/ws2_32/hosts`
- **Purpose:** Minimal hosts database payload embedded as resource data.
- **Important symbols/configuration:** Commented localhost mapping (`# 127.0.0.1 localhost`), effectively empty active entries.
- **Dependencies:** Loaded via resource mapping in `rsrc.rc`; accessed through TCP/IP database path logic in `protocol.c` consumers.
- **Integration role:** Fallback/static name database artifact packaged with DLL.
- **Risks:** Sparse content may diverge from app expectations relying on rich hosts defaults.
- **Study notes:** Confirm at runtime whether this file or system database path is actually used in target environment.

## FILE: `sources/gaming/wine/dlls/ws2_32/inaddr.c`
- **Purpose:** Exports Winsock global IPv4/IPv6 constant address objects.
- **Important symbols/configuration:** `in4addr_*` and `in6addr_*` constants initialized from `IN4ADDR_*_INIT` / `IN6ADDR_*_INIT` macros.
- **Dependencies:** `winsock2.h`, `mstcpip.h`, `ws2ipdef.h`.
- **Integration role:** Provides linker-visible constants expected by apps/static imports.
- **Risks:** Mostly low-risk data definitions; correctness depends on header macro definitions.
- **Study notes:** This file is API-surface completeness work, not behavior logic.

## FILE: `sources/gaming/wine/dlls/ws2_32/networks`
- **Purpose:** Minimal networks database payload.
- **Important symbols/configuration:** One loopback-style entry (`# loopback 127`) commented out.
- **Dependencies:** Embedded through `rsrc.rc`.
- **Integration role:** Part of legacy TCP/IP text database bundle.
- **Risks:** Effectively empty content; legacy callers parsing networks may get no useful data.
- **Study notes:** Similar status to `hosts`: likely compatibility artifact more than actively used path.

## FILE: `sources/gaming/wine/dlls/ws2_32/protocol`
- **Purpose:** Static protocol name/number table (e.g., `tcp 6`, `udp 17`, IPv6 variants).
- **Important symbols/configuration:** Text rows with canonical name, number, aliases.
- **Dependencies:** Parsed by `get_next_protocol()` in `protocol.c`.
- **Integration role:** Backing store for `getprotobyname()` / `getprotobynumber()` behavior.
- **Risks:** Data quality directly affects lookup accuracy.
- **Study notes:** Check for parity with Windows expectations if protocol lookup regressions appear.

## FILE: `sources/gaming/wine/dlls/ws2_32/protocol.c`
- **Purpose:** Protocol-level and name/service/address conversion layer: `getaddrinfo*`, `getnameinfo*`, `gethostby*`, `getproto*`, `getserv*`, inet conversion APIs, and many namespace/service-class stubs.
- **Important symbols/configuration:**  
  - Unix bridge macro `WS_CALL(...)` (`WINE_UNIX_CALL` to `ws_unix_*`).  
  - DNS-only path `dns_only_query()` using `DnsQuery_A` for `AI_DNS_ONLY`.  
  - Wide/ANSI conversion helpers (`addrinfo_AtoW`, `addrinfo_WtoA`, list converters).  
  - Async `GetAddrInfoExW` flow via threadpool callback + OVERLAPPED completion.  
  - Parser helpers for `protocol` and `services` text DB files (`get_next_protocol`, `get_next_service`).  
  - Local-IP enumeration from adapters/routes (`get_local_ips`) for local hostname handling.
- **Dependencies:** `dnsapi`, registry/file APIs, IP helper APIs (`GetAdaptersInfo`, routing tables), ntdll RTL IP string conversion helpers, per-thread buffers from `socket.c` (`get_per_thread_data`).
- **Integration role:** Core resolver and text-database compatibility layer between WinSock API and Wine Unix/network backend; shares memory/lifetime conventions with thread-local scratch buffers.
- **Risks:**  
  - Many APIs are stubbed (`GetAddrInfoExCancel`, service class / namespace management family).  
  - `freeaddrinfo()` frees one allocation block by design; callers expecting per-node allocations would break if allocator strategy changes.  
  - Behavior differences possible in IDN handling, DNS-only flags, and local-hostname fallback logic.
- **Study notes:** Focus testing on edge semantics: empty node/service, `AI_*` flags, OVERLAPPED completion rules, and parser behavior for malformed DB lines.

## FILE: `sources/gaming/wine/dlls/ws2_32/rsrc.rc`
- **Purpose:** Embeds TCP/IP database text files as Win32 resources.
- **Important symbols/configuration:** `WINE_DATA_FILE` IDs: `1 hosts`, `2 networks`, `3 protocol`, `4 services`; explicit `@makedep` entries.
- **Dependencies:** Consumes sibling text files; participates in Wine resource build chain.
- **Integration role:** Ships default network DB artifacts with `ws2_32.dll`.
- **Risks:** Resource ID or filename drift would break runtime file expectations.
- **Study notes:** Keep these IDs stable if external code depends on them.

## FILE: `sources/gaming/wine/dlls/ws2_32/services`
- **Purpose:** Static service-name/port/protocol database (large `/etc/services`-style table).
- **Important symbols/configuration:** Lines like `http 80/tcp`, aliases, dual tcp/udp rows.
- **Dependencies:** Parsed by `get_next_service()` in `protocol.c`.
- **Integration role:** Backing for `getservbyname()` / `getservbyport()`.
- **Risks:** Typos propagate to API results; example anomaly present (`epmap 135/ucp`) may be data bug.
- **Study notes:** Validate suspicious rows and duplicates when debugging service lookup mismatches.

## FILE: `sources/gaming/wine/dlls/ws2_32/socket.c`
- **Purpose:** Main Winsock socket API implementation: startup/cleanup, socket lifecycle, bind/connect/listen/accept, send/recv (sync + overlapped), select/poll/event models, ioctl/setsockopt/getsockopt, protocol enumeration, extension function pointers.
- **Important symbols/configuration:**  
  - `supported_protocols[]` catalog used for `WSAEnumProtocols*` and protocol metadata.  
  - `socket_list` + critical section for handle tracking; `is_valid_socket()` fallback ioctl probe.  
  - `NtStatusToWSAError()` mapping table is central error translation layer.  
  - AFD IOCTL-heavy transport (`NtDeviceIoControlFile`, `IOCTL_AFD_*`) for nearly all operations.  
  - Per-thread storage (`get_per_thread_data`) holds scratch buffers, `SO_OPENTYPE`, sync event.
- **Dependencies:** ntdll/native APIs, AFD device, Winsock structs/constants, helper APIs from `protocol.c` and shared private header.
- **Integration role:** Primary user-facing API surface of `ws2_32`; coordinates with Unix backend and protocol resolver layer while emulating Windows semantics.
- **Risks:**  
  - Large behavior surface with many compatibility quirks; several IOCTLs/options are stubbed or partially implemented.  
  - Correctness depends on exact Windows-like error ordering (socket validity vs pointer checks), which is explicitly handled in places.  
  - Handle tracking vs duplicated handles is subtle; fallback probe helps but raises complexity.
- **Study notes:** For regressions, triage by subsystem: creation/lifecycle, I/O path (`WS2_sendto`/`WS2_recv_base`), eventing (`select`/`WSAPoll`/`WSAEventSelect`), and option/ioctl translation.

