# Research: sources/gaming/wine/dlls/wininet/http.c

Source group: `group-019777-95c87e137f47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/wininet/http.c`

**Purpose**
- Core WinINet HTTP implementation for Wine: request/session handle lifecycle, header management, send/receive pipeline, authentication, redirects, proxy handling, decompression, and caching.
- Exposes ANSI/Wide WinINet APIs (`HttpOpenRequest*`, `HttpSendRequest*`, `HttpQueryInfo*`, `HttpEndRequest*`) and maps them to internal request/session objects.

**Important symbols and configuration**
- Connection/server pooling:
  - `server_t` refcount helpers: `server_addref`, `server_release`.
  - Global pool + collector: `connection_pool`, `connection_pool_cs`, `collect_connections_proc`, `COLLECT_TIME`.
  - Server identity/canonical forms via `process_host_port`, `get_server`.
- Authentication:
  - `HttpAuthInfo` for SSPI stateful auth.
  - Caches: `basicAuthorizationCache`, `authorizationCache`, guarded by `authcache_cs`.
  - Main flow: `HTTP_DoAuthorization`, `HTTP_InsertAuthorization`, `encode_auth_data`.
- Streaming abstraction for response body:
  - `data_stream_vtbl_t` with implementations:
    - raw socket bounded stream (`netconn_*`)
    - chunked transfer decoding (`chunked_*`)
    - gzip/deflate decoding (`gzip_*`, `init_gzip_stream`)
- Request/response internals:
  - Header storage/manipulation: `HTTP_ProcessHeader`, `HTTP_GetCustomHeaderIndex`, `HTTP_InsertCustomHeader`, `HTTP_DeleteCustomHeader`.
  - Response parse: `HTTP_GetResponseHeaders`, `HTTP_InterpretHttpHeader`.
  - Query surface: `HTTP_HttpQueryInfoW` + `header_lookup[]`.
- Handle/object integration:
  - Request vtable `HTTPREQVtbl`, session vtable `HTTPSESSIONVtbl`.
  - Core constructors: `HTTP_HttpOpenRequestW`, `HTTP_Connect`.
- Redirect/proxy/cookie/cache:
  - Proxy decisions: `HTTP_ShouldBypassProxy`, `HTTP_DealWithProxy`.
  - Redirect flow: `get_redirect_url`, `HTTP_HandleRedirect`.
  - Cookie flow: `HTTP_InsertCookies`, `HTTP_ProcessCookies`.
  - Cache flow: `create_cache_entry`, `write_cache_file`, `commit_cache_entry`.

**Dependencies**
- System/Win32 APIs: WinINet handle/callback infrastructure, URL parsing/canonicalization, WinCrypt cert APIs, cache APIs (`CreateUrlCacheEntryW`, `CommitUrlCacheEntryW`), locale/date APIs.
- Security/auth: SSPI (`AcquireCredentialsHandleW`, `InitializeSecurityContextW`, package query).
- Compression: zlib (`inflateInit2`, `inflate`, `inflateEnd`) with custom alloc/free wrappers.
- Networking abstraction hooks from Wine WinINet internals (`NETCON_recv/send`, `create_netconn`, `NETCON_secure_connect`, `GetAddress`).

**Integration role**
- Acts as the protocol engine for HTTP within `wininet`: converts public WinINet calls into asynchronous/synchronous stateful operations, coordinating socket lifecycle, callbacks, response parsing, content decoding, auth retries, redirect retries, and cache persistence.
- Bridges request state with session/app configuration (`proxy`, `agent`, timeouts, async mode, security flags).

**Risks and sharp edges**
- Concurrency complexity: many shared mutable structures (`request->state`, header/read buffers, global pools) protected by multiple critical sections; lock ordering mistakes could deadlock/regress.
- Memory ownership is intricate (many `malloc/wcsdup/realloc` paths, auth tokens, header arrays); leak/double-free risk during error/redirect/auth retry paths.
- Auth cache stores credentials in-process (basic and SSPI identity fields), potentially sensitive if reused broadly.
- HTTP parsing is permissive in places (fallback to synthetic `HTTP/1.0 200 OK` if status line missing); behavior compatibility vs strictness tradeoff.
- Chunked/gzip decode and async read paths have nuanced nonblocking behavior (`WSAEWOULDBLOCK` handling), easy to break under edge timing.

**Study notes**
- Best reading order:
  1. `HTTP_Connect` -> `HTTP_HttpOpenRequestW`
  2. `HttpSendRequestW`/`HttpSendRequestExW` -> `HTTP_HttpSendRequestW`
  3. `create_request` (main state machine: connect/send/read/redirect/auth)
  4. `HTTP_GetResponseHeaders` + `set_content_length` + stream implementations
  5. `HTTPREQ_ReadFile`/`HTTPREQ_QueryDataAvailable` async/sync behavior
  6. cache/auth/proxy helpers.
- Key mental model: request body reads always go through `request->data_stream` (raw/chunked/gzip), while connection reuse is decided by draining remaining content and keep-alive semantics.

