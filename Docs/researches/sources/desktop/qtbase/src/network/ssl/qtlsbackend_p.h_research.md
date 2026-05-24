# Research: sources/desktop/qtbase/src/network/ssl/qtlsbackend_p.h

Source group: `group-014469-617cb08c9652`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/network/ssl/qsslserver.cpp`
- **Purpose**: Implements `QSslServer` runtime behavior on top of `QTcpServer`, wrapping incoming TCP descriptors into `QSslSocket` and managing TLS handshake lifecycle.
- **Important symbols/config**:
  - `QSslServer::incomingConnection(qintptr)`: creates socket, applies `sslConfiguration()`, wires signal forwarding.
  - `QSslServerPrivate::initializeHandshakeProcess()`: sets `readyRead` gate + timeout timer per socket.
  - `checkClientHelloAndContinue()`: peeks first byte and only starts TLS if it matches `0x16` (TLS handshake record).
  - `handshakeTimeout` default `5000 ms`; configurable via `setHandshakeTimeout(int)`.
  - `socketData` (`QHash<quintptr, SocketData>`) tracks connections and timers before encryption completes.
- **Dependencies**: `QSslSocket`, `QSslConfiguration`, `QTcpServerPrivate`, `QTimer`, Qt signal/slot system.
- **Integration role**: Bridges low-level accepted sockets to high-level secure pending connections (`addPendingConnection`) only after `encrypted` signal.
- **Risks**:
  - First-byte heuristic (`0x16`) may reject non-standard/protocol-mixed flows.
  - Pre-encryption sockets are auto-deleted on error; user slots must be direct/timely.
  - Uses raw pointer value (`quintptr`) bookkeeping; comments note ABA hazard.
- **Study notes**: Focus on how pending-connection accounting includes both encrypted queue and in-progress handshake map (`totalPendingConnections()`), and why `resumeAccepting()` is triggered after timeout cleanup.

## FILE: `sources/desktop/qtbase/src/network/ssl/qsslserver.h`
- **Purpose**: Public API declaration for `QSslServer`.
- **Important symbols/config**:
  - Config API: `setSslConfiguration`, `sslConfiguration`, `setHandshakeTimeout`, `handshakeTimeout`.
  - Overridden `incomingConnection`.
  - TLS-centric signals with socket pointer context: `sslErrors`, `peerVerifyError`, `errorOccurred`, PSK/auth alerts, handshake interruption/start.
- **Dependencies**: `QTcpServer`, `QSslSocket`, `QSslConfiguration`, `QSslError`, `QSslPreSharedKeyAuthenticator`.
- **Integration role**: Defines secure-server contract for application code consuming QtNetwork.
- **Risks**: Signal semantics require synchronous handling for some flows (as documented in cpp); API itself doesn’t enforce that.
- **Study notes**: Compare with `QSslSocket` signals: this class adds `QSslSocket*` to support multi-client server context.

## FILE: `sources/desktop/qtbase/src/network/ssl/qsslserver_p.h`
- **Purpose**: Private implementation state for `QSslServer`.
- **Important symbols/config**:
  - `DefaultHandshakeTimeout = 5000`.
  - `SocketData` stores `readyReadConnection`, `destroyedConnection`, and `shared_ptr<QTimer>`.
  - `socketData: QHash<quintptr, SocketData>` for pre-handshake tracking.
  - Overrides `totalPendingConnections()`.
- **Dependencies**: `QTcpServerPrivate`, `QHash`, `QTimer`, `QSslConfiguration`.
- **Integration role**: Holds the transient handshake control plane not exposed in public API.
- **Risks**: Private ABI can change; `shared_ptr<QTimer>` is a copyability workaround for `QHash` value semantics.
- **Study notes**: `removeSocketData()` is intentionally safe to call during QObject destruction; only pointer identity is used.

## FILE: `sources/desktop/qtbase/src/network/ssl/qsslsocket.cpp`
- **Purpose**: Core TLS-over-TCP implementation for `QSslSocket`, including connection setup, handshake control, buffering, backend dispatch, certificate/cipher configuration, and blocking waits.
- **Important symbols/config**:
  - Modes: `UnencryptedMode`, `SslClientMode`, `SslServerMode`.
  - Entry points: `connectToHostEncrypted`, `startClientEncryption`, `startServerEncryption`.
  - Error policy: `ignoreSslErrors()` / `ignoreSslErrors(list)` + `verifyErrorsHaveBeenIgnored()`.
  - Backend indirection via `QSslSocketPrivate::backend` (`QTlsPrivate::TlsCryptograph`).
  - Global/default TLS state via `QSslSocketGlobalData` + mutex-protected configuration/ciphers/curves.
  - Backend selection APIs: `availableBackends`, `activeBackend`, `setActiveBackend`, protocol/feature/class queries.
  - Hostname verification helper: `isMatchingHostname` with wildcard and IDN checks.
- **Dependencies**: `qsslsocket_p.h`, `qtlsbackend_p.h`, `qsslconfiguration_p.h`, `QTcpSocket`, `QMutex`, TLS backend plugins.
- **Integration role**: Main consumer-facing SSL socket abstraction; used directly by apps and by `QSslServer`.
- **Risks**:
  - Handshake/error handling is timing-sensitive (direct-vs-queued signal expectations).
  - Misuse of `ignoreSslErrors` can silently weaken trust.
  - Backend must exist and implement socket class; otherwise TLS operations fail early.
  - Global backend choice is process-wide and locked after first use.
- **Study notes**: Track state transitions through `_q_*` private slots and `transmit()` calls; this is where plain TCP signals become TLS behavior.

## FILE: `sources/desktop/qtbase/src/network/ssl/qsslsocket.h`
- **Purpose**: Public API for TLS socket class.
- **Important symbols/config**:
  - TLS connection APIs (`connectToHostEncrypted`, `start*Encryption`, `waitForEncrypted`).
  - TLS configuration/cert/key accessors.
  - Backend introspection/control static APIs.
  - Signals for TLS lifecycle (`encrypted`, `sslErrors`, `handshakeInterruptedOnError`, alerts, PSK).
- **Dependencies**: `QTcpSocket`, `QSsl*` types, conditional `QT_NO_SSL`.
- **Integration role**: Primary stable interface for encrypted client/server socket operations in QtNetwork.
- **Risks**: Public API permits insecure choices (e.g., blanket `ignoreSslErrors`); caller responsibility is significant.
- **Study notes**: Private slots (`Q_PRIVATE_SLOT`) show extensive delegation into `QSslSocketPrivate`.

## FILE: `sources/desktop/qtbase/src/network/ssl/qsslsocket_p.h`
- **Purpose**: Internal state machine and helper API backing `QSslSocket`.
- **Important symbols/config**:
  - State flags: `initialized`, `autoStartHandshake`, `connectionEncrypted`, `paused`, `flushTriggered`.
  - `configuration` (`QSslConfigurationPrivate`) and verification override `verificationPeerName`.
  - Static backend control: `backendMutex`, `activeBackendName`, `tlsBackend`.
  - Internal operations: `transmit`, `start*Encryption`, `continueHandshake`, buffer accessors.
- **Dependencies**: `QTcpSocketPrivate`, `qtlsbackend_p.h`, `qsslconfiguration_p.h`.
- **Integration role**: Adapts `QTcpSocketPrivate` behavior into TLS-aware semantics and exposes hooks used by backend cryptograph implementations.
- **Risks**: Tight coupling to backend contract; regression potential in subtle buffering/state edges.
- **Study notes**: Important seam for debugging TLS behavior is `plainSocket` + `_q_*` slot forwarding plus backend callbacks.

## FILE: `sources/desktop/qtbase/src/network/ssl/qtlsbackend.cpp`
- **Purpose**: Plugin/factory infrastructure for TLS backends and shared backend-side helpers for SSL classes.
- **Important symbols/config**:
  - `BackendCollection`: discovers/stores backend plugin instances via `QFactoryLoader`.
  - `QTlsBackend::defaultBackendName()`: prefers `openssl`, then `schannel`, then `securetransport`, then others, then `cert-only`.
  - `findBackend`, `availableBackendNames`, and static feature/protocol/class query wrappers.
  - Base implementations emit warnings for unsupported capabilities (`REPORT_MISSING_SUPPORT`).
  - Helper mutators bridging backend internals to `QSslSocketPrivate/QSslConfiguration` (peer cert/session/ALPN/roots).
- **Dependencies**: Qt plugin loader infra, `qsslsocket_p.h`, certificate/key internals.
- **Integration role**: Central abstraction boundary between QtNetwork SSL APIs and concrete TLS libraries.
- **Risks**:
  - Backend lifecycle and global selection are shared state; wrong initialization order can lock undesired backend.
  - Default helper methods may silently degrade functionality if backend forgets to override required virtuals.
- **Study notes**: Distinguish “backend discovery/selection” from “backend cryptography implementation”; this file mainly orchestrates and provides glue utilities.

## FILE: `sources/desktop/qtbase/src/network/ssl/qtlsbackend_p.h`
- **Purpose**: Private interface contracts for backend implementers (`QTlsBackend`, `QTlsPrivate::*` abstract types).
- **Important symbols/config**:
  - `QTlsPrivate::TlsKey`, `X509Certificate`, `TlsCryptograph`, and DTLS interfaces define required backend behavior.
  - Function-pointer typedefs (`X509*Reader/Verifier`) expose cert parsing/verification hooks.
  - `QTlsBackend` virtual surface declares capability reporting + object factories + helper statics.
  - `QTlsBackend_iid` and `Q_DECLARE_INTERFACE` bind plugin interface ID.
- **Dependencies**: QtNetwork private/public SSL types, Qt object system, conditional SSL/DTLS build flags.
- **Integration role**: Formal contract layer enabling interchangeable TLS backend plugins.
- **Risks**:
  - Private header: binary/source instability across Qt versions.
  - Broad virtual interface increases risk of partial backend implementations that compile but miss critical behavior.
- **Study notes**: For backend development, treat this as the authoritative spec; cross-check cpp defaults to identify methods that must be overridden for real-world support.

