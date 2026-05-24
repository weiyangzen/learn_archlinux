# Research: sources/gaming/wine/dlls/winhttp/tests/winhttp.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/winhttp/tests/winhttp.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/winhttp/tests/winhttp.c/chunk-ea504b716d58-00001-of-00002_research.md` |
| 2 | 262144-276803 | `Docs/researches/chunks/sources/gaming/wine/dlls/winhttp/tests/winhttp.c/chunk-ea504b716d58-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ea504b716d58-00001-of-00002`

## `sources/gaming/wine/dlls/winhttp/tests/winhttp.c` (chunk `00001/00002`)

### Purpose
- This is a Wine conformance test source for `winhttp` and `IWinHttpRequest`, validating Windows-compatible behavior for API success/failure paths, option semantics, auth flows, header parsing, redirects, cookies, TLS, proxy auto-config, and WebSocket upgrade/data APIs.
- The chunk includes both black-box internet tests (`test.winehq.org`, `ws.ifelse.io`) and a local loopback test server to produce deterministic protocol edge cases.

### Important symbols and configuration
- Core helpers:
  - `proxy_active()`: checks default proxy config to gate DNS/resolve-related tests.
  - Registry proxy helpers: `get_default_proxy_reg_value`, `set_proxy`, `set_default_proxy_reg_value`.
  - Local server utilities: `server_receive_request`, `server_thread`, `create_websocket_accept`.
- Major test groups in this chunk:
  - Option/query/set behavior: `test_WinHttpQueryOption`, `test_timeouts`, `test_resolve_timeout`, `test_request_parameter_defaults`.
  - Request/header behavior: `test_WinHttpSendRequest`, `test_WinHttpAddHeaders`, `test_bad_header`, `test_request_path_escapes`, `test_chunked_request`, `test_chunked_read`.
  - HTTP semantics: `test_no_headers`, `test_no_content`, `test_head_request`, `test_not_modified`, `test_redirect`, `test_max_http_automatic_redirects`.
  - Auth/credentials: `test_basic_authentication`, `test_multi_authentication`, `test_large_data_authentication`, `test_passport_auth`, `test_credentials`.
  - Security/TLS/WebSocket: `test_secure_connection`, `test_websocket`.
  - COM layer: `test_IWinHttpRequest`, `test_IWinHttpRequest_Invoke`.
  - Proxy APIs: `test_WinHttpDetectAutoProxyConfigUrl`, `test_WinHttpGetIEProxyConfigForCurrentUser`, `test_WinHttpGetProxyForUrl`.
- Compatibility annotations are explicit via `broken(...)`, `todo_wine`, and OS-version comments (Win7/Win8/Win10 differences).

### Dependencies
- Win32 APIs: `winhttp`, `winsock2/ws2tcpip`, `wincrypt/schannel`, `winreg`, COM (`httprequest.h`, `IDispatch`).
- Wine test framework: `ok`, `skip`, `win_skip`, `trace`, `todo_wine`, `broken`.
- External/network dependencies:
  - Public hosts: `test.winehq.org`, `ws.ifelse.io`.
  - Local TCP server on `127.0.0.1:<port>` for controlled protocol responses.
- Privilege-sensitive dependency: writes to `HKLM\Software\Microsoft\Windows\CurrentVersion\Internet Settings\Connections\WinHttpSettings`.

### Integration role
- Serves as a regression and compatibility contract for Wine’s `winhttp` implementation.
- Encodes expected error codes, state transitions, and handle-type restrictions, so implementation changes can be validated against Windows behavior.
- Local server path coverage complements public-host tests by exercising malformed/edge responses that internet endpoints cannot reliably provide.

### Risks and fragility
- Network flakiness and environment variance can cause skips or nondeterministic results.
- Registry mutation under `HKLM` can fail (`ERROR_ACCESS_DENIED`) and risks side effects if restore logic fails.
- Version-specific behavior is intentionally tolerated; over-tightening assertions could break legitimate cross-version compatibility.
- Monolithic test file and large static fixtures (including beginning of `pfxdata` blob in this chunk) increase maintenance burden.

### Study notes
- For implementation work, prioritize tests around option inheritance and handle type (`session` vs `connection` vs `request`) since many assertions hinge on that.
- The local `server_thread` routes (`/auth`, `/cookie*`, `/websocket`, `/redirect-*`, `/bad_headers`, etc.) are the key map for understanding expected request/response behavior.
- This is only chunk 1/2; function registration/entrypoint and later certificate/PFX-related tests are likely in chunk 2.

### Chunk 2: `chunk-ea504b716d58-00002-of-00002`

### `sources/gaming/wine/dlls/winhttp/tests/winhttp.c` (CHUNK `chunk-ea504b716d58-00002-of-00002`)

**Purpose**
- This chunk covers higher-level WinHTTP behavior tests: client certificate auth flow, connection reuse/cache behavior, automatic decompression semantics, and async callback reentrancy.
- It also includes the `START_TEST(winhttp)` tail that wires these tests into the full suite and spins up a local test server for localhost scenarios.

**Important symbols / configuration**
- `pfxdata` (tail shown): embedded PKCS#12 blob used for client-cert tests.
- `test_client_cert_authentication()`:
  - Expects first HTTPS response to fail with `ERROR_WINHTTP_CLIENT_AUTH_CERT_NEEDED`.
  - Imports cert via `PFXImportCertStore(..., PKCS12_NO_PERSIST_KEY | CRYPT_USER_KEYSET | CRYPT_EXPORTABLE)`.
  - Applies `WINHTTP_OPTION_CLIENT_CERT_CONTEXT`, retries request, then expects secure failure (`ERROR_WINHTTP_SECURE_FAILURE` or `SEC_E_CERT_EXPIRED` in `todo_wine`).
- `test_connection_cache(int port)`:
  - Exercises `/cached` and `/notcached` endpoints with/without `Connection: close`.
  - Validates HTTP 200 and read behavior.
- `test_decompression()`:
  - Sets `WINHTTP_OPTION_DECOMPRESSION = WINHTTP_DECOMPRESSION_FLAG_ALL`.
  - Requests `tests/gzip.php`, expects `HTTP_STATUS_OK`.
  - Verifies `Content-Length` header is absent (`ERROR_WINHTTP_HEADER_NOT_FOUND`) after decompression path.
- `status_callback(...)` + `test_recursive_async()`:
  - Async chain: send complete -> write body -> receive response -> query headers/data available -> read -> signal event.
  - Uses `WINHTTP_FLAG_ASYNC` and `WINHTTP_CALLBACK_FLAG_ALL_COMPLETIONS`.
- `START_TEST(winhttp)`:
  - Dynamically resolves websocket entry points via `GetProcAddress`.
  - Runs many online tests (`test.winehq.org`) and local server tests (`localhost:7532`), then `/quit` to stop server thread.

**Dependencies**
- WinHTTP APIs (`WinHttpOpen`, `WinHttpSendRequest`, `WinHttpSetOption`, callbacks, etc.).
- CryptoAPI/Cert APIs (`PFXImportCertStore`, `CertFindCertificateInStore`, `CertFreeCertificateContext`, `CertCloseStore`).
- Win32 threading/sync (`CreateThread`, `CreateEventW`, `WaitForSingleObject`, `SetEvent`).
- Test infrastructure macros (`ok`, `todo_wine`, `START_TEST`).
- External network endpoint `test.winehq.org` plus in-process local test server (`server_thread` defined elsewhere).

**Integration role**
- Acts as end-to-end conformance coverage for Wine’s `winhttp` DLL against Windows behavior, including edge/error paths and async state-machine correctness.
- Connects remote integration tests with deterministic local server tests to cover both protocol features and implementation internals like connection reuse.

**Risks / fragility**
- Network-dependent tests (`test.winehq.org`) can be flaky/offline-sensitive.
- Client-cert expectations include expired-cert behavior (`todo_wine`), so platform/runtime differences are explicit.
- Hardcoded local port `7532` can conflict on busy environments.
- Callback `default` case fails on unexpected statuses; extra notifications on some implementations could break test stability.
- Embedded certificate material may age (already expecting expiration-like outcomes).

**Study notes**
- This chunk is best read as three lifecycles: sync request, cert-auth retry, and async callback-driven request progression.
- The decompression assertion about missing `Content-Length` is a key semantic expectation to track when comparing implementations.
- For full context on `/cached` and `/notcached` semantics, cross-reference the local server handler in earlier parts of this file.
