# Research: sources/desktop/qtbase/tests/auto/network/ssl/qdtls/CMakeLists.txt

Source group: `group-016387-ba1d7f7f7fc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/CMakeLists.txt`

**Purpose**
- Defines the `tst_qdtls` Qt auto-test target for DTLS behavior in Qt Network.
- Supports both in-tree Qt build and standalone test build mode.

**Important Symbols / Configuration**
- `find_package(Qt6BuildInternals ... STANDALONE_TEST)`: required only when not building inside full Qt tree.
- `test_data` includes `"certs"`: certificate/key fixtures required by runtime tests.
- `qt_internal_add_test(tst_qdtls ...)`:
  - `SOURCES`: `tst_qdtls.cpp`
  - `LIBRARIES`: `Qt::NetworkPrivate` (test depends on private network APIs/test infra)
  - `TESTDATA`: bundled cert fixtures
  - `BUNDLE_ANDROID_OPENSSL_LIBS`: ensures OpenSSL libs are packaged for Android test runs.

**Dependencies**
- CMake >= 3.16 in standalone mode.
- Qt test build internals and Qt Network private target.
- External TLS backend availability at runtime (validated in test code, not here).

**Integration Role**
- Build-system glue connecting DTLS test source + cert assets into Qt’s test runner ecosystem.

**Risks**
- If `certs` fixture layout changes, runtime tests fail even if compile passes.
- Private library link means tighter coupling to internal Qt ABI/layout.

**Study Notes**
- Good minimal example of Qt test CMake pattern with conditional standalone setup and test data packaging.


## FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/tst_qdtls.cpp`

**Purpose**
- End-to-end and API-contract test suite for `QDtls` over `QUdpSocket`.
- Validates handshake state machine, configuration rules, certificate/PSK flows, cipher/protocol negotiation, encrypted datagram I/O, shutdown, retransmission, and error reporting.

**Important Symbols / Configuration**
- Test harness class: `tst_QDtls : QObject` with `initTestCase()` and `init()` lifecycle.
- Core state:
  - `serverSocket` / `clientSocket` (`QUdpSocket`)
  - `serverCrypto` / `clientCrypto` (`std::unique_ptr<QDtls>`)
  - certificate/key fixtures (`selfSignedCert`, `serverKeySS`, `certDirPath`)
  - timeouts: `HandshakeTimeout = 5s`, `DataExchangeTimeout = 1s`.
- Helper macros:
  - `QDTLS_VERIFY_NO_ERROR`
  - `QDTLS_VERIFY_HANDSHAKE_SUCCESS`
- Signal-driven loop:
  - `readyRead` -> `handshakeReadyRead()` during handshake.
  - `readyRead` -> `encryptedReadyRead()` after secure channel established.
  - `QDtls::handshakeTimeout` -> `handleHandshakeTimeout()` for retransmit handling.
- Test coverage highlights:
  - construction/config invariants (`construction`, `configuration`, `invalidConfiguration`, `setPeer`)
  - handshake variants (`handshake`, `handshakeWithRetransmission`)
  - negotiated properties (`sessionCipher`, `cipherPreferences`, `protocolVersionMatching`)
  - certificate verification control (`verificationErrors`, `presetExpectedErrors`, `verifyServerCertificate`, `verifyClientCertificate`, `blacklistedCerificate`)
  - encrypted data path + shutdown (`readWriteEncrypted`)
  - oversize datagram behavior (`datagramFragmentation`).

**Dependencies**
- Qt modules: `QtTest`, `QtNetwork`, `QtCore`.
- TLS backend capabilities checked with `TlsAux::classImplemented(QSsl::ImplementedClass::Dtls)` and `QSslSocket::supportsSsl()`.
- Certificate/key fixtures under `certs/`.
- OpenSSL-version-conditional protocol rows (`sslLibraryVersionNumber()` and DTLS 1.0 deprecation windows).

**Integration Role**
- Regression safety net for `QDtls` API semantics and backend interoperability.
- Exercises realistic client/server UDP flow rather than pure unit mocks, making it valuable for backend/provider changes (OpenSSL and Qt TLS stack).

**Risks**
- Timing sensitivity: event-loop and retransmission tests may be flaky on slow/loaded CI.
- Backend variability: cipher/protocol availability differs by OpenSSL version/build flags.
- Test correctness relies on fixture cert validity and expected blacklist behavior.
- `handleHandshakeTimeout()` always calls `handleTimeout(&clientSocket)` regardless of sender side; this is intentional in-context but a subtle coupling point worth scrutiny when refactoring.
- Typo in test name `blacklistedCerificate` could reduce discoverability.

**Study Notes**
- Useful reference for correct `QDtls` state transitions (`HandshakeNotStarted`/`InProgress`/`Complete`/`PeerVerificationFailed`).
- Shows strict invalid-parameter checks across API surface (`nullptr` socket, operations in wrong state).
- Demonstrates two trust models: PSK-only and cert-based PKI, including selective verification-error ignoring/resume flows.

