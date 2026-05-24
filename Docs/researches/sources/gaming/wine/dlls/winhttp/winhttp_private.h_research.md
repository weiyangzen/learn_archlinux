# Research: sources/gaming/wine/dlls/winhttp/winhttp_private.h

Source group: `group-019774-9710328da013`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winhttp/session.c`

**Purpose**
- Core WinHTTP handle lifecycle and behavior for `SESSION`, `CONNECT`, and `REQUEST` objects.
- Implements major public APIs: `WinHttpOpen/Connect/OpenRequest/CloseHandle/QueryOption/SetOption`, proxy discovery/config, proxy-for-url, status callbacks, timeout APIs, HTTP date conversion helpers.

**Important symbols / configuration**
- Defaults: `DEFAULT_CONNECT_TIMEOUT=20000`, `DEFAULT_SEND_TIMEOUT=30000`, `DEFAULT_RECEIVE_TIMEOUT=30000`, websocket buffers default `32768`.
- Object vtables: `session_vtbl`, `connect_vtbl`, `request_vtbl` drive polymorphic option handling + destruction.
- Callback dispatch: `send_callback()` with `recursion_count` tracking.
- Proxy logic:
  - Static/default proxy read/write via registry (`WinHttpGetDefaultProxyConfiguration`, `WinHttpSetDefaultProxyConfiguration`).
  - IE user proxy parsing (`WinHttpGetIEProxyConfigForCurrentUser`).
  - PAC autodetect via DHCP/DNS (`WinHttpDetectAutoProxyConfigUrl`) with cache + `NotifyAddrChange` invalidation.
  - PAC script download/cache/evaluation (`download_script`, `run_script`, `parse_script_result`).
- Many options are partial/stubbed (`FIXME`) though accepted or returning placeholder values.

**Dependencies**
- Internal: `winhttp_private.h` object model, queues, netconn, cookies, auth.
- Windows APIs: registry, crypto cert APIs, SChannel/SSPI attrs, DHCP, IP Helper, Winsock name/address APIs.
- Uses its own WinHTTP APIs internally (`download_script` calls `WinHttpOpen/Connect/OpenRequest/...`).

**Integration role**
- Central orchestration layer connecting URL parsing, transport (`netconn`), auth/cert handling, proxy resolution, and async callback semantics.
- Seeds request/socket behavior (timeouts, decompression, redirect policy, websocket buffer sizes) inherited down handle hierarchy.

**Risks**
- Stub/partial options may create behavioral mismatches vs native WinHTTP.
- PAC script caching is simple (60s, URL-only key), may be stale/insufficient for edge cases.
- Proxy bypass parsing is basic (`;` or space split, wildcard rules handcrafted).
- Async callback recursion/path complexity can hide reentrancy bugs.

**Study notes**
- Track inheritance path: `session -> connect -> request` fields copied at creation.
- For debugging behavior differences, search `FIXME` branches first.
- Proxy/autoproxy path is large; map flow: detect URL -> download PAC -> run script -> parse `"PROXY"` result.

---

## `sources/gaming/wine/dlls/winhttp/socket.c`

**Purpose**
- WebSocket implementation for WinHTTP: upgrade completion, send/receive framing, ping/pong handling, shutdown/close state machine, async queue-based operation.

**Important symbols / configuration**
- Entry APIs: `WinHttpWebSocketCompleteUpgrade`, `...Send`, `...Receive`, `...Shutdown`, `...Close`, `...QueryCloseStatus`.
- Socket states: `SOCKET_STATE_OPEN/SHUTDOWN/CLOSED`.
- RFC6455 framing constants/opcodes; client frames are masked (`RtlGenRandom` mask).
- Async mechanics:
  - Queues: `send_q`, `recv_q`.
  - Counters: `pending_noncontrol_send`, `pending_sends`, `pending_receives`.
  - Completion callbacks mapped to WinHTTP status callbacks (`WRITE_COMPLETE`, `READ_COMPLETE`, `REQUEST_ERROR`, etc.).
- Keepalive option implemented: `WINHTTP_OPTION_WEB_SOCKET_KEEPALIVE_INTERVAL` (minimum `15000ms`).

**Dependencies**
- Internal queue/task engine and object model from `winhttp_private.h`.
- Transport through `netconn_send/recv/wait_overlapped_result/cancel_io/set_timeout`.
- Callback dispatch uses shared `send_callback()` from session layer.

**Integration role**
- Consumes upgraded `request->netconn` and becomes dedicated websocket handle object.
- Bridges low-level frame protocol to WinHTTP public API + async callback contract.

**Risks**
- Fragmentation and async send interlocks are complex; ordering/race issues are possible.
- Several protocol error paths collapse to `ERROR_WINHTTP_INVALID_SERVER_RESPONSE`; limited diagnostics.
- Some opcodes/features are intentionally unsupported; strict validation may reject nonstandard peers.

**Study notes**
- Key control flow: `WinHttpWebSocketSend/Receive` -> queue/sync path -> `send_frame`/`receive_frame`.
- Close handshake behavior is split between `Shutdown` (send close) and `Close` (complete handshake + drain).

---

## `sources/gaming/wine/dlls/winhttp/url.c`

**Purpose**
- URL parse/build helpers backing WinHTTP APIs:
  - `WinHttpCrackUrl` (decompose URL into `URL_COMPONENTS`)
  - `WinHttpCreateUrl` (compose URL from components)

**Important symbols / configuration**
- Supported schemes limited to `http`/`https`; others return `ERROR_WINHTTP_UNRECOGNIZED_SCHEME`.
- Flags handling:
  - `ICU_ESCAPE` escapes path/extra components.
  - `ICU_DECODE` decodes `%xx`.
- Helpers: `set_component`, `parse_port`, `escape_string`, `get_url_length`, `uses_default_port`.

**Dependencies**
- Mostly self-contained plus Win32 string/error APIs.
- Relied on by session logic (`build_url`, PAC URL handling via `WinHttpCrackUrl`).

**Integration role**
- Canonical URL normalization/parsing layer used by request option querying and PAC downloader setup.

**Risks**
- Escape/decode behavior is narrow (byte-oriented; rejects >`0xff` during escaping).
- Parsing behavior is strict and may differ from browsers for unusual URLs.

**Study notes**
- Understand `URL_COMPONENTS` contract (`dw*Length` semantics with caller buffers) to avoid misreading overflow behavior.
- `ERROR_INSUFFICIENT_BUFFER` is used as normal sizing signal.

---

## `sources/gaming/wine/dlls/winhttp/winhttp.spec`

**Purpose**
- Wine export definition for `winhttp.dll` ABI: stdcall signatures and exported symbol list.

**Important symbols / configuration**
- Exports classic WinHTTP APIs plus newer proxy resolver/result APIs.
- Presence of symbol here does not imply full implementation; many resolver APIs in `session.c` are stubbed.

**Dependencies**
- Build/link interface file consumed by Wine build system.
- Must align with function implementations and calling conventions.

**Integration role**
- Contract boundary between external callers and internal C implementations across module files.

**Risks**
- Signature drift between spec and implementation can cause ABI/runtime corruption.
- Exporting stubbed APIs may mislead callers expecting full behavior.

**Study notes**
- Useful checklist when auditing missing coverage: compare `.spec` exports against non-`FIXME` implementations.

---

## `sources/gaming/wine/dlls/winhttp/winhttp_private.h`

**Purpose**
- Internal architecture header defining WinHTTP object model, shared structs, enums, and cross-file function contracts.

**Important symbols / configuration**
- Base polymorphic handle: `struct object_header` + `object_vtbl`.
- Core objects: `session`, `connect`, `request`, `socket`, `netconn`, `hostdata`.
- Async infrastructure: `queue`, `task_header`, specific task payload structs.
- WebSocket protocol enums and buffers (`socket_opcode`, fragment tracking, reason buffer size 123).
- Key constants: `READ_BUFFER_SIZE`, `MIN_WEBSOCKET_SEND_BUFFER_SIZE`.

**Dependencies**
- Includes OLE/SSPI/Crypto and Wine list utilities.
- Declares interfaces implemented in other compilation units (`netconn_*`, queue APIs, header/cookie/auth helpers).

**Integration role**
- Single shared schema ensuring all winhttp source files interoperate on handle lifetimes, async tasks, and transport/auth APIs.

**Risks**
- Tight coupling: struct layout changes can silently break multiple modules.
- Concurrency-sensitive fields (`volatile LONG`, locks) require strict consistency with implementation assumptions.

**Study notes**
- Start here for codebase navigation: object fields explain most option/query/set behavior in `session.c` and websocket behavior in `socket.c`.

---

## `sources/gaming/wine/dlls/winhttp/winhttp_tlb.idl`

**Purpose**
- Type library build input for WinHTTP COM type info; includes `httprequest.idl`.

**Important symbols / configuration**
- `#pragma makedep regtypelib` indicates typelib generation dependency.
- Minimal file; acts as integration hook rather than containing interfaces itself.

**Dependencies**
- Depends on `httprequest.idl` definitions and Wine typelib toolchain.

**Integration role**
- Supports COM/automation-facing metadata registration for WinHTTP-related type information.

**Risks**
- If included IDL changes without matching typelib expectations, automation clients may break.

**Study notes**
- Functional behavior is elsewhere; this file matters for build/registration pipeline and COM metadata availability.

