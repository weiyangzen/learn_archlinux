# Research: sources/gaming/wine/dlls/wsock32/wsock32.spec

Source group: `group-019850-f167ad951b10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wsock32/Makefile.in`
- **Purpose**: Build definition for Wine’s `wsock32.dll` compatibility module (Winsock 1-era surface).
- **Important configuration**
  - `MODULE = wsock32.dll`, `IMPORTLIB = wsock32`
  - `IMPORTS = mswsock ws2_32 iphlpapi` shows this DLL is mostly a shim over Winsock2 + Microsoft extensions + IP helper APIs.
  - `SOURCES`: `protocol.c`, `service.c`, `socket.c`
  - `VER_PRODUCTVERSION = 4,0,0,0` (legacy-style versioning).
- **Dependencies**: Link-time dependency on `ws2_32`, `mswsock`, `iphlpapi`.
- **Integration role**: Central wiring point that assembles the wsock32 compatibility layer from three implementation units.
- **Risks / study notes**
  - Behavior correctness depends heavily on imported DLL semantics; this project file itself has minimal logic.
  - Version pinning may matter for app compatibility checks.

### `sources/gaming/wine/dlls/wsock32/protocol.c`
- **Purpose**: Implements protocol-related wsock32 exports not directly forwarded, including legacy protocol enumeration adapters.
- **Important symbols**
  - `WSOCK32_inet_network`: implemented as `ntohl(inet_addr(cp))`.
  - `WSOCK32_getnetbyname`: unsupported; logs `ERR` and returns `NULL`.
  - `map_service`: maps `XP1_*` flags (`WSAPROTOCOL_INFO`) to legacy `XP_*` flags (`PROTOCOL_INFO`).
  - `EnumProtocolsA/W`: wraps `WSAEnumProtocolsA/W`, transforms structures, and packs protocol name strings into caller buffer.
- **Dependencies**
  - Winsock2 APIs: `WSAEnumProtocolsA/W`, `WSAGetLastError`, `inet_addr`, `ntohl`.
  - Heap APIs: `HeapAlloc`, `HeapFree`, `GetProcessHeap`.
  - NSP/Winsock legacy structs from `nspapi.h`.
- **Integration role**
  - Bridges Winsock2 protocol metadata to Winsock1-compatible `PROTOCOL_INFOA/W` layouts expected by old apps.
- **Risks**
  - Buffer-size contract is strict; caller must supply `buflen` and enough space for struct array + fixed-size protocol strings.
  - `getnetbyname` remains unimplemented (possible app breakage if hard-required).
  - String packing assumes fixed `WSAPROTOCOL_LEN+1` per protocol name.
- **Study notes**
  - This file is a clear adapter layer pattern: query WSA size first, allocate temp WSA buffer, remap/copy into legacy output.

### `sources/gaming/wine/dlls/wsock32/service.c`
- **Purpose**: Implements legacy service-discovery/registration wsock32 exports; currently mostly stubs.
- **Important symbols**
  - Stubbed and return `SOCKET_ERROR` + `SetLastError(ERROR_CALL_NOT_IMPLEMENTED)`:
    - `GetAddressByNameA/W`
    - `GetTypeByNameA/W`
    - `SetServiceA/W`
    - `GetServiceA/W`
  - Extensive comments document expected semantics and that these APIs are obsolete Winsock 1.1 Microsoft extensions.
- **Dependencies**
  - Win32 error handling (`SetLastError`, `ERROR_CALL_NOT_IMPLEMENTED`)
  - Winsock and NSP types (`winsock2.h`, `nspapi.h`, `wtypes.h`)
  - Wine debug logging (`FIXME`)
- **Integration role**
  - Export-presence compatibility: allows binaries to load and detect “not implemented” behavior rather than missing entrypoints.
- **Risks**
  - Functional gaps for apps that rely on these APIs beyond graceful degradation.
  - `GetServiceW` signature uses `LPSTR lpServiceName` in shown code; worth checking against intended wide-character API expectations.
- **Study notes**
  - This file is primarily compatibility scaffolding, not active network functionality.

### `sources/gaming/wine/dlls/wsock32/socket.c`
- **Purpose**: Implements wsock32 socket-related compatibility functions and undocumented `WsControl`.
- **Important symbols**
  - `_remap_optname`: remaps legacy Winsock1 `IPPROTO_IP` option numbers to Winsock2 values.
  - `WS1_setsockopt` / `WS1_getsockopt`: wrappers applying `_remap_optname`.
  - `WsControl(protocol, action, ...)`: partial implementation of undocumented Win95/98 API.
    - Handles `WSCNTL_TCPIP_QUERY_INFO` with multiple `toi_id` / entity-class branches.
    - Uses `iphlpapi` calls to synthesize interface/entity lists, stats, route table, ARP table, TCP table, IP address row.
    - Returns Win32-style errors (`ERROR_LOCK_VIOLATION`, `ERROR_BAD_ENVIRONMENT`, etc.) to mimic observed legacy behavior.
  - `WSCNTL_TCPIP_ICMP_ECHO`: stub logging only.
  - `WSARecvEx`: calls `recv`; notes incomplete `MSG_PARTIAL` semantics.
  - `s_perror`: stub.
- **Dependencies**
  - Winsock: `setsockopt`, `getsockopt`, `recv`, `ntohs`.
  - IP Helper API: `GetIfTable`, `GetIfEntry`, `GetIpNetTable`, `GetIpAddrTable`, `GetIpForwardTable`, `GetTcpTable`, `GetIpStatistics`, `GetUdpStatistics`, `GetTcpStatistics`, `GetNumberOfInterfaces`.
  - Memory and Win32 error codes via `HeapAlloc/HeapFree`.
- **Integration role**
  - Core behavioral compatibility layer for old wsock32 consumers, especially tooling expecting `WsControl` quirks.
- **Risks**
  - `WsControl` is explicitly reverse-engineered/partial; comments acknowledge assumptions and potential inaccuracies.
  - Some branches return success with heuristic hacks (e.g., `GetIfEntry` failure for index 1).
  - Several unsupported commands/entities return generic environment errors, which may diverge from native edge-case behavior.
  - ICMP echo and `s_perror` are non-functional stubs.
- **Study notes**
  - Most complex file in module; prioritize test coverage around buffer sizing, entity/class combinations, and table conversion logic.

### `sources/gaming/wine/dlls/wsock32/wscontrol.h`
- **Purpose**: Private header defining constants and structs for undocumented `WsControl` implementation.
- **Important symbols/config**
  - Action codes: `WSCNTL_TCPIP_QUERY_INFO`, `..._SET_INFO`, `..._ICMP_ECHO`, `..._TEST`.
  - Core IDs/types: `TDIEntityID`, `TDIObjectID`.
  - Reverse-engineered `IPRouteEntry` (marked unknown real name/definition).
  - Query constants: `ENTITY_LIST_ID`, `ENTITY_TYPE_ID`, `IP_MIB_TABLE_ENTRY_ID`, `IP_MIB_ADDRTABLE_ENTRY_ID`.
  - Class/type constants: `INFO_CLASS_GENERIC`, `INFO_CLASS_PROTOCOL`, `INFO_TYPE_PROVIDER`.
  - Entity/type constants for interface, ARP, IP, TCP, UDP layers.
- **Dependencies**: Consumed by `socket.c`; designed to mirror observed Windows 9x protocol control internals.
- **Integration role**
  - Contract layer for parsing `WsControl` request/response structures and routing logic.
- **Risks**
  - Explicitly reverse-engineered; constant/struct mismatches can cause subtle wire-format incompatibilities.
  - Naming uncertainty (`IP_MIB_TABLE_ENTRY_ID` comment) signals potential semantic drift.
- **Study notes**
  - Treat as behavioral compatibility map, not authoritative protocol spec.

### `sources/gaming/wine/dlls/wsock32/wsock32.spec`
- **Purpose**: Export table defining wsock32 ordinal/name ABI and forwarding/implementation bindings.
- **Important symbols/configuration**
  - Large set of direct forwards to `ws2_32` for core Winsock calls (`accept`, `bind`, `recv`, `WSAStartup`, etc.).
  - Ordinal `7`/`21` mapped to local wrappers `WS1_getsockopt`/`WS1_setsockopt` for option remapping.
  - Local implementations: `WsControl` (1001), `inet_network` (1100), protocol/service APIs (1111+), `WSARecvEx`, `s_perror`.
  - Extension forwards to `mswsock`: `TransmitFile`, `AcceptEx`, `GetAcceptExSockaddrs`.
  - Multiple commented-out stubs indicate intentionally missing exports.
- **Dependencies**
  - Runtime linkage to `ws2_32` and `mswsock`; local code handles compatibility-only paths.
- **Integration role**
  - Defines external ABI surface and compatibility strategy: “forward where possible, emulate where required, stub where unavoidable.”
- **Risks**
  - Ordinal correctness is critical for legacy binaries.
  - Stubbed/missing functions can still break non-graceful applications despite export presence comments.
- **Study notes**
  - This file is the authoritative map of which behavior is native-forwarded versus Wine-implemented versus absent.

