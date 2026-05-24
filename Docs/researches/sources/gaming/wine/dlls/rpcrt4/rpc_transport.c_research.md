# Research: sources/gaming/wine/dlls/rpcrt4/rpc_transport.c

Source group: `group-019386-afe05c954d44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/rpcrt4/rpc_epmap.c`
- **Purpose:** Implements endpoint-mapper interactions for Wine RPC: register/unregister endpoints, resolve partially bound client bindings, and build/parse EPM towers.
- **Important symbols/config:** `epm_endpoints[]` hard-codes mapper endpoints (`\\pipe\\epmapper`, `135`, `593`, etc.); `start_rpcss()` auto-starts `RpcSs` (30s poll loop); `is_epm_destination_local()` gates local recovery behavior.
- **Core flows:** `epm_register()`/`RpcEpRegister*()` build `ept_entry_t` towers and call `ept_insert`; `RpcEpUnregister()` builds similar entries; `RpcEpResolveBinding()` maps interface tower to endpoint via `ept_map`.
- **Tower handling:** `TowerConstruct()` prepends object/syntax UUID floors then calls `RpcTransport_GetTopOfTower`; `TowerExplode()` validates UUID floors and delegates transport floor parsing to `RpcTransport_ParseTopOfTower`.
- **Dependencies:** SCM APIs (`OpenSCManagerW`, `StartServiceW`), RPCRT4 binding internals (`RpcBindingCopy`, `RPCRT4_ResolveBinding`), EPM stubs (`ept_insert`, `ept_map`), transport helpers (`RpcTransport_*`), SEH wrappers.
- **Integration role:** Bridge between interface registration and transport-specific address encoding; used by client bind resolution and server endpoint publication.
- **Risks:** In `epm_register()`, object UUID copy appears indexed as `entries[i * UuidVector->Count]` (missing `+ j`), so multi-object registrations may write wrong objects; local retry logic only for `RPC_S_SERVER_UNAVAILABLE`; exception-to-status mapping is coarse (`status = status2` with FIXME).
- **Study notes:** Compare `epm_register()` vs `RpcEpUnregister()` indexing behavior; verify intended unregister RPC (`ept_insert` use is notable); inspect registry/auth behavior around endpoint-resolution auth suppression.

## `sources/gaming/wine/dlls/rpcrt4/rpc_message.c`
- **Purpose:** Packet construction/parsing, fragmentation, auth wrapping, send/receive orchestration, syntax negotiation, and async notification plumbing.
- **Important symbols/config:** `AUTH_ALIGNMENT` fixed to 16; packet-type helpers (`packet_has_body`, `packet_has_auth_verifier`, `packet_does_auth_negotiation`); status mapping (`RPC2NCA_STATUS`, `NCA2RPC_STATUS`).
- **Core send path:** `RPCRT4_Send()` may run auth negotiation first; `RPCRT4_SendWithAuth()` fragments payload, applies auth trailer/sign/encrypt via `rpcrt4_conn_secure_packet`, writes via `rpcrt4_conn_write`.
- **Core receive path:** `RPCRT4_ReceiveWithAuth()` reassembles fragments, validates flags/auth consistency, reallocates on exceeded `alloc_hint`, verifies/decrypts per fragment when authorized.
- **HTTP support pieces:** builders/parsers for RPC-over-HTTP control packets (`RPCRT4_BuildHttp*`, `RPCRT4_ParseHttp*`, `RPCRT4_IsValidHttpPacket`), with several protocol-detail FIXMEs.
- **Dependencies:** RPC connection ops (`rpcrt4_conn_*`), SSPI (`EncryptMessage`, `InitializeSecurityContextW`, `AcceptSecurityContext`, etc.), binding/open APIs, packet structs from `rpc_defs.h`.
- **Integration role:** Central message engine used by both client call APIs (`I_RpcSend*`, `I_RpcReceive`) and server-side packet handling paths.
- **Risks:** Multiple TODO/FIXME paths in HTTP payload semantics and auth negotiation accumulation; at least one error-path leak pattern exists (`RPCRT4_ClientConnectionAuth()` returns on auth failure after allocating `out_buffer`); many raw casts over wire buffers rely on layout/alignment assumptions.
- **Study notes:** Trace a full authenticated call through `I_RpcGetBuffer` → `I_RpcSendReceive` → `RPCRT4_SendWithAuth`/`RPCRT4_ReceiveWithAuth`; verify hard-error reconnect behavior in `I_RpcReceive()`.

## `sources/gaming/wine/dlls/rpcrt4/rpc_message.h`
- **Purpose:** Public/internal declarations for RPC message-layer builders, send/receive/auth helpers, HTTP control parsing, and status conversion.
- **Important symbols:** Function contracts for `RPCRT4_Send*`, `RPCRT4_ReceiveWithAuth`, `RPCRT4_Build*Header`, `RPCRT4_default_*` auth/security hooks.
- **Dependencies:** Includes `rpc_defs.h`; ties together message logic with `RpcConnection`, `RpcPktHdr`, `RPC_MESSAGE`, `RpcAuthVerifier`.
- **Integration role:** Interface boundary used by transport, server, and association modules to call message-layer functionality consistently.
- **Risks:** Header/API drift risk is high because many declarations map to complex behavior in `rpc_message.c`; signature mismatches would be hard to detect without compile coverage.
- **Study notes:** Use this as the call-map index before diving into implementation paths.

## `sources/gaming/wine/dlls/rpcrt4/rpc_server.c`
- **Purpose:** Implements RPC server runtime: protseq lifecycle, interface registration, listen/start-stop, bind/request/auth3 processing, dispatch, and server auth registration.
- **Important symbols/config:** Global lists (`protseqs`, `server_interfaces`, `server_registered_auth_info`), locks (`server_cs`, `listen_cs`, `server_auth_info_cs`), listen state (`std_listen`, `listen_count`, `listen_done_event`).
- **Core flows:** `RpcServerUseProtseq*` registers/open endpoints; `RpcServerListen` starts per-protseq server threads; `RPCRT4_io_thread` receives packets and dispatches `PKT_BIND`/`PKT_REQUEST`/`PKT_AUTH3`; `process_request_packet()` executes MIDL dispatch and builds response/fault.
- **Dependencies:** `rpc_transport` for endpoint open/listen and connection handoff; `rpc_message` for packet decode/encode/auth; `rpc_assoc` for server associations/context handles; SSPI auth package lookup/acquire.
- **Integration role:** Server control plane and execution plane glue between transport sockets/pipes and interface dispatch tables.
- **Risks:** `process_auth3_packet()` ignores internal auth error for wire response (`returns RPC_S_OK` with FIXME); multiple stubs in mgmt APIs; threaded lifecycle is lock/event-heavy and sensitive to races; some auth output buffers created in bind handling are not obviously reclaimed in this unit.
- **Study notes:** Read alongside `rpc_transport.c` to understand server-thread state transitions (`signal_state_changed` + `server_ready_event`) and connection ownership/refcount rules.

## `sources/gaming/wine/dlls/rpcrt4/rpc_server.h`
- **Purpose:** Defines server-side core structs and transport-protseq vtable for server operation.
- **Important symbols:** `RpcServerProtseq`, `protseq_ops`, `RpcServerInterface`; exports for `RPCRT4_new_client`, `rpcrt4_get_protseq_ops`, cleanup helpers.
- **Dependencies:** `rpc_binding.h` and `wine/list.h`; consumed by server and transport modules.
- **Integration role:** Shared schema for server registration/listening infrastructure and protocol-specific backend implementations.
- **Risks:** Tight coupling between struct fields and lock annotations in comments; misuse can cause subtle threading bugs.
- **Study notes:** Treat field comments (`CS ...`) as concurrency contract when tracing modifications.

## `sources/gaming/wine/dlls/rpcrt4/rpc_transport.c`
- **Purpose:** Transport backend layer for RPCRT4 across `ncacn_np`, `ncalrpc`, `ncacn_ip_tcp`, and `ncacn_http`; includes connection lifecycle, I/O ops, tower encode/decode, and protocol/protseq registries.
- **Important symbols/config:** `conn_protseq_list[]` (per-protocol connection ops), `protseq_list[]` (server listener ops), `DEFAULT_NCACN_HTTP_TIMEOUT`, `HTTP_IDLE_TIME`; `RPCRT4_CreateConnection` / `RPCRT4_ReleaseConnection`.
- **Named pipe paths:** NP and ncalrpc use overlapped I/O with event caching (`get_np_event`/`release_np_event`), listen handoff spawning, impersonation fallback to `ImpersonateNamedPipeClient`.
- **TCP paths:** address resolution via `getaddrinfo`, nonblocking sockets, event-based wait (`WSAEventSelect`), accept-handoff into spawned connection.
- **HTTP paths:** WinINet async connect/open/read/write, RPC proxy connect headers, flow-control packets, optional credential auth schemes (Basic/NTLM/Negotiate), idle keepalive timer thread.
- **Tower integration:** `RpcTransport_GetTopOfTower`/`RpcTransport_ParseTopOfTower` delegate to transport-specific `get_top_of_tower`/`parse_top_of_tower`, enabling endpoint mapper interoperability.
- **Dependencies:** Win32 file/pipe APIs, NT native I/O (`NtReadFile`, `NtFsControlFile`), Winsock, WinINet, SSPI, RPC message/auth helpers.
- **Integration role:** Concrete data plane under `rpc_message` and `rpc_server`; all read/write/open/handoff/auth hook behavior is selected through per-protseq ops.
- **Risks:** Several unimplemented/stubbed edges (`ncacn_http` server handoff assert, server-listening checks for tcp/http returning `RPC_S_ACCESS_DENIED`, FIXME flows in HTTP control handling); complex async/refcount cancellation logic in HTTP path is error-prone; connection field replacement during handoff may leak prior duplicated address strings.
- **Study notes:** Start from `conn_protseq_list[]` and trace one protseq end-to-end (open, read/write, close, tower parse). Then read connection refcount/release logic to understand ownership guarantees across listener and worker threads.

