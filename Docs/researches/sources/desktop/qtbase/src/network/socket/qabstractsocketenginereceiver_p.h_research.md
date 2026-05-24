# Research: sources/desktop/qtbase/src/network/socket/qabstractsocketenginereceiver_p.h

Source group: `group-014465-fb78cb715067`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/network/socket/qabstractsocket.cpp`
- **Purpose:** Core implementation of `QAbstractSocket` state machine, buffering, async notifier handling, connect/disconnect lifecycle, and blocking wait APIs.
- **Important symbols/config:** `DefaultConnectTimeout = 30s`, `QABSTRACTSOCKET_BUFFERSIZE=32768`, `isProxyError()`, notifier guards (`emittedReadyRead`, `emittedBytesWritten`), pause/resume notifier state, `Q_CHECK_SOCKETENGINE`.
- **Dependencies:** `QAbstractSocketEngine`, `QHostInfo` lookup (`qt_qhostinfo_lookup`), `QNetworkProxyFactory`, `QTimer`, `QDeadlineTimer`, `QIODevice` buffering/channels.
- **Integration role:** Bridges high-level socket API (`QTcpSocket`/`QUdpSocket`/`QSctp`) to engine backends and emits canonical Qt signals (`connected`, `readyRead`, `bytesWritten`, `errorOccurred`, state transitions).
- **Risks:** Signal reentrancy/state mutation during callbacks; unbounded write buffering by design; platform-specific close behavior (Windows `canCloseNotification` path); mixing blocking waits with signal-driven flow can deadlock/undefined app behavior.
- **Study notes:** Follow `_q_startConnecting` → `_q_connectToNextAddress` → `_q_testConnection`; inspect `disconnectFromHost()` deferred close path and buffer-limit logic (`setReadBufferSize`) for backpressure behavior.

## FILE: `sources/desktop/qtbase/src/network/socket/qabstractsocket.h`
- **Purpose:** Public API contract for stream/datagram socket abstraction.
- **Important symbols/config:** Public enums (`SocketType`, `SocketError`, `SocketState`, `SocketOption`, bind/pause flags), Qt 7 protocol alias to `QHostAddress::NetworkLayerProtocol`, blocking wait methods, proxy API.
- **Dependencies:** `QIODevice`, `QObject`, `QHostAddress`, optional `QNetworkProxy`.
- **Integration role:** Base class consumed by `QTcpSocket`, `QUdpSocket`, `QSslSocket`; declares key signals and protected setters for subclasses/engines.
- **Risks:** Queueing `SocketError`/`SocketState` across threads needs metatype registration; API allows both async and blocking patterns (easy misuse).
- **Study notes:** Compare enum surface here with engine-level option mapping in `qabstractsocketengine_p.h`.

## FILE: `sources/desktop/qtbase/src/network/socket/qabstractsocket_p.h`
- **Purpose:** Private state/logic holder for `QAbstractSocket`.
- **Important symbols/config:** Connection slots, proxy resolution fields (`proxy`, `proxyInUse`, `protocolTag`), socket state fields (`host`, `addresses`, ports, notifier flags, `connectTimer`, `hostLookupId`).
- **Dependencies:** `QIODevicePrivate`, `QAbstractSocketEngineReceiver`, `QAbstractSocketEngine`, `QNetworkProxy`.
- **Integration role:** Receives engine notifications and implements concrete transitions/read-write logic used by public methods.
- **Risks:** Internal invariants are fragile under reentrant signal paths; state fields must stay synchronized with `QIODevice`/engine.
- **Study notes:** `socketError` comment explicitly warns it must track `QIODevicePrivate::errorString`; check for subtle mismatch bugs during refactors.

## FILE: `sources/desktop/qtbase/src/network/socket/qabstractsocketengine.cpp`
- **Purpose:** Base engine plumbing and global socket-engine handler registry.
- **Important symbols/config:** `Q_GLOBAL_STATIC(socketHandlers)`, mutex-protected handler list, `createSocketEngine(...)` fallback to `QNativeSocketEngine`.
- **Dependencies:** `QSocketEngineHandler`, `QNativeSocketEngine`, `QNetworkProxy`, `QMutex`.
- **Integration role:** Factory/distribution layer letting proxy-specific or custom handlers provide engine implementations.
- **Risks:** If proxy remains `DefaultProxy`, factory returns `nullptr`; handler ordering matters (`prepend` on registration).
- **Study notes:** This is extension hook surface; inspect handler implementations (e.g., HTTP proxy engine) for behavior differences.

## FILE: `sources/desktop/qtbase/src/network/socket/qabstractsocketengine_p.h`
- **Purpose:** Private abstract interface for socket engines (native/proxy/other).
- **Important symbols/config:** Full virtual I/O contract, notification toggles, wait APIs with `QDeadlineTimer`, engine `SocketOption` enum, `PacketHeaderOptions`, `DefaultTimeout=30s`.
- **Dependencies:** `QObject`, `QHostAddress`, `QNetworkDatagram` internals, receiver interface.
- **Integration role:** Defines what `QAbstractSocketPrivate` relies on from any transport backend.
- **Risks:** Wide virtual surface means backend inconsistency can leak as subtle behavior divergence (timeouts, notifications, option semantics).
- **Study notes:** Map `QAbstractSocket::SocketOption` to engine `SocketOption` to verify unsupported/no-op cases per backend.

## FILE: `sources/desktop/qtbase/src/network/socket/qabstractsocketenginereceiver_p.h`
- **Purpose:** Callback interface from engine to owner (`QAbstractSocketPrivate` or peers).
- **Important symbols/config:** Pure virtual notification methods (`read/write/close/exception/connection`, optional proxy auth).
- **Dependencies:** `QNetworkProxy`, `QAuthenticator` (when proxy enabled).
- **Integration role:** Decouples engine implementations from socket private implementation details.
- **Risks:** Incorrect notification ordering in engine implementations can break higher-level state machine assumptions.
- **Study notes:** Cross-check emit/queue behavior in engine implementations (`qhttpsocketengine.cpp` especially).

## FILE: `sources/desktop/qtbase/src/network/socket/qhttpsocketengine.cpp`
- **Purpose:** Proxy engine implementing HTTP `CONNECT` tunneling over an internal `QTcpSocket`.
- **Important symbols/config:** Internal `HttpState` handshake (`None`, `ConnectSent`, `ReadResponseHeader`, etc.), CONNECT request construction, proxy auth via `QAuthenticatorPrivate`, queued emission helpers (`emitPending*`).
- **Dependencies:** `QTcpSocket`, `QHttpNetworkReply` parser, proxy headers, `QAuthenticator`, engine notification contract.
- **Integration role:** Plug-in backend selected by handler when `QNetworkProxy::HttpProxy` is in use for TCP sockets.
- **Risks:** Handshake/auth parsing is protocol-critical; credential resend/phase logic is complex; notification enable logic can strand buffered data if mishandled (code contains explicit mitigation).
- **Study notes:** Key paths: `slotSocketConnected()` builds CONNECT request; `slotSocketReadNotification()` drives status/auth transitions; `slotSocketError()` remaps underlying errors to proxy-specific ones.

## FILE: `sources/desktop/qtbase/src/network/socket/qhttpsocketengine_p.h`
- **Purpose:** Private declarations for HTTP proxy socket engine and handler.
- **Important symbols/config:** `QHttpSocketEngine` overrides complete engine interface; `QHttpSocketEnginePrivate` stores proxy/auth/handshake/notification state.
- **Dependencies:** `QAbstractSocketEngine`, `QNetworkProxy`, `QAuthenticatorPrivate`, `QHttpNetworkReply`.
- **Integration role:** Declares backend used by `QSocketEngineHandler` chain for HTTP proxy mode.
- **Risks:** Private header is internal/unstable; behavior relies on non-public auth internals.
- **Study notes:** Handler acceptance rules (TCP only + active socket parent + `HttpProxy`) are central to engine selection.

## FILE: `sources/desktop/qtbase/src/network/socket/qlocalserver.cpp`
- **Purpose:** Public `QLocalServer` implementation for accepting local IPC connections.
- **Important symbols/config:** Pending-connection queue management, `socketOptions` bindable property, overloads for name vs descriptor listen, backlog property.
- **Dependencies:** `QLocalServerPrivate` (platform-specific), `QLocalSocket`, `QAbstractSocket` error enums.
- **Integration role:** Uniform API across Unix-domain sockets / Windows named pipes / TCP fallback builds.
- **Risks:** `removeServer()` misuse can delete live endpoints on Unix; listener state must be managed before calling `nextPendingConnection()`.
- **Study notes:** `incomingConnection()` default creates `QLocalSocket` + `setSocketDescriptor`; override points are `incomingConnection()` and `addPendingConnection()`.

## FILE: `sources/desktop/qtbase/src/network/socket/qlocalserver.h`
- **Purpose:** Public API declaration for local IPC server.
- **Important symbols/config:** `SocketOptions` flags (`User/Group/Other/World/AbstractNamespace`), listen/wait API, `newConnection` signal, backlog setters.
- **Dependencies:** `QObject`, `QAbstractSocket` error type, `QProperty` bindable support.
- **Integration role:** Front-door interface for platform-dependent local server implementations.
- **Risks:** Option semantics vary by OS; API does not hide all platform quirks (documented in comments).
- **Study notes:** Pair with `_p.h` and platform `.cpp` files to understand real option effects.

## FILE: `sources/desktop/qtbase/src/network/socket/qlocalserver_p.h`
- **Purpose:** Private cross-platform storage/dispatch for `QLocalServer`.
- **Important symbols/config:** Platform branches:
  - `QT_LOCALSOCKET_TCP`: `QTcpServer` + `QMap` of sockets.
  - Windows: overlapped named-pipe listeners + `QWinEventNotifier`.
  - Unix: raw listen fd + `QSocketNotifier`.
- **Dependencies:** Platform headers, `QQueue<QLocalSocket*>`, bindable `socketOptions`.
- **Integration role:** Common API surface for platform-specific listen/accept/close/wait implementations.
- **Risks:** Resource lifecycle differs heavily by backend; notifier enable/disable logic tied to `maxPendingConnections`.
- **Study notes:** `listenBacklog` default is 50, separate from `maxPendingConnections` default 30.

## FILE: `sources/desktop/qtbase/src/network/socket/qlocalserver_tcp.cpp`
- **Purpose:** TCP-backed implementation of `QLocalServer` for `QT_LOCALSOCKET_TCP` builds.
- **Important symbols/config:** Binds on `QHostAddress::LocalHost`, stores server name→port mapping in `QSettings` key `QLocalServer/<name>`.
- **Dependencies:** `QTcpServer`, `QTcpSocket`, `QSettings`.
- **Integration role:** Emulates local-socket semantics on platforms/configurations without native local socket path.
- **Risks:** Name collision/staleness tied to settings store; security/isolation differs from true local domain sockets.
- **Study notes:** `_q_onNewConnection()` hands off socket descriptor; peers resolve connection info through same settings mapping (`qlocalsocket_tcp.cpp`).

## FILE: `sources/desktop/qtbase/src/network/socket/qlocalserver_unix.cpp`
- **Purpose:** Unix-domain-socket implementation of `QLocalServer`.
- **Important symbols/config:** Handles filesystem vs abstract namespace addresses, permission options mapping (`optionsForPlatform`), world-access temp-file + `chmod`/`rename` flow, poll-based blocking wait.
- **Dependencies:** POSIX socket/syscalls, `QSocketNotifier`, `QTemporaryDir`, `QDir/QFile`.
- **Integration role:** Primary Unix backend implementing listen/accept/cleanup/error mapping.
- **Risks:** Path length limits (`sockaddr_un.sun_path`), stale file/address-in-use behavior, permission setup failures can leave partial state.
- **Study notes:** `closeServer()` removes path unless abstract namespace; `setError()` maps `errno` to `QAbstractSocket::SocketError`.

## FILE: `sources/desktop/qtbase/src/network/socket/qlocalserver_win.cpp`
- **Purpose:** Windows named-pipe implementation of `QLocalServer`.
- **Important symbols/config:** Multiple overlapped `Listener`s, shared event handle with `QWinEventNotifier`, ACL creation from token user/group/world options, `PIPE_REJECT_REMOTE_CLIENTS`.
- **Dependencies:** Win32 pipe + security APIs (`CreateNamedPipe`, ACL/SID functions), `QWinEventNotifier`.
- **Integration role:** Accept loop and permission enforcement for Windows local IPC.
- **Risks:** Complex ACL/error paths; handle/event lifecycle correctness is critical; listener polling logic is intentionally non-deterministic across instances.
- **Study notes:** `listen(qintptr)` unsupported on Windows; `addListener()` both allocates pipe instance and initiates async `ConnectNamedPipe`.

## FILE: `sources/desktop/qtbase/src/network/socket/qlocalsocket.cpp`
- **Purpose:** Public `QLocalSocket` front-end plus docs and shared thin methods.
- **Important symbols/config:** Constructor forces unbuffered `QIODevice` chunking, state/name/socketOptions accessors, `open()` delegates to `connectToServer()`.
- **Dependencies:** `QLocalSocketPrivate` platform implementations.
- **Integration role:** Cross-platform API entrypoint for local IPC client connections.
- **Risks:** Much behavior is backend-specific and not visible here; misuse warnings for changing options/name outside `UnconnectedState`.
- **Study notes:** Most I/O and wait logic lives in platform-specific `.cpp` files (only TCP variant included in this group).

## FILE: `sources/desktop/qtbase/src/network/socket/qlocalsocket.h`
- **Purpose:** Public API declaration for local IPC client socket.
- **Important symbols/config:** Error/state enums mapped directly to `QAbstractSocket` values; socket option `AbstractNamespaceOption`; blocking waits and descriptor APIs.
- **Dependencies:** `QIODevice`, `QAbstractSocket`.
- **Integration role:** Stable surface used by apps; compatible error/state semantics with broader Qt socket APIs.
- **Risks:** Enum mapping assumes consistency with `QAbstractSocket`; cross-thread queued signal users still need metatype care.
- **Study notes:** Check private slots section for platform divergence (`QT_LOCALSOCKET_TCP`, Windows, Unix).

## FILE: `sources/desktop/qtbase/src/network/socket/qlocalsocket_p.h`
- **Purpose:** Private state and platform branching for `QLocalSocket`.
- **Important symbols/config:** `QLocalUnixSocket` helper subclass exposes protected `QTcpSocket` setters; platform-specific members (`tcpSocket`, Win pipe reader/writer, Unix delayed connect timer/notifier).
- **Dependencies:** `QIODevicePrivate`, `QTcpSocket`/pipe internals/`QAbstractSocketEngine` by platform.
- **Integration role:** Backend adapter layer that normalizes state/error propagation to `QLocalSocket`.
- **Risks:** Backend-specific async connect/error paths are easy to desynchronize from public state.
- **Study notes:** Unix backend includes delayed-connect machinery (`_q_connectToSocket`, `_q_abortConnectionAttempt`) not shown in this group.

## FILE: `sources/desktop/qtbase/src/network/socket/qlocalsocket_tcp.cpp`
- **Purpose:** TCP-backed `QLocalSocket` implementation for `QT_LOCALSOCKET_TCP`.
- **Important symbols/config:** Resolves server name via `QSettings` key `QLocalServer/<name>`, connects to `LocalHost:<port>`, maps errors/states from underlying `QTcpSocket`.
- **Dependencies:** `QLocalUnixSocket` wrapper, `QSettings`, `QTcpSocket`, `QLocalServer` naming convention.
- **Integration role:** Client-side counterpart to `qlocalserver_tcp.cpp`.
- **Risks:** Relies on settings coherence; non-native transport changes behavior/security compared to domain socket/named pipe semantics.
- **Study notes:** `setSocketDescriptor()` can reuse server-owned `QTcpSocket` child when parent is `QLocalServer`, avoiding duplicate socket wrapping.

