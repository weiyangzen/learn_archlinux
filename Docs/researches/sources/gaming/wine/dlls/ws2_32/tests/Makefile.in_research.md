# Research: sources/gaming/wine/dlls/ws2_32/tests/Makefile.in

Source group: `group-019843-493a134f87c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ws2_32/tests/Makefile.in`

- **Purpose**: Declares the ws2_32 test module build inputs for Wine’s test harness.
- **Important symbols/configuration**:
  - `TESTDLL = ws2_32.dll`
  - `IMPORTS = iphlpapi ws2_32 user32`
  - `SOURCES = afd.c protocol.c sock.c`
- **Dependencies**: Links test code against networking (`ws2_32`, `iphlpapi`) and window/event APIs (`user32`).
- **Integration role**: Aggregates Winsock behavioral tests into one test DLL executed by Wine’s `winetest`.
- **Risks**: Missing/changed import dependencies can silently disable parts of runtime behavior (e.g., DNS/adapter lookups or message-loop async tests).
- **Study notes**: `sock.c` is listed but not included in this work item; coverage here is partial for the full ws2_32 test suite.

## `sources/gaming/wine/dlls/ws2_32/tests/afd.c`

- **Purpose**: Validates low-level AFD (Ancillary Function Driver) socket ioctl and handle semantics through `NtDeviceIoControlFile` paths, beyond high-level Winsock APIs.
- **Important symbols/configuration**:
  - `TIMEOUT_INFINITE`, `IOCTL_AFD_*` controls (`POLL`, `RECV`, `BIND`, `GETSOCKNAME`, `EVENT_SELECT`, `GET_EVENTS`).
  - Reusable helpers: `tcp_socketpair[_flags]`, `check_poll_`, `set_blocking`, `close_with_rst`, async thread helpers.
  - `START_TEST(afd)` runs focused suites: poll behavior, exclusive poll arbitration, completion-port interaction, recv/bind/getsockname semantics, async cancellation/termination, NtReadFile/NtWriteFile behavior on sockets.
- **Dependencies**:
  - NT layer: `NtDeviceIoControlFile`, `NtReadFile`, `NtWriteFile`, `NtOpenFile`, `NtQueryObject`, IOCP (`NtRemoveIoCompletion`).
  - Winsock APIs including overlapped operations (`AcceptEx`, `WSARecv`, `WSAIoctl`, `WSAEventSelect`).
  - Wine headers/test framework (`wine/afd.h`, `wine/test.h`).
- **Integration role**: Acts as protocol-agnostic conformance spec for Wine’s AFD backend and ws2_32-to-ntdll bridging, especially async completion and event signaling semantics expected by Windows apps.
- **Risks**:
  - Timing-sensitive checks (`WaitForSingleObject` with short deadlines) can be flaky under load/slow CI.
  - Environment-dependent branches (`winetest_interactive`, IPv6 availability, kernel/network stack differences).
  - Many `todo_wine` markers indicate known behavioral gaps; regression triage must distinguish expected TODO failures from new breaks.
  - Cross-process handle/cancellation tests are complex and sensitive to completion-port/event/APC combinations.
- **Study notes**:
  - This file is effectively a behavioral matrix for AFD poll/read/bind edge cases, including invalid buffers, duplicate sockets, shutdown/reset, and cancellation semantics.
  - Useful anchor areas for implementation debugging: `test_poll*`, `test_recv`, `test_bind`, `test_async_thread_termination`, `test_async_cancel_on_handle_close`.

## `sources/gaming/wine/dlls/ws2_32/tests/protocol.c`

- **Purpose**: Comprehensive conformance tests for Winsock protocol/database/address-resolution APIs (classic + modern), including Unicode/ANSI variants and async resolver paths.
- **Important symbols/configuration**:
  - Dynamic API probes via function pointers (`GetAddrInfoExW`, `inet_pton`, `InetNtopW`, `WSCGetProviderInfo`, etc.) to support version-dependent behavior.
  - Large canonical test tables for IPv4/IPv6 parse/format edge cases (`inet_addr`, `inet_pton`, `WSAStringToAddress`, `WSAAddressToString`).
  - `hinttests[]` defines `getaddrinfo`/`GetAddrInfoW` hint compatibility matrix and expected errors.
  - `START_TEST(protocol)` orders tests deliberately; comments note cross-test state interactions (`WSAStartup` versioning and async service calls affecting behavior).
- **Dependencies**:
  - Winsock core + extensions (`ws2tcpip`, `ws2spi`, `mswsock`), Bluetooth address formatting (`ws2bth`, `bluetoothapis`), adapter/route queries (`iphlpapi`).
  - Windowing for async message-based APIs (`WSAAsyncGetServBy*` via temporary window class).
- **Integration role**: Defines expected user-visible ws2_32 behavior across name resolution, protocol/service DB lookups, textual address conversion, startup/version negotiation, namespace/provider enumeration, and provider config notifications.
- **Risks**:
  - Network/DNS dependent tests can fail in captive portals, ISP DNS hijacking, offline CI, or IPv6-limited hosts.
  - OS-version variability is explicit (`broken(...)`, `todo_wine`, pre-Vista/Vista+/Win8+ differences); interpreting failures requires platform context.
  - Some tests are intentionally “finnicky” due to global Winsock process state (startup version and async call side effects).
- **Study notes**:
  - Best entry points: `test_getaddrinfo`, `test_GetAddrInfoW`, `test_GetAddrInfoExW`, `test_inet_pton`, `test_WSAStringToAddress`.
  - This file doubles as compatibility documentation: expected error codes, normalization rules, and parser quirks are encoded directly in data-driven cases.

