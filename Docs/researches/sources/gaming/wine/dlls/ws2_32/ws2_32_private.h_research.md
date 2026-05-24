# Research: sources/gaming/wine/dlls/ws2_32/ws2_32_private.h

Source group: `group-019842-374747c96b44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ws2_32/unixlib.c`

- **Purpose:** Unix-side implementation of selected `ws2_32` networking/name-resolution calls, translating between Windows Winsock ABI/types/errors and host Unix socket APIs.
- **Important symbols/configuration:**
  - Mapping tables: `addrinfo_flag_map`, `nameinfo_flag_map`, `family_map`, `socktype_map`, `ip_protocol_map`.
  - Translation helpers: `*_to_unix()`, `*_from_unix()`, `errno_from_unix()`, `host_errno_from_unix()`, `addrinfo_err_from_unix()`.
  - Address marshaling: `sockaddr_from_unix()`, `sockaddr_to_unix()`, `union unix_sockaddr`.
  - DNS entry conversion: `hostent_from_unix()`.
  - Stability logic: `sort_addrs_hashed()` with process-local shuffled byte map from `init_hash()` to keep address order stable across repeated lookups.
  - Build/feature gates: `HAVE_GETADDRINFO`, `HAVE_LINUX_GETHOSTBYNAME_R_6`, `HAS_IPX`, `HAS_IRDA`, `_WIN64`.
  - Dispatch arrays: `__wine_unix_call_funcs[]` and (on 64-bit) `__wine_unix_call_wow64_funcs[]`.
- **Dependencies:**
  - POSIX/network: `getaddrinfo`, `getnameinfo`, `gethostbyname(_r)`, `gethostbyaddr(_r)`, `gethostname`, `pthread`, socket headers.
  - Wine/NT internals: `NtQuerySystemInformation`, `NtCurrentTeb()`, debug channels, Unixlib call ABI.
  - Internal contract: `ws2_32_private.h` structs/enums (`get*params`, `ws_unix_funcs_count`, `magic_loopback_addr`).
- **Integration role:** Backend for PE-side `ws2_32` entry points via Unixlib call indices; handles cross-ABI data packing (including WoW64 32-bit pointer layouts) so exported Winsock APIs can run against host networking stack.
- **Risks:**
  - Unhandled families/protocols/flags fall into `FIXME` paths; behavior may degrade for uncommon transports/options.
  - `WS_AF_UNSPEC` length-based fallback in `sockaddr_to_unix()` is heuristic and potentially ambiguous.
  - Legacy resolver paths rely on mutex/non-reentrant APIs when `_r` variants are unavailable.
  - Buffer-size contracts are strict; caller mistakes surface as `ERROR_INSUFFICIENT_BUFFER`.
- **Study notes:**
  - Trace flow: `unix_getaddrinfo()` -> map hints -> Unix call -> dedupe (`addrinfo_in_list`) -> pack contiguous WS structs.
  - Verify WoW64 packers (`put_addrinfo32`, `put_hostent32`) whenever struct fields/order change.
  - Keep `enum ws_unix_funcs` order synchronized with dispatch arrays (`C_ASSERT` enforces count only).

## FILE: `sources/gaming/wine/dlls/ws2_32/ws2_32.spec`

- **Purpose:** Export-definition file for `ws2_32.dll`; declares exported functions, ordinals, calling conventions, forwarders, and stubs.
- **Important symbols/configuration:**
  - Core BSD-socket ordinals `1–23` (`accept`, `bind`, `connect`, `socket`, etc.).
  - Legacy resolver ordinals (`51–57`) and WSA management ordinals (`101+`).
  - Named exports (`@`) for extended APIs (`GetAddrInfoW`, `WSASocketA/W`, `WSAPoll`, `inet_pton`, etc.).
  - Forwarded exports to `kernel32` (`WSAResetEvent`, `WSASetEvent`, `WSAWaitForMultipleEvents`).
  - Explicit stubs: `WEP`, `WSCUpdateProvider`, `WSCWriteNameSpaceOrder`.
- **Dependencies:** Must match concrete implementations in ws2_32 sources (and any forwarder targets) with exact signatures/ABI.
- **Integration role:** Authoritative DLL ABI surface for Wine loader/linking and app compatibility, including ordinal-based imports used by older software.
- **Risks:**
  - Signature/ordinal drift can cause hard ABI breakage.
  - Stubbed functions may fail apps expecting full provider-management behavior.
  - Forwarder mismatches can introduce semantic differences vs native `ws2_32`.
- **Study notes:**
  - Cross-check each non-stub export against implementation presence/tests.
  - Treat ordinal entries as compatibility-critical; avoid renumbering/retyping.

## FILE: `sources/gaming/wine/dlls/ws2_32/ws2_32_private.h`

- **Purpose:** Internal shared header for `ws2_32` implementation, including helper utilities, per-thread state, and Unixlib call parameter contracts.
- **Important symbols/configuration:**
  - `DECLARE_CRITICAL_SECTION(cs)` macro for static critical sections with debug metadata.
  - `strdupWtoA()` WCHAR->ACP conversion helper.
  - `magic_loopback_addr` sentinel (`127.12.34.56`) used for loopback translation behavior.
  - `struct per_thread_data` buffers/state for resolver/protocol/service APIs.
  - Unixlib argument structs: `getaddrinfo_params`, `gethostbyaddr_params`, `gethostbyname_params`, `gethostname_params`, `getnameinfo_params`.
  - `enum ws_unix_funcs` indices ending in `ws_unix_funcs_count`.
- **Dependencies:** Broad Win32/Winsock/Wine internal headers (`winsock2`, `ws2tcpip`, `ws2spi`, `wine/unixlib.h`, `wine/afd.h`, etc.).
- **Integration role:** Defines the PE<->Unix boundary data layout and function index contract used directly by `unixlib.c` dispatch tables.
- **Risks:**
  - Changing param structs or enum ordering without synchronized Unix-side updates can break calls silently.
  - `strdupWtoA()` uses `CP_ACP`, so behavior depends on active ANSI code page.
- **Study notes:**
  - Consider this header the ABI spec for internal Unixlib calls in `ws2_32`.
  - Any new Unixlib function requires coordinated updates: enum, param struct, Unix dispatch array, and caller side.

