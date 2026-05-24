## `sources/gaming/wine/dlls/wininet/tests/http.c` (CHUNK `0-262144`, part 1/2)

### Purpose
This chunk is the main behavioral conformance suite for WinINet HTTP in Wine, validating API semantics against Windows behavior across sync/async request flows, headers, caching, cookies, auth, proxy, redirects, chunked/compressed transfers, file-pointer semantics, and error/status reporting.

### Important symbols and configuration
- Status-expectation harness:
  - `SET_EXPECT`, `SET_OPTIONAL`, `SET_WINE_ALLOW`, `CHECK_EXPECT`, `CHECK_NOTIFIED*`, `CLEAR_NOTIFIED`.
  - Tracks callback notification ordering/counts via `expect[]`, `optional[]`, `wine_allow[]`, `notified[]`.
- Global test state:
  - `first_connection_to_test_url`, `https_support`, `is_ie7plus`, `req_error`, `close_handle_cnt`.
  - Event handles: `complete_event`, `conn_close_event`, `conn_wait_event`, `server_req_rec_event`, `request_sent_event`.
- Core helper structs:
  - `test_data_t` and `test_data[]` define canonical remote HTTP scenarios (redirect, gzip, chunked, POST echo).
  - `test_request_t` wraps `session/connection/request` handles.
- Callback logic:
  - `callback()` validates `INTERNET_STATUS_*` notifications and async completion details.
  - `readex_callback()` extends callback behavior for read tests (`received_response_size`, signaling `request_sent_event`).
- Local mock server:
  - `server_thread()` is a socket-based programmable HTTP server with many route-specific responses for deterministic edge-case tests.
- Flags/constants:
  - `TESTF_REDIRECT`, `TESTF_COMPRESSED`, `TESTF_CHUNKED`.
  - Undocumented security flags are declared (`_SECURITY_FLAG_CERT_*`) for later security-related checks (not exercised in this chunk slice).

### Dependencies
- Win32/WinINet APIs: `InternetOpen/Connect`, `HttpOpenRequest`, `HttpSendRequest(Ex)`, `InternetReadFile(Ex)`, `HttpQueryInfo`, `InternetQueryOption`, `InternetSetOption`, cache APIs, cookie APIs.
- Winsock for embedded server (`socket`, `bind`, `listen`, `accept`, `send`, `recv`).
- Registry read for proxy detection (`ProxyEnable`).
- Wine test framework (`ok`, `todo_wine`, `broken`, `trace`, `skip`, `win_skip`).

### Integration role
- This file is a compatibility oracle for Wine’s `wininet` implementation.
- It blends:
  - External integration tests against `test.winehq.org` (real-world behavior, network/proxy-sensitive).
  - Deterministic local protocol tests via `server_thread` (fine-grained malformed/partial/timing/control-flow scenarios).
- The callback expectation framework is reused heavily to pin exact async lifecycle semantics expected by Windows.

### Risks and fragility
- Network/environment dependence:
  - Many tests rely on internet reachability and may skip/fail behind firewalls/proxies.
- Version variance:
  - Frequent `todo_wine`, `broken`, optional statuses indicate intentional acceptance of OS-version differences.
- Global mutable state:
  - Static globals/events/counters can cause cross-test coupling if reset ordering is wrong.
- Async timing/race sensitivity:
  - Many tests depend on event timing (`ERROR_IO_PENDING`, callback order, connection close timing).
- Proxy/cache behavior variability:
  - Tests branch on `proxy_active()` and cache state; behavior can vary across host setups.

### Study notes
- The chunk naturally groups into test families:
  - Read-path semantics: `InternetReadFile_test`, `InternetReadFileExA_test`, `test_http_read`, `test_file_pointer`.
  - Request/headers/options: `HttpHeaders_test`, `test_options`, `test_header_override`, `test_connection_header`.
  - Auth/proxy/cookie: `test_proxy_*`, `test_basic_authentication*`, `test_cookie_header`.
  - Cache semantics: `test_http_cache`, `test_cache_read`, `test_no_cache`, `test_cache_read_gzipped`.
  - Response edge cases: no-content/not-modified/head/large headers/invalid headers/premature disconnect.
- This chunk ends mid-function (`test_long_url`), so final orchestration (`START_TEST`, remaining tests/helpers) is likely in chunk 2.
