# Research: sources/gaming/wine/dlls/wininet/netconnection.c

Source group: `group-019778-c99069863d79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wininet/internet.c`

- **Purpose:** Main WinINet API surface and runtime coordinator for Wine (`InternetOpen*`, `InternetConnect*`, `InternetOpenUrl*`, query/set option APIs, URL/time helpers, connectivity checks, async task dispatch, global init/teardown).
- **Important symbols/configuration:**
  - Handle/object lifecycle: `alloc_object`, `get_handle_object`, `WININET_AddRef`, `WININET_Release`, `invalidate_handle`, global `handle_table`.
  - Process/thread state: `g_dwTlsErrIndex` (per-thread last-response storage), `WININET_cs` (global lock), `WININET_hModule`.
  - Global network defaults: `max_conns`, `max_1_0_conns`, `connect_timeout`, `send_timeout`, `receive_timeout`, `data_*_timeout`.
  - Proxy model: `proxyinfo_t`, `global_proxy`, registry path `Software\Microsoft\Windows\CurrentVersion\Internet Settings`, `INTERNET_LoadProxySettings` / `INTERNET_SaveProxySettings`, auto-detect via DHCP/DNS WPAD helpers.
  - URL/time utilities: `InternetCrackUrl*`, `InternetCreateUrl*`, `InternetCanonicalizeUrl*`, `InternetCombineUrl*`, `InternetTimeFrom/ToSystemTime*`.
  - Option routing: `query_global_option`, `set_global_option`, `INET_QueryOption`, `INET_SetOption`, plus app-specific overrides (`APPINFO_QueryOption` / `APPINFO_SetOption`).
- **Dependencies:**
  - Internal modules via `internet.h`: HTTP/FTP/session layers, socket creation, cookie/cache/auth subsystems, callback dispatch.
  - Windows APIs: registry (`Reg*`), WinSock/IP helper (`GetAdaptersAddresses`), DHCP (`DhcpRequestParams`), Schannel-adjacent options, SHLWAPI URL helpers.
  - Resources: `IDS_LANCONNECTION` from `resource.h`.
- **Integration role:** Orchestrates object graph and dispatch to protocol backends; acts as compatibility layer between WinINet semantics and Wine’s HTTP/FTP/netconnection implementations.
- **Risks / behavior gaps:**
  - Many `FIXME`/stubbed APIs return success or partial behavior (`InternetAutodial*`, `InternetAttemptConnect`, zone/privacy APIs, several `InternetSetOption` cases).
  - Global mutable state (`global_proxy`, handle table, global options) can create subtle cross-handle/process behavior differences.
  - A/W and size semantics are complex and easy to regress (bytes vs chars vs terminator conventions).
  - `InternetCheckConnectionW` shells out to `ping` when not forced-connect; command construction is brittle and platform-dependent.
  - Proxy auto-detect and per-connection option handling are partial (some option IDs logged but unimplemented).
- **Study notes:**
  - Trace call chain for common HTTP flow: `InternetOpenW` -> `InternetConnectW` / `InternetOpenUrlW` -> `HTTP_Connect` -> request object methods.
  - For option bugs, inspect dispatch order: handle vtbl -> `INET_*` -> global fallback.
  - For proxy issues, compare registry-backed `INTERNET_LoadProxySettings` vs cached `global_proxy` lifetime (`init_global_proxy`, `free_global_proxy`).
  - For async behavior, follow `alloc_async_task` + `INTERNET_AsyncCall` + callback/error propagation via TLS error buffer.

## FILE: `sources/gaming/wine/dlls/wininet/internet.h`

- **Purpose:** Internal WinINet contract header defining core types, object model, utility helpers, and cross-module function interfaces.
- **Important symbols/configuration:**
  - Core object model: `object_header_t`, `object_vtbl_t`, `WH_TYPE`, internal flags `INET_OPENURL`/`INET_CALLBACKW`.
  - Runtime entities: `appinfo_t`, `http_session_t`, `http_request_t`, `server_t`, `netconn_t`, `req_file_t`, async `task_header_t`.
  - Helper conversions: `strndupW`, `strndupAtoW`, `strdupAtoW`, `strdupWtoA`, `WININET_find_data_WtoA`.
  - Security flags mask: `_SECURITY_ERROR_FLAGS_MASK` and related internal cert flags.
- **Dependencies:** Pulls in `winineti.h`, list utilities (`wine/list.h`), Win32/SChannel/Winsock types used across `internet.c`, `netconnection.c`, HTTP/FTP modules.
- **Integration role:** Single shared ABI for internal WinINet components; vtable design enables protocol/file/request handle polymorphism.
- **Risks:**
  - Tight coupling: many modules depend on these structs directly, so field changes are high-impact.
  - Mixed ownership conventions (malloc/free, addref/release, Win32 alloc APIs) require careful discipline.
  - Inline charset helpers use `CP_ACP`; locale/codepage behavior can diverge from strict UTF handling.
- **Study notes:**
  - Treat `object_vtbl_t` as the primary extension point.
  - Track lifetime via `refs`, `valid_handle`, and child list fields in `object_header_t`.
  - `server_t` + `netconn_t` are the key handshake between connection pooling and TLS state.

## FILE: `sources/gaming/wine/dlls/wininet/netconnection.c`

- **Purpose:** Low-level socket/TLS transport layer for WinINet connections, including socket setup, Schannel handshake, certificate verification, encrypted send/recv, and cleanup.
- **Important symbols/configuration:**
  - TLS setup and fallback: `ensure_cred_handle`, `netcon_secure_connect_setup`, `NETCON_secure_connect`, optional compat credential handle without TLS1.1+.
  - Cert validation: `netconn_verify_cert` maps chain/policy errors to WinINet errors and internal security flags.
  - Transport I/O: `NETCON_send`, `NETCON_recv`, `read_ssl_chunk`, `send_ssl_chunk`, plus `sock_send`/`sock_recv`.
  - Connection lifecycle: `create_netconn`, `close_netconn`, `free_netconn`, `NETCON_unload`, timeout control via `NETCON_set_timeout`.
- **Dependencies:**
  - WinSock (`WSAStartup`, sockets, `setsockopt`, `ioctlsocket`), Schannel/SSPI (`AcquireCredentialsHandleW`, `InitializeSecurityContextW`, `EncryptMessage`/`DecryptMessage`), CryptoAPI chain/policy verification.
  - Uses `server_t` and security flag definitions from `internet.h`.
- **Integration role:** Supplies secure/plain transport primitives consumed by higher HTTP/FTP request/session code; also propagates cert/security state back into `server_t`.
- **Risks / behavior gaps:**
  - TLS handshake/read paths are stateful and complex; partial-buffer and `SECBUFFER_EXTRA` handling has explicit `FIXME`.
  - Compatibility reconnect path uses hardcoded timeout (`500`), which may be fragile.
  - Cert error masking behavior is intentionally Windows-compat driven but non-obvious; easy to break in refactors.
- **Study notes:**
  - Debug TLS failures by following `netconn_verify_cert` decision tree plus `conn->mask_errors`.
  - For intermittent read bugs, inspect `peek_msg`/`extra_buf` transitions in `NETCON_recv` and `read_ssl_chunk`.
  - `NETCON_unload` and credential handle lifetime matter for process shutdown correctness.

## FILE: `sources/gaming/wine/dlls/wininet/resource.h`

- **Purpose:** Numeric resource IDs for WinINet dialogs, controls, and localized strings.
- **Important symbols/configuration:**
  - Dialog IDs: `IDD_INVCERTDLG`, `IDD_AUTHDLG`, `IDD_PROXYDLG`.
  - Control IDs: proxy/auth/cert dialog controls (`IDC_*`).
  - String IDs: `IDS_LANCONNECTION` and certificate/security text IDs (`IDS_CERT_*`).
- **Dependencies:** Consumed by WinINet UI/resource-loading paths (e.g., `LoadStringW` in `InternetGetConnectedStateExW` for LAN connection name).
- **Integration role:** Keeps runtime/UI code decoupled from concrete numeric constants.
- **Risks:**
  - ID collisions or mismatches with `.rc` resources would surface as wrong UI text/dialog wiring.
- **Study notes:**
  - When tracing displayed connection/cert strings, map runtime `LoadStringW` calls back to these IDs first.

