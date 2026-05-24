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
