# Research: sources/gaming/wine/dlls/wininet/tests/http.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/wininet/tests/http.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/wininet/tests/http.c/chunk-97fecdf0f374-00001-of-00002_research.md` |
| 2 | 262144-358923 | `Docs/researches/chunks/sources/gaming/wine/dlls/wininet/tests/http.c/chunk-97fecdf0f374-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-97fecdf0f374-00001-of-00002`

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

### Chunk 2: `chunk-97fecdf0f374-00002-of-00002`

## `sources/gaming/wine/dlls/wininet/tests/http.c` (CHUNK `chunk-97fecdf0f374-00002-of-00002`)

### Purpose
This chunk is the back half of WinINet HTTP/HTTPS conformance tests for Wine. It validates behavior for:
- persistent/chunked connections and redirect handling,
- header/query semantics (`HttpQueryInfo`, header length rules, user-agent behavior),
- proxy auto-config (PAC),
- async notification ordering and callback threading,
- TLS/security flags and certificate option surfaces,
- edge/error cases (bad host, invalid handle state, default ports, close semantics).

### Important symbols and configuration
- Test entrypoints:
  - `test_http_connection`, `test_secure_connection`, `test_security_flags`, `test_open_url_async`, `test_async_HttpSendRequestEx`, `test_user_agent_header`, `test_default_service_port`, `test_concurrent_header_access`, `test_cert_string`.
- Network behavior tests:
  - `test_persistent_connection`, `test_redirect`, `test_remove_dot_segments`, `test_large_content`, `test_header_length`, `test_pac`, `test_af_priority`.
- Async infrastructure:
  - callbacks `cb`, `check_notification`, `header_cb`, `closetest_callback`, `af_priority_callback`.
  - structs `notification`, `notification_data`, `info`, `context`, `af_priority_callback_data`.
  - static expectation tables: `async_send_request_ex_test*`.
- TLS/cert helpers:
  - `test_cert_struct`, `test_cert_struct_string`, `release_cert_info`,
  - `_test_security_info`, `_test_secflags_option`, `_set_secflags`.
- Runtime gates/flags:
  - `is_ie7plus`, `https_support`, `skip_receive_notification_tests`,
  - dynamic proc lookups (`InternetSetStatusCallbackA/W`, `InternetGetSecurityInfoByURLA`).
- `START_TEST(http)` orchestrates all tests in sequence.

### Dependencies
- Win32/WinINet/WinCrypt APIs (`InternetOpen*`, `InternetConnect*`, `Http*`, `InternetQueryOption*`, `CertFreeCertificateChain`, etc.).
- Wine test framework macros (`ok`, `todo_wine`, `win_skip`, `SET_EXPECT`, `CHECK_NOTIFIED`, etc.).
- External endpoints: `test.winehq.org`, `test.winehq.com`, `source.winehq.org`.
- Internal local HTTP test server thread (`server_thread`, port `7531`) and many helper functions defined outside this chunk (`open_socket_request`, `send_response_ex_and_wait`, etc.).

### Integration role
This file is a high-value protocol compatibility harness for Wine’s `wininet.dll` implementation. It encodes observed IE/WinINet behavior, including legacy/version quirks, and is used to detect regressions in request lifecycle, header processing, TLS flag propagation, and async status delivery.

### Risks and fragility
- Network-dependent tests can be flaky (DNS, cert chain, server reachability, timing).
- Many tests are timing/event-order sensitive (`WaitForSingleObject`, async callbacks, optional notifications).
- Behavior is version-conditional (`todo_wine`, `broken`, `is_ie7plus`) and may differ across Windows/IE generations.
- Some assertions rely on undocumented options (`98`, `99`) and nuanced flag masking.
- Resource/lifetime discipline is strict (must free cert strings, close handles/events correctly).

### Study notes
- Start from `START_TEST(http)` to map execution order.
- For async logic, read `notification_data[]` + `check_notification()` together; they define expected state machine transitions.
- For TLS behavior, follow `test_security_flags()` end-to-end: set/query flags, send request, inspect cert options, retry with changed flags.
- For header semantics, `test_user_agent_header()` and `test_header_length()` capture subtle A/W and empty-header edge behavior.
- This chunk assumes many helpers/macros from earlier file portions; cross-reference before modifying expectations.
