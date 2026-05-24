# Research: sources/gaming/wine/dlls/ws2_32/tests/sock.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/ws2_32/tests/sock.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/ws2_32/tests/sock.c/chunk-0c667ee28043-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/wine/dlls/ws2_32/tests/sock.c/chunk-0c667ee28043-00002-of-00003_research.md` |
| 3 | 524288-610220 | `Docs/researches/chunks/sources/gaming/wine/dlls/ws2_32/tests/sock.c/chunk-0c667ee28043-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-0c667ee28043-00001-of-00003`

## `sources/gaming/wine/dlls/ws2_32/tests/sock.c` (CHUNK `00001/00003`)

### Purpose
This chunk is the core of Wine’s Winsock conformance/stability test suite. It stress-tests `ws2_32` behavior against Windows semantics across socket lifecycle, blocking/nonblocking I/O, option handling, event/select models, overlapped/APC completion, protocol metadata, and error codes.

### Important symbols and configuration
- Global test knobs:
  - `MAX_CLIENTS`, `NUM_UDP_PEERS`, `TEST_TIMEOUT`, `BIND_TRIES`, `BIND_SLEEP`
  - `SERVERIP` (`127.0.0.1`) and fixed `SERVERPORT` (`9374`)
- Assertion helpers:
  - `wsa_ok(...)`, `check_poll_*`, `check_fionread_siocatmark_*`
- Core test structs:
  - `test_params`, `server_params`, `client_params`, `test_setup`
  - Per-thread storage: `server_memory`, `client_memory`
- Runtime globals:
  - TLS index `tls`, thread/event arrays, `server_ready`/`client_ready`
  - Dynamic APIs: `pWSAPoll`, `pNtClose`, `WSARecvMsg_GUID`
- Scenario engines:
  - Server/client routines: `simple_server/client`, `oob_server/client`, `select_server`, `event_client`, `simple_mixed_client`
  - Shared harness: `Init`, `Exit`, `StartServer`, `StartClients`, `do_test`
- Major test blocks in this chunk:
  - startup/cleanup semantics (`test_WithoutWSAStartup`, `test_WithWSAStartup`)
  - very large `setsockopt`/`getsockopt` matrix (`test_set_getsockopt`)
  - address reuse/exclusive binding (`test_reuseaddr`)
  - ancillary/control-message tests (`test_ip_pktinfo`, `test_ipv4_cmsg`, `test_ipv6_cmsg`)
  - socket creation/protocol inference (`test_WSASocket`)
  - duplication (`test_WSADuplicateSocket`)
  - connect helpers/events (`test_WSAConnectByName`, `test_WSAEnumNetworkEvents`)
  - `select`, `accept`, inheritance, ioctl families (`FIONBIO`, `FIONREAD`, `SIOCATMARK`, `SIO_KEEPALIVE_VALS`, unsupported ioctls, extension function pointers, backlog query, base handle)
  - partial `test_send` (chunk ends mid-function)

### Dependencies
- Heavy Windows networking surface:
  - `winsock2.h`, `ws2tcpip.h`, `mswsock.h`, `mstcpip.h`, `afunix.h`, `ws2bth.h`, `wsipx.h`, `wsnwlink.h`
- System/runtime:
  - `windows.h`, `winternl.h`, `ntstatus.h`, `iphlpapi.h`, `ddk/ntifs.h`
- Wine test framework:
  - `wine/test.h` (`ok`, `todo_wine`, `skip`, `winetest_push_context`, etc.)
- Uses real DNS/network in places (e.g., `WSAConnectByNameA("winehq.org", ...)`).

### Integration role
This file acts as a compatibility contract for Wine’s `ws2_32` implementation. It encodes expected Windows behavior (including version differences via `broken(...)`/`todo_wine`) and likely gates regressions in CI for socket semantics that many apps/games rely on.

### Risks and fragility points
- Timing/race sensitivity:
  - many `Sleep`, `select` timeouts, cross-thread sync, APC/completion ordering
- Environment sensitivity:
  - fixed port use, IPv6 availability, raw socket privileges, Bluetooth/IPX presence
- External dependency:
  - DNS and internet reachability for `winehq.org` tests
- OS-version divergence:
  - many assertions permit variant behavior (`broken`, `todo_wine`)
- Chunk is incomplete:
  - ends inside `test_send`; final cleanup/remaining tests and test entrypoint are in later chunks.

### Study notes
- Best read by feature clusters, not linearly:
  1. harness/utilities
  2. sync/event/select servers-clients
  3. option/ioctl matrix
  4. protocol-specific control-message paths
- Pay attention to expected error-code exactness (`WSAEFAULT`, `WSAEINVAL`, `WSAENOTSOCK`, etc.); that is the primary conformance signal.
- `todo_wine` markers identify known Wine mismatches and are high-value for implementation gap tracking.

### Chunk 2: `chunk-0c667ee28043-00002-of-00003`

## `sources/gaming/wine/dlls/ws2_32/tests/sock.c` (chunk `00002/00003`)

### Purpose
This chunk is the core behavioral test matrix for Winsock eventing and async I/O semantics in Wine’s `ws2_32` test suite. It validates Windows-compatible behavior across:
- socket event notification (`WSAEventSelect`, `WSAAsyncSelect`, `WSAEnumNetworkEvents`)
- extension APIs (`AcceptEx`, `ConnectEx`, `DisconnectEx`, `TransmitFile`, `WSASendMsg`)
- overlapped I/O + APC + IOCP completion behavior
- shutdown/close semantics and error-code fidelity
- `WSAIoctl` control paths (`SIO_*` queries/notifications)

### Important symbols and configuration
- `struct event_test_ctx`, `select_events()`, `check_events_*()`:
  - unified harness to run each scenario in both message-based (`WSAAsyncSelect`) and event-handle (`WSAEventSelect`) modes.
- Event flags heavily exercised: `FD_ACCEPT`, `FD_CONNECT`, `FD_READ`, `FD_WRITE`, `FD_OOB`, `FD_CLOSE`, `FD_ADDRESS_LIST_CHANGE`.
- `todo_wine` / `todo_wine_if` markers:
  - encode known Wine-vs-Windows mismatches and unstable behaviors.
- Overlapped/IOCP details:
  - explicit checks of `OVERLAPPED.Internal`, `InternalHigh`, `GetOverlappedResult()`, `GetQueuedCompletionStatus()`.
  - tests low-bit event handle completion suppression and `FILE_SKIP_COMPLETION_PORT_ON_SUCCESS`.
- Socket options and protocol behavior:
  - `IPV6_V6ONLY`, `SO_EXCLUSIVEADDRUSE`, `SO_REUSEADDR`, `SO_OOBINLINE`, shutdown modes (`SD_SEND/RECEIVE/BOTH`).

### Dependencies
- Win32/Winsock APIs: `WSARecv`, `WSASend`, `WSAIoctl`, `WSAPoll`, `WSARecvFrom`, `WSASendTo`, `AcceptEx` family, `ConnectEx`, `DisconnectEx`, `TransmitFile`, APC/IOCP primitives.
- Helper utilities from same test file/adjacent chunks (not redefined here): e.g. `tcp_socketpair`, `set_blocking`, `close_with_rst`, polling/check helpers, thread helpers.
- Test framework macros: `ok`, `skip`, `todo_wine`, `win_skip`, `broken`.

### Integration role
This is compatibility contract coverage for Wine’s `ws2_32` implementation. It guards against regressions in:
- event re-arming semantics after `select` mask changes
- completion delivery differences between synchronous, overlapped, APC, and IOCP paths
- edge-case error mapping and cancellation behavior

### Risks and fragile areas
- Timing-sensitive waits (`Sleep`, short timeouts, async races) can cause flaky outcomes.
- OS-version-dependent expectations are frequent (explicit XP/Win7/Win10/Win11 notes).
- Interactive-only and environment-dependent tests (`winetest_interactive`, interface changes) reduce determinism in CI.
- Large breadth of negative tests means small behavior drift can cascade into many failures.

### Study notes
- Read this chunk as a behavior spec, not just unit tests: each assertion encodes expected Windows semantics.
- Track patterns where the same operation is tested under:
  1. blocking vs nonblocking sockets  
  2. message/event notification vs IOCP  
  3. valid vs invalid parameters  
  4. graceful close vs RST
- `todo_wine` areas are high-value targets for ws2_32 parity work.
- Chunk ends mid-function (`test_connecting_socket`), so final conclusions on that scenario require next chunk.

### Chunk 3: `chunk-0c667ee28043-00003-of-00003`

## `sources/gaming/wine/dlls/ws2_32/tests/sock.c` (chunk `524288-610220`)

### Purpose
This chunk is the tail of Wine’s Winsock (`ws2_32`) conformance test suite. It stress-tests edge semantics that are easy to get wrong in compatibility layers: overlapped I/O completion/error mapping, socket option validity matrices, reset/timeout behavior, raw ICMP/ICMPv6, UDP pseudo-connect behavior, AF_UNIX path semantics, and handle validity rules.

### Important symbols and configuration
- `map_status(NTSTATUS)`: local oracle mapping NTSTATUS values to expected Winsock/DOS errors; used to validate `WSAGetOverlappedResult()` behavior across status ranges.
- `test_WSAGetOverlappedResult()`: checks socket-handle validity, NTSTATUS-to-WSA error behavior, and APC/wait interaction when waiting on overlapped completion.
- `test_nonblocking_async_recv()`, `nonblocking_async_recv_thread()`, `test_simultaneous_async_recv()`: verify async receive behavior on overlapped vs non-overlapped sockets, event signaling, and concurrent recv ordering.
- `test_empty_recv()`: validates zero-length WSABUF/recv semantics and pending completion behavior.
- `test_timeout()`: validates `SO_RCVTIMEO` effects on `recv`/`WSARecv` (sync vs overlapped).
- `test_so_debug()`: probes `SO_DEBUG` read/write behavior (includes `todo_wine` expectations).
- `struct sockopt_validity_test`, `do_sockopt_validity_tests()`, `test_sockopt_validity()`: large compatibility matrix for IPv4/IPv6, TCP/UDP/RAW, plus non-socket handles.
- `test_tcp_reset()`: validates post-RST overlapped completion status, subsequent error codes, and readiness signals (`poll`/`select`).
- `struct icmp_hdr`, `struct ip_hdr`, `chksum()`, `test_icmp()`, `test_icmpv6()`: raw-socket echo tests including checksum/header validation.
- `test_connect_time()`: validates `SO_CONNECT_TIME` on TCP vs UDP.
- `test_connect_udp()`: validates UDP `connect`/disconnect (`AF_UNSPEC`) and send/recv/getpeername semantics.
- `test_tcp_sendto_recvfrom()`: ensures TCP `sendto`/`recvfrom` ignore/retain caller addr buffers as expected.
- `test_select_after_WSAEventSelect()`: regression for event/select interaction.
- `test_broadcast()`: verifies `SO_BROADCAST` gating for IPv4 broadcast; IPv6 multicast send baseline.
- `test_send_buffering()` + thread helper: checks buffered send persistence after sender closure/cancel paths.
- `test_valid_handle()`: documents handle-validity differences (duplicated handles allowed in some APIs).
- `test_afunix_path()`, `test_afunix()`: AF_UNIX bind/connect/path encoding, file/reparse-point behavior, getsockname/getpeername sizing, failure modes.
- `START_TEST(sock)`: orchestrates suite order; explicitly keeps `test_iocp()` late due to destructive internal-state side effects.

### Dependencies
- Winsock APIs: `socket`, `bind`, `connect`, `recv/send`, `WSARecv/WSASend`, `WSAGetOverlappedResult`, `getsockopt/setsockopt`, `WSAEventSelect`, `select`, `poll` wrappers.
- Win32/NT primitives: events, threads, APC (`QueueUserAPC`), handle duplication, `DeviceIoControl`, reparse metadata, `Rtl*` path helpers.
- Test harness macros/helpers: `ok`, `todo_wine`, `broken`, `skip`, `win_skip`, `winetest_push_context/pop_context`, plus local helpers like `tcp_socketpair`, `set_blocking`, `close_with_rst`, `check_poll`.

### Integration role
- Serves as executable specification for Wine `ws2_32` behavior against Windows quirks, including version-dependent deviations (`< win7`, `< win8`, `>= win10 1809` comments).
- Protects regressions in areas where implementation crosses layers (`ws2_32` state tracking vs kernel handle lifecycle, overlapped completion, AF_UNIX filesystem surface).

### Risks and fragile areas
- Heavy reliance on timing (`WaitForSingleObject` with short timeouts), non-deterministic async behavior, and kernel/socket buffering can create flakes.
- Raw socket tests require privileges/capabilities (`WSAEACCES` paths are expected and skipped).
- Several assertions are explicitly unstable/version-variant (`todo_wine`, `broken`) and must not be treated as strict universal invariants.
- `test_iocp()` ordering warning indicates global process/socket-state side effects; reordering can invalidate unrelated tests.

### Study notes
- The chunk encodes many “Windows reality” edge cases; treat it as behavioral ground truth before refactoring Wine socket internals.
- The NTSTATUS mapping table and `WSAGetOverlappedResult` sweep are key for understanding how low-level completion states surface to user-mode Winsock errors.
- AF_UNIX tests reveal Windows-specific implementation detail: socket path represented as filesystem reparse point with `IO_REPARSE_TAG_AF_UNIX`.
- `SO_CONNECT_TIME` behavior distinction (TCP connected sockets report `0`, UDP stays `~0u`) is intentional and tested.
