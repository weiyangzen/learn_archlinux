# Research: sources/desktop/qtbase/src/network/socket/qsocks5socketengine.cpp

Source group: `group-014467-4e59479845fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/network/socket/qsocks5socketengine.cpp`
- **Purpose:** Implements SOCKS5 transport engine (`QAbstractSocketEngine` backend) for TCP connect, TCP bind/listen/accept emulation, and UDP associate tunneling.
- **Important symbols/config:** SOCKS5 protocol constants (`S5_*`), `MaxWriteBufferSize`, `Socks5BlockingBindTimeout`, `QSocks5SocketEnginePrivate::Socks5State`/`Socks5Mode`; compile-time gates `QT_NO_UDPSOCKET`, debug gates `QSOCKS5SOCKETLAYER_DEBUG`.
- **Core data flow:** Creates a proxy control `QTcpSocket`, runs state-machine handshake (method negotiation -> optional username/password auth -> request -> connected/bind/udp state), then forwards payload via `seal/unSeal` hooks.
- **Dependencies:** `QTcpSocket`, `QUdpSocket`, `QTcpServer` integration expectations, `QAbstractSocketEngine` receiver callbacks, `QAuthenticator`, `QDeadlineTimer`, `QRingBuffer`, global bind store (`Q_GLOBAL_STATIC`).
- **Integration role:** Registered through `QSocks5SocketEngineHandler`; picked when proxy type is `QNetworkProxy::Socks5Proxy`; supports `QTcpServer` accept path via descriptor indirection (`QSocks5BindStore`).
- **Risks/edge cases:**  
  - Domain-name parsing in `qt_socks5_get_host_address_and_port()` is partial and size checks are weak in that branch; interoperability and bounds-safety risk under malformed frames.  
  - `QSocks5BindStore` erases stale entries without visible ownership cleanup; potential leak/lifetime ambiguity.  
  - `_q_udpSocketReadNotification()` drops/returns on first malformed datagram, potentially allowing easy receive-path disruption.  
  - `close()` write-drain loop condition appears inverted (`while (!bytesToWrite())`), so flush behavior may be incorrect.
- **Study notes:** Focus first on handshake transitions (`_q_controlSocketReadNotification` switch + `parse*Reply`), then on bind-store lifecycle and UDP framing (`RSV/FRAG/ATYP` handling).

### FILE: `sources/desktop/qtbase/src/network/socket/qsocks5socketengine_p.h`
- **Purpose:** Private declarations for SOCKS5 engine, authenticators, state enums, and engine handler factory hooks.
- **Important symbols/config:** `QSocks5SocketEngine`, `QSocks5SocketEnginePrivate`, `QSocks5Authenticator`, `QSocks5PasswordAuthenticator`, `QSocks5SocketEngineHandler`; `QT_REQUIRE_CONFIG(socks5)`.
- **Dependencies:** Extends `QAbstractSocketEngine`/`QAbstractSocketEnginePrivate`; relies on Qt object slots (`Q_PRIVATE_SLOT`) for control/UDP notifications.
- **Integration role:** Contract surface used by `qsocks5socketengine.cpp`; factory enables pluggable engine creation in generic socket stack.
- **Risks:** Private API warning applies; enum/state changes can silently break behavior across Qt versions; no ABI stability guarantee.
- **Study notes:** Use this header as the state map/reference before reading cpp logic.

### FILE: `sources/desktop/qtbase/src/network/socket/qtcpserver.cpp`
- **Purpose:** Implements TCP server listen/accept queueing, pending-connection management, proxy resolution, and blocking wait API.
- **Important symbols/config:** `QTcpServerPrivate::readNotification()`, `listen()`, `setSocketDescriptor()`, `waitForNewConnection()`, `addPendingConnection()`, `setMaxPendingConnections()`, `listenBacklogSize`.
- **Dependencies:** `QAbstractSocketEngine` factory/receiver model, `QTcpSocket` for accepted sockets, optional proxy stack (`QNetworkProxyFactory`, capabilities filtering).
- **Integration role:** High-level server API over engine abstraction; works with native and proxy-backed engines (including SOCKS5 bind path).
- **Risks/behavioral notes:**  
  - Accept loop disables read notifications at max pending count; consumers must drain queue (`nextPendingConnection`) to resume flow.  
  - `pauseAccepting()/resumeAccepting()` assume valid engine lifecycle (caller misuse before `listen()` can be problematic).  
  - Proxy resolution intentionally bypasses proxy for loopback addresses.
- **Study notes:** Trace `listen()` -> engine creation/bind/listen -> receiver callback -> `incomingConnection()` default path.

### FILE: `sources/desktop/qtbase/src/network/socket/qtcpserver.h`
- **Purpose:** Public API for TCP listening server object and pending connection queue semantics.
- **Important symbols/config:** Signals `newConnection`, `pendingConnectionAvailable`, `acceptError`; overridables `incomingConnection`, `hasPendingConnections`, `nextPendingConnection`.
- **Dependencies:** QObject signal/slot model; `QAbstractSocket` error enums; `QHostAddress`; optional `QNetworkProxy`.
- **Integration role:** User-facing class that wraps engine internals from `qtcpserver.cpp`/`_p.h`.
- **Risks:** Reimplementers must call `addPendingConnection()` to preserve queue semantics; thread-affinity constraints still apply to returned `QTcpSocket`.
- **Study notes:** API surface is small; most behavior lives in private implementation.

### FILE: `sources/desktop/qtbase/src/network/socket/qtcpserver_p.h`
- **Purpose:** Internal `QTcpServerPrivate` state and engine receiver implementation.
- **Important symbols/config:** `pendingConnections`, `listenBacklog` default 50, `maxConnections`, `readNotification()` override, `resolveProxy()`.
- **Dependencies:** `QObjectPrivate`, `QAbstractSocketEngineReceiver`, `QAbstractSocketEngine`, `QNetworkProxy`.
- **Integration role:** Bridges low-level engine notifications into high-level server queue and signals.
- **Risks:** Private header instability; receiver callbacks must stay consistent with engine contract.
- **Study notes:** This file explains where queue limits and accept flow control are enforced.

### FILE: `sources/desktop/qtbase/src/network/socket/qtcpsocket.cpp`
- **Purpose:** Minimal `QTcpSocket` constructor/destructor and internal constructor wiring to `QAbstractSocket`.
- **Important symbols/config:** `QTcpSocket::QTcpSocket(...)` sets `isBuffered = true`; TCP sockets disallow unbuffered mode (documented).
- **Dependencies:** `QAbstractSocket` base behavior provides nearly all functionality.
- **Integration role:** Thin convenience layer for stream sockets used across Qt network stack.
- **Risks:** Little local logic; correctness depends on `QAbstractSocket` internals.
- **Study notes:** Treat as wrapper; inspect `QAbstractSocket` for actual connect/read/write behavior.

### FILE: `sources/desktop/qtbase/src/network/socket/qtcpsocket.h`
- **Purpose:** Public declaration for `QTcpSocket`.
- **Important symbols/config:** Inherits `QAbstractSocket`; Qt6 compatibility helper `bind(QHostAddress::SpecialAddress, ...)` for pre-Qt7.
- **Dependencies:** `QAbstractSocket`, `QHostAddress`, Qt object macros.
- **Integration role:** Public type consumed by `QTcpServer`, applications, and internal server accept path.
- **Risks:** Minimal; no extra state beyond base class.
- **Study notes:** API intentionally small because TCP behavior is centralized in base class.

### FILE: `sources/desktop/qtbase/src/network/socket/qtcpsocket_p.h`
- **Purpose:** Private class shell `QTcpSocketPrivate` deriving from `QAbstractSocketPrivate`.
- **Important symbols/config:** No additional fields/methods; only `Q_DECLARE_PUBLIC`.
- **Dependencies:** Private Qt socket internals.
- **Integration role:** Type anchor for possible TCP-specific private extensions.
- **Risks:** Private ABI only.
- **Study notes:** Low research value alone; pair with `qabstractsocket_p.*` for meaningful internals.

### FILE: `sources/desktop/qtbase/src/network/socket/qudpsocket.cpp`
- **Purpose:** Implements UDP datagram API, multicast helpers, datagram read/write paths, and lazy socket initialization.
- **Important symbols/config:** `QUdpSocketPrivate::doEnsureInitialized()`, `writeDatagram(...)`, `receiveDatagram()`, `readDatagram()`, `QT_CHECK_BOUND` macro, `QT_NO_UDPSOCKET`/`QT_NO_NETWORKINTERFACE`.
- **Dependencies:** `QAbstractSocket` + `QAbstractSocketEngine`, `QNetworkDatagram`, `QNetworkInterface`, proxy resolution inherited from base private class.
- **Integration role:** Datagram counterpart to TCP classes; interoperates with same engine abstraction and event signaling (`readyRead`, `bytesWritten`).
- **Risks/edge cases:**  
  - Read APIs require bound/valid socket; misuse triggers warnings and immediate failure.  
  - `writeDatagram` auto-binds in unconnected state, which may surprise callers expecting no implicit bind.  
  - Temporary engine codes (`-2`) are remapped to `TemporaryError`; caller must treat as retryable.
- **Study notes:** Key pattern is “ensure engine initialized, then delegate to engine”; inspect engine implementations for platform/proxy specifics.

### FILE: `sources/desktop/qtbase/src/network/socket/qudpsocket.h`
- **Purpose:** Public API for UDP socket datagram and multicast operations.
- **Important symbols/config:** `hasPendingDatagrams`, `pendingDatagramSize`, `receiveDatagram`, `readDatagram`, `writeDatagram` overloads, multicast functions gated by `QT_NO_NETWORKINTERFACE`.
- **Dependencies:** `QAbstractSocket`, `QNetworkDatagram`, `QHostAddress`.
- **Integration role:** Application-facing UDP interface over `qudpsocket.cpp` implementation and shared engine layer.
- **Risks:** Connected-vs-unconnected UDP semantics can cause misuse (`writeDatagram` on connected socket warning in docs).
- **Study notes:** API docs here are important for behavioral contracts (buffer truncation, pending datagram handling).

