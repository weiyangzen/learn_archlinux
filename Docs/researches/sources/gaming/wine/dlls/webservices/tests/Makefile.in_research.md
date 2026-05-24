# Research: sources/gaming/wine/dlls/webservices/tests/Makefile.in

Source group: `group-019618-864b27b622f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/webservices/tests/Makefile.in`
- **Purpose:** Defines the `webservices` test DLL build unit for Wine’s `dlls/webservices/tests`.
- **Important config:**  
  - `TESTDLL = webservices.dll`  
  - `IMPORTS = webservices oleaut32 ole32 user32 rpcrt4 ws2_32 advapi32`
  - `SOURCES = channel.c msg.c proxy.c reader.c url.c writer.c`
- **Dependencies:** Links WS-* runtime (`webservices`) plus COM/automation (`ole32`, `oleaut32`), sockets/RPC (`ws2_32`, `rpcrt4`), and Win32 APIs (`user32`, `advapi32`).
- **Integration role:** Aggregates coverage for channel/listener, message serialization, proxy/call pipeline, URL codec, reader/writer behaviors.
- **Risks:** Test set is integration-heavy; failures can come from networking/firewall/environment rather than pure logic.
- **Study notes:** This file is the quickest map of test surface area and external API coupling.

## `sources/gaming/wine/dlls/webservices/tests/channel.c`
- **Purpose:** End-to-end and state-machine tests for `WS_CHANNEL` and `WS_LISTENER`, including sync/async messaging and session dictionary quota behavior.
- **Important symbols/configuration:**
  - Core unit tests: `test_WsCreateChannel`, `test_WsOpenChannel`, `test_WsResetChannel`, `test_WsCreateListener`, `test_WsOpenListener`, `test_WsCreateChannelForListener`, `test_WsResetListener`.
  - Integration harness: `listener_info`, `listener_proc`, `listener_socket_proc`, `start_listener`.
  - Async path: `async_callback`, `WS_ASYNC_CONTEXT`, expected `WS_S_ASYNC`/`WS_LONG_CALLBACK`.
  - Dictionary stress path: `client_duplex_session_dict`, custom wire helpers `write_size`, `send_preamble`, `recv_preamble`, `send_dict_str`.
  - Firewall handling: `is_process_elevated`, `is_firewall_enabled`, `set_firewall`.
  - `START_TEST(channel)` runs matrix of UDP/TCP/duplex/session scenarios on fixed port `7533`.
- **Dependencies:** `webservices.h`, WinSock2 APIs, Win32 threading/events, COM firewall interfaces (`netfw.h`, `INetFw*`).
- **Integration role:** Verifies API contract details (defaults, read-only/write-only props, transitions, faulted object behavior) and real transport interoperability.
- **Risks:**
  - Flaky timing/CI sensitivity (`WaitForSingleObject(..., 3000)`).
  - Hardcoded port collision (`7533`).
  - Firewall/elevation branching may skip tests or change behavior.
  - `todo_wine` marks known divergence; not strict pass criteria yet.
  - Raw framing code is brittle but intentionally probes binary/session-dictionary edge cases.
- **Study notes:** Good reference for expected channel/listener lifecycle and exact HRESULT semantics under invalid/stateful calls.

## `sources/gaming/wine/dlls/webservices/tests/msg.c`
- **Purpose:** Exhaustive tests for `WS_MESSAGE` lifecycle, envelope/header/body serialization, and parsing/fault handling.
- **Important symbols/configuration:**
  - Lifecycle/API validation: `test_WsCreateMessage`, `test_WsCreateMessageForChannel`, `test_WsInitializeMessage`, `test_WsResetMessage`.
  - Addressing/header APIs: `test_WsAddressMessage`, `test_WsSetHeader`, `test_WsRemoveHeader`, mapped/custom header add/remove/get tests.
  - Envelope/body I/O: `test_WsWriteEnvelopeStart/End`, `test_WsWriteBody`, `test_WsReadEnvelopeStart/End`, `test_WsReadBody`.
  - Helpers: `set_output`, `set_input`, `check_output`, `check_output_header`.
  - Uses explicit expected XML payload strings to verify namespace/version/addressing differences.
- **Dependencies:** `webservices.h`, Wine test macros; `WS_XML_WRITER/READER`, `WS_HEAP`, message/property APIs.
- **Integration role:** Defines behavioral ground truth for serializer/deserializer and message-state transitions used by channel/proxy layers.
- **Risks:**
  - String-based exact XML checks can break on formatting/order differences even if semantically equivalent.
  - UUID portions are masked with skip ranges; still relies on stable surrounding bytes.
  - Heavy invalid-arg/state-path checks mean small API behavior shifts can produce broad regressions.
- **Study notes:** Best file for understanding property/state gating (`EMPTY/INITIALIZED/WRITING/READING/DONE`) and SOAP/addressing matrix behavior.

## `sources/gaming/wine/dlls/webservices/tests/proxy.c`
- **Purpose:** Tests `WS_SERVICE_PROXY` creation/open/reset and full `WsCall` operation-description marshalling/unmarshalling against a local HTTP socket server.
- **Important symbols/configuration:**
  - Descriptor builders: `set_field_desc`, `set_struct_desc`, `set_elem_desc`, `set_msg_desc`, `set_param_desc`, `set_op_desc`.
  - Proxy lifecycle tests: `test_WsCreateServiceProxy`, `test_WsCreateServiceProxyFromTemplate`, `test_WsOpenServiceProxy`, `test_WsResetServiceProxy`.
  - Call-path tests: `test_WsSendMessage`, `test_WsReceiveMessage`, `test_WsCall`, `test_empty_response`, `test_inout_params`, `test_fault_response`.
  - HTTP mapping hooks: `WS_HTTP_MESSAGE_MAPPING`, mapped header callbacks `send_callback`/`recv_callback`.
  - Local server harness: `server_proc`, test table `tests[]`, status constants `status_200`/`status_500`.
- **Dependencies:** `webservices.h`, WinSock server/client, Win32 thread/event APIs.
- **Integration role:** Bridges raw channel/message primitives into higher-level RPC contract tests (parameter wiring, arrays/counts, in-out semantics, SOAP faults).
- **Risks:**
  - Naive HTTP parsing in `server_proc` (header/body reads, fixed buffer) is test-only and fragile.
  - Fixed port `7533` and synchronous waits may cause sporadic failures under load.
  - Tight coupling to exact payload templates and SOAPAction values.
- **Study notes:** Strong reference for composing `WS_OPERATION_DESCRIPTION` and parameter-index mapping rules in real `WsCall` usage.

## `sources/gaming/wine/dlls/webservices/tests/url.c`
- **Purpose:** Validates URL decode/encode behavior for `WsDecodeUrl`/`WsEncodeUrl` across schemes, defaults, escaping, and malformed inputs.
- **Important symbols/configuration:**
  - `test_WsDecodeUrl`: table-driven cases for HTTP/HTTPS/net.tcp/soap.udp/net.pipe, IPv6 host literals, query/fragment/path, percent-decoding, invalid forms.
  - `test_WsEncodeUrl`: inverse table-driven coverage, including `port` vs `portAsString` consistency checks and percent-encoding.
  - Uses `WS_HTTP_URL` + `WS_STRING` + `WS_HEAP`.
- **Dependencies:** `webservices.h`, Wine test framework; no socket/runtime network operations.
- **Integration role:** Protects URI normalization/parsing rules relied on by channel/listener/proxy endpoint setup.
- **Risks:**
  - Behavior differences across implementations are acknowledged (`broken(...)` for `net.pipe` case).
  - Encode/decode assumptions on escaping and default ports are strict; compatibility tweaks can break expectations.
- **Study notes:** Compact authoritative map of accepted URL grammar and canonicalization edge cases for WS stack endpoints.

