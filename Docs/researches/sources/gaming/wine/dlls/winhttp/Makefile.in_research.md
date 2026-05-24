# Research: sources/gaming/wine/dlls/winhttp/Makefile.in

Source group: `group-019773-fb157cb95839`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/winhttp/Makefile.in`
- **Purpose:** Build recipe for Wine’s `winhttp.dll` module and import library.
- **Important config/symbols:** `MODULE=winhttp.dll`, `IMPORTLIB=winhttp`, `_WINHTTP_INTERNAL_` via `EXTRADEFS`, zlib wiring via `ZLIB_PE_LIBS`/`ZLIB_PE_CFLAGS`, delayed imports for crypto/security/network helper DLLs, XP-era version metadata `5,1,2600,2180`.
- **Dependencies:** Core Win32 libs (`uuid`, `user32`, `advapi32`, `ws2_32`), `jsproxy`, zlib, delayed `crypt32`/`secur32`/`iphlpapi`/`dhcpcsvc`.
- **Integration role:** Defines compilation/link surface for all `winhttp` sources (`cookie.c`, `handle.c`, `main.c`, `net.c`, `request.c`, `session.c`, `socket.c`, `url.c`, typelib IDL).
- **Risks:** Delay-load failures at runtime can shift errors from build-time to execution-time; version stamping may affect app compatibility heuristics.
- **Study notes:** Track zlib usage paths in `request.c` (gzip/deflate) and security stack paths in `net.c`/`request.c`.

## `sources/gaming/wine/dlls/winhttp/cookie.c`
- **Purpose:** In-memory cookie cache per session, parsing `Set-Cookie`, and injecting `Cookie:` request headers.
- **Important symbols/config:** `struct cookie`, `struct domain`, `session->cookie_cache`, `set_cookies()`, `add_cookie_headers()`, `domain_match()`, `parse_cookie()`, `parse_attr()`.
- **Dependencies:** Wine list utilities, request/session/connect structs from `winhttp_private.h`, header insertion via `add_request_headers()`.
- **Integration role:** Called from response path (`record_cookies` in `request.c`) and send path (`send_request` adds cookie headers unless cookies disabled).
- **Risks:** Domain matching uses substring logic (`wcsstr`) for partial match, which is weaker than strict RFC host boundary checks; limited attribute handling (`FIXME` for many attrs: expiry/secure/httpOnly/sameSite not implemented); path matching is prefix-based and simplistic.
- **Study notes:** Good candidate for standards-compliance hardening (public suffix/domain-dot rules, secure-only over TLS, expiry persistence, attribute parser completeness).

## `sources/gaming/wine/dlls/winhttp/handle.c`
- **Purpose:** Global WinHTTP handle table + object lifetime management (refcounted headers backing `HINTERNET` values).
- **Important symbols/config:** Global `handles[]`, `next_handle`, `max_handles`, `handle_cs`, `HANDLE_CHUNK_SIZE`; APIs `alloc_handle()`, `free_handle()`, `grab_object()`, `addref_object()`, `release_object()`.
- **Dependencies:** `object_header` vtable (`destroy`, optional `handle_closing`), callback dispatch (`send_callback`), request-specific cleanup (`close_connection`).
- **Integration role:** Core handle indirection used by public APIs before type/state checks in `request.c` and other modules.
- **Risks:** Centralized global table means contention and correctness depend on strict lock/ref discipline; invalid handle reuse bugs would be high impact.
- **Study notes:** Verify every API path pairs `grab_object`/`release_object`; inspect failure paths around `alloc_handle` growth/realloc and handle recycling logic.

## `sources/gaming/wine/dlls/winhttp/main.c`
- **Purpose:** DLL entrypoints and COM class factory bootstrap for `WinHttpRequest` automation object.
- **Important symbols/config:** `DllMain`, `DllGetClassObject`, `request_cf`, `WinHttpRequest_create`, global `winhttp_instance`.
- **Dependencies:** COM (`IClassFactory`, `IUnknown`), typelib lifecycle (`release_typelib()`), network teardown (`netconn_unload()`), `httprequest.h` CLSID/IID definitions.
- **Integration role:** Exposes COM activation path (`CLSID_WinHttpRequest`) and process attach/detach cleanup for module-wide resources.
- **Risks:** Minimal `LockServer` behavior (`FIXME`), static factory ref semantics are nonstandard but intentional for singleton factory object.
- **Study notes:** Pair with `request.c` COM implementation (`IWinHttpRequest`) to understand end-to-end automation behavior.

## `sources/gaming/wine/dlls/winhttp/net.c`
- **Purpose:** Low-level transport layer: socket connect/send/recv, async-overlapped waits, TLS handshake/encryption/decryption, DNS resolve.
- **Important symbols/config:** `netconn_create`, `netconn_send/recv`, `netconn_secure_connect`, `read_ssl_chunk`, `netconn_verify_cert`, `netconn_resolve`, timeout setters, liveness checks.
- **Dependencies:** Winsock, Schannel/SSPI, CryptoAPI chain validation, IOCP (`CreateIoCompletionPort`), threadpool callback for timed DNS.
- **Integration role:** Backend used by request pipeline (`request.c`) for plain and secure HTTP I/O; feeds cert info/cipher strength upward.
- **Risks:** TLS behavior has explicit gaps (`SECBUFFER_EXTRA not supported` FIXME); certificate validation behavior depends on caller-provided ignore flags; mixed blocking/nonblocking transitions and partial-read buffering are complex and error-prone.
- **Study notes:** Review security-flag mapping and cert error translation for Windows compatibility; test renegotiation/context-expired paths and MSG_WAITALL behavior on secure reads.

## `sources/gaming/wine/dlls/winhttp/request.c`
- **Purpose:** Main WinHTTP request engine plus COM `IWinHttpRequest` wrapper implementation.
- **Important symbols/config:**  
  - Data stream abstraction: `data_stream_vtbl`, `netconn_stream`, `chunked_stream`, `gzip_stream`.  
  - Header system: `parse_header`, `process_header`, `query_headers`, `attribute_table`.  
  - Send/receive state machine: `send_request`, `receive_response`, `read_reply`, `set_content_length`, redirect/auth/cookie handling.  
  - Async task queue: `queue_task`, `task_*` callbacks, recursion guard `RECURSION_LIMIT`.  
  - Auth: Basic/NTLM/Negotiate flows, base64 encode/decode, SSPI context management.  
  - Connection reuse: host connection pool, idle collector, keep-alive timeout.  
  - COM automation object: `winhttp_request_*` methods (`Open`, `Send`, `ResponseText`, `Option`, etc.).
- **Dependencies:** `net.c` transport APIs, `cookie.c`, zlib, Schannel/SSPI, WinHTTP public API surface, COM/OLE automation (IDispatch, VARIANT, SAFEARRAY, IStream), Wine threadpool/list/debug helpers.
- **Integration role:** Central coordinator that turns WinHTTP API calls into network operations, protocol parsing, callbacks, and higher-level COM behavior.
- **Risks:** Large multi-responsibility file with intertwined sync/async paths; many manual allocations and state transitions increase leak/state-corruption risk; several `FIXME`/`E_NOTIMPL` areas (Passport nuances, stream methods, option coverage, cert setter) indicate partial feature parity.
- **Study notes:**  
  - Map request lifecycle states and callback ordering first; many bugs will be state-machine issues.  
  - Validate redirect/auth recursion and connection-reuse interactions.  
  - Compare header/cookie/transfer-encoding behavior against Windows WinHTTP for compatibility-sensitive edge cases.

