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
