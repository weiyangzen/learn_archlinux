# Research: sources/desktop/qtbase/src/network/socket/qnativesocketengine_unix.cpp

Source group: `group-014466-5d2cb26aaf02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/network/socket/qlocalsocket_unix.cpp`
- **Purpose:** Unix implementation of `QLocalSocket` over `PF_UNIX` stream sockets, including connect lifecycle, state/error mapping, descriptor adoption, and blocking wait helpers.
- **Important symbols/config:** `QT_CONNECT_TIMEOUT` (30s), `pathNameForConnection()`, `optionsForPlatform()`, `_q_connectToSocket()`, `parseSockaddr()`, `cancelDelayedConnect()`, `socketOptions` with `AbstractNamespaceOption`.
- **Dependencies:** `qnet_unix_p.h` wrappers (`qt_safe_socket/connect/poll`), `QAbstractSocket` state/error enums, `QSocketNotifier`/`QTimer`, `QStringDecoder` for sockaddr decoding.
- **Integration role:** Bridges public `QLocalSocket` API to Unix-domain semantics while reusing `unixSocket` for I/O/signals; interoperates with `QLocalServer` via descriptor introspection (`describeSocket()`).
- **Risks:** path length hard-limit (`sun_path`), abstract namespace binary-name decoding may fail silently, retry loop on `EAGAIN` depends on notifier/timer correctness, mixed errno→Qt error collapsing can hide nuance.
- **Study notes:** Pay attention to delayed connect path (`EAGAIN`), reset behavior in `setErrorAndEmit()` (forces unconnected + close), and `waitForConnected()` polling loop semantics with deadline.

## `sources/desktop/qtbase/src/network/socket/qlocalsocket_win.cpp`
- **Purpose:** Windows implementation of `QLocalSocket` using named pipes with overlapped read/write workers.
- **Important symbols/config:** `QSocketPoller` helper, `_q_winError()`, `connectToServer()` pipe path `\\\\.\\pipe\\`, `transformPipeReaderResult()`, `_q_pipeClosed()`.
- **Dependencies:** `QWindowsPipeReader`/`QWindowsPipeWriter`, Win32 APIs (`CreateFile`, `WaitNamedPipe`, `WaitForMultipleObjectsEx`), `QDeadlineTimer`, scoped reentrancy guards (`QScopedValueRollback`).
- **Integration role:** Adapts pipe event model to Qt socket-like API (`readyRead`, `bytesWritten`, state transitions) and synchronous waits.
- **Risks:** subtle close ordering (writer pending vs close), polling loops can spin with short waits, Windows error translation is partial, async reader inactivity requires explicit pipe-state peeks.
- **Study notes:** `waitForDisconnected/ReadyRead/BytesWritten` are not thin wrappers; they actively drive worker checks and close detection.

## `sources/desktop/qtbase/src/network/socket/qnativesocketengine.cpp`
- **Purpose:** Cross-platform high-level orchestration for native socket engine behavior (state checks, API contracts, notifier wiring, wait semantics, error strings).
- **Important symbols/config:** guard macros (`Q_CHECK_*`), `QNativeSocketEnginePrivate::setError()`, `adjustAddressProtocol()`, `checkProxy()`, notifier classes (`QReadNotifier`, `QWriteNotifier`, `QExceptionNotifier`).
- **Dependencies:** platform backends via private methods (`native*`), `QAbstractSocketEngine` base, optional proxy stack (`QNetworkProxy`, `QTcpServer`, `QSctpServer`), event dispatcher.
- **Integration role:** Main glue between Qt socket classes (`QTcpSocket`, `QUdpSocket`, servers) and OS-specific backend files; owns state machine + notification enablement.
- **Risks:** first-error latching (`hasSetSocketError`) can obscure later failures, timeout handling resets latch intentionally (easy to misuse), platform-specific connect completion paths diverge (notably Windows).
- **Study notes:** Read alongside unix/win backend implementations; many public methods are policy wrappers around `native*`.

## `sources/desktop/qtbase/src/network/socket/qnativesocketengine_p.h`
- **Purpose:** Private interface declaration for `QNativeSocketEngine` plus sockaddr helper overloads.
- **Important symbols/config:** `setSockaddr()` overload set, `QT_SOCKLEN_T`/`QT_SOCKOPTLEN_T`, full virtual override list for engine API.
- **Dependencies:** `QAbstractSocketEngine` private API, `QHostAddress`, `QNetworkInterface`, platform socket headers.
- **Integration role:** Contract surface consumed by higher layers and implemented through `QNativeSocketEnginePrivate` backends.
- **Risks:** private-header instability by design; helper overload behavior depends on protocol assumptions (`AnyIPProtocol` mapped to IPv6 path).
- **Study notes:** Good map of supported operations and capability boundaries (multicast, datagram metadata, wait APIs).

## `sources/desktop/qtbase/src/network/socket/qnativesocketengine_p_p.h`
- **Purpose:** Deep private data/ABI header for `QNativeSocketEnginePrivate` and backend function declarations.
- **Important symbols/config:** `qt_sockaddr` union, `ErrorString` enum taxonomy, `setPortAndAddress()` forced-protocol logic, Win fallback typedefs for `WSARecvMsg`/`WSASendMsg`.
- **Dependencies:** backend cpp files (`*_unix.cpp`, `*_win.cpp`), `QAbstractSocketEnginePrivate`, low-level system headers.
- **Integration role:** Central internal state model and native operation entry points shared by platform implementations.
- **Risks:** large cross-platform surface increases drift risk; error enum/string mapping consistency is critical across backends.
- **Study notes:** Treat as the canonical list of backend responsibilities and internal fields (`socketDescriptor`, notifier pointers, stream counts, protocol/type).

## `sources/desktop/qtbase/src/network/socket/qnativesocketengine_unix.cpp`
- **Purpose:** Unix backend for native socket creation, options, connect/bind/listen/accept, datagram I/O + ancillary metadata, multicast, polling.
- **Important symbols/config:** `convertToLevelAndOption()`, `createNewSocket()` dual-stack attempt, `nativeReceiveDatagram()`/`nativeSendDatagram()` control-message parsing, `nativeSelect()` via `poll`.
- **Dependencies:** `qnet_unix_p.h` safe wrappers, POSIX socket API, optional SCTP, optional network interface support, wasm specialization.
- **Integration role:** Implements all `native*` operations consumed by `qnativesocketengine.cpp`.
- **Risks:** heavy `#ifdef` matrix (OS/SCTP/WASM/etc.), datagram truncation/size probing differences by platform, SCTP feature probing can fail after socket accepted, mixed return conventions (`-2` temporary no-data).
- **Study notes:** Focus on sentinel returns and error mappings; many higher-level behaviors depend on those exact values.

## `sources/desktop/qtbase/src/network/socket/qnativesocketengine_win.cpp`
- **Purpose:** Windows backend for socket engine using Winsock, including extension function setup (`WSARecvMsg`/`WSASendMsg`), select-based waits, multicast/interface binding, datagram metadata.
- **Important symbols/config:** `setErrorFromWSAError()`, `createNewSocket()` with `WSA_FLAG_NO_HANDLE_INHERIT|OVERLAPPED`, `SIO_UDP_CONNRESET`, `nativePendingDatagramSize()` growth loop, dual-stack handling.
- **Dependencies:** Winsock2/WS2tcpip APIs, Qt notifier/event-dispatcher integration, network interface APIs.
- **Integration role:** Windows counterpart to unix backend; preserves same `native*` contracts for upper engine logic.
- **Risks:** complex WSA error landscape, API behavior differences across Windows versions, send/recv extension availability fallback paths, select exception-fd quirks during connect.
- **Study notes:** Compare with Unix backend to understand semantic normalization (especially error and temporary conditions).

## `sources/desktop/qtbase/src/network/socket/qnet_unix_p.h`
- **Purpose:** Unix helper wrappers around socket syscalls with Qt safety conventions (EINTR loops, CLOEXEC, optional NONBLOCK, SIGPIPE suppression).
- **Important symbols/config:** `qt_safe_socket`, `qt_safe_accept`, `qt_safe_connect`, `qt_safe_sendmsg`, `qt_safe_recvmsg`, `QT_SOCKET_CONNECT` redefinition.
- **Dependencies:** `qcore_unix_p.h`, POSIX socket/fcntl/ioctl interfaces, platform feature macros (`QT_THREADSAFE_CLOEXEC`, `accept4`).
- **Integration role:** Foundational utility used by multiple Qt network Unix implementations to enforce consistent descriptor hygiene.
- **Risks:** macro redefinitions can surprise external includes if ordering changes; behavior varies by compile-time feature availability.
- **Study notes:** Key place for close-on-exec and EINTR policy; impacts security and robustness broadly.

## `sources/desktop/qtbase/src/network/socket/qsctpserver.cpp`
- **Purpose:** `QTcpServer`-derived SCTP server convenience layer supporting datagram mode and TCP-emulation mode.
- **Important symbols/config:** `maximumChannelCount`, `configureCreatedSocket()` setting `MaxStreamsSocketOption`, `incomingConnection()`, `nextPendingDatagramConnection()`.
- **Dependencies:** `QSctpSocket`, `QAbstractSocketEngine`, `QTcpServerPrivate`.
- **Integration role:** Entry point for accepting SCTP connections with channel-count negotiation exposed at server level.
- **Risks:** not supported on Windows; mode semantics depend on channel count conventions (`-1` emulation, `0` peer-defined).
- **Study notes:** `nextPendingDatagramConnection()` filters queue by runtime socket mode rather than separate pending list type.

## `sources/desktop/qtbase/src/network/socket/qsctpserver.h`
- **Purpose:** Public API declaration for `QSctpServer`.
- **Important symbols/config:** `setMaximumChannelCount()`, `maximumChannelCount()`, `nextPendingDatagramConnection()`, overridden `incomingConnection`.
- **Dependencies:** `QTcpServer`, conditional build guard `QT_NO_SCTP`.
- **Integration role:** Exposes SCTP server capabilities to user code while reusing TCP server infrastructure.
- **Risks:** API availability is compile-time dependent; consumers must handle absent SCTP builds.
- **Study notes:** Small header; behavior mostly in cpp/private classes.

## `sources/desktop/qtbase/src/network/socket/qsctpserver_p.h`
- **Purpose:** Private implementation class for `QSctpServer`.
- **Important symbols/config:** `QSctpServerPrivate : QTcpServerPrivate`, `maximumChannelCount`, override `configureCreatedSocket()`.
- **Dependencies:** `qtcpserver_p.h`.
- **Integration role:** Injects SCTP-specific socket-engine option setup into generic server creation flow.
- **Risks:** private ABI volatility.
- **Study notes:** Minimal but central to channel-count propagation on accepted sockets.

## `sources/desktop/qtbase/src/network/socket/qsctpsocket.cpp`
- **Purpose:** SCTP socket implementation on top of `QTcpSocket` with optional datagram multi-stream mode.
- **Important symbols/config:** `maximumChannelCount` (`-1` stream emulation), `canReadNotification()` datagram reassembly via `endOfRecord`, per-channel `readHeaders`/`writeHeaders`, `writeDatagram()`, `readDatagram()`.
- **Dependencies:** `QAbstractSocketEngine` datagram APIs (`WantAll`, `writeDatagram`), `QNetworkDatagramPrivate`, base `QTcpSocketPrivate` buffering/channels.
- **Integration role:** Provides application-facing SCTP API while leveraging existing TCP socket machinery for connection lifecycle/signals.
- **Risks:** mode-dependent behavior can be surprising (standard `read/write` allowed but lose datagram-header tracking), per-channel buffering/state complexity, unsupported on Windows.
- **Study notes:** Understand dual-mode branching first; many overrides defer to base when not in datagram mode.

## `sources/desktop/qtbase/src/network/socket/qsctpsocket.h`
- **Purpose:** Public API declaration for `QSctpSocket`.
- **Important symbols/config:** mode controls (`setMaximumChannelCount`, `isInDatagramMode`), datagram operations (`readDatagram`, `writeDatagram`), overrides for `close`/`disconnectFromHost`.
- **Dependencies:** `QTcpSocket`, `QNetworkDatagram`, `QT_NO_SCTP` guard.
- **Integration role:** User-facing SCTP endpoint abstraction compatible with Qt socket patterns.
- **Risks:** compile-time feature gating; behavior differs materially from `QTcpSocket` in datagram mode.
- **Study notes:** API intentionally mirrors TCP where possible, then adds SCTP-specific channel/datagram calls.

## `sources/desktop/qtbase/src/network/socket/qsctpsocket_p.h`
- **Purpose:** Private data/override declarations for `QSctpSocket`.
- **Important symbols/config:** `QSctpSocketPrivate` overrides `canReadNotification()`/`writeToSocket()`, `incomingDatagram`, `readHeaders`/`writeHeaders` as `deque<QIpPacketHeader>`.
- **Dependencies:** `qtcpsocket_p.h`, `qnetworkdatagram_p.h`, Qt containers.
- **Integration role:** Adds SCTP datagram header bookkeeping and per-channel state on top of TCP private implementation.
- **Risks:** header queue and buffer synchronization correctness is essential to avoid channel/header mismatch.
- **Study notes:** This file is the structural key for understanding why cpp logic can mix TCP buffer APIs with SCTP packet metadata.

