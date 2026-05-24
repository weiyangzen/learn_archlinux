# Research: sources/desktop/qtbase/tests/auto/network/access/http2/certs/fluke.cert

Source group: `group-016326-f75215910dcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/access/http2/certs/fluke.cert`

- **Purpose**
  - PEM-encoded X.509 certificate used by Qt’s `tst_http2` server-side TLS test fixture.
  - Loaded as local certificate chain in `Http2Server::incomingConnection()` (`http2srv.cpp`) for non-cleartext HTTP/2 test modes.

- **Important symbols / configuration**
  - Subject/Issuer: `C=NO, ST=Oslo, L=Oslo, O=The Qt Company, OU=R&D, CN=H2 Tester, email=minimi@qt.io`.
  - Self-signed (subject == issuer), RSA 4096-bit public key, `sha256WithRSAEncryption`.
  - Validity: `Not Before Oct 26 2020 GMT`, `Not After Oct 2 2120 GMT`.
  - Extensions:
    - `Basic Constraints (critical): CA:TRUE`
    - Subject Key Identifier present
    - Authority Key Identifier matches SKI (consistent with self-signed cert).

- **Dependencies**
  - Qt Network SSL classes: `QSslCertificate::fromPath(...)`, `QSslSocket::setLocalCertificateChain(...)`.
  - Included as test data via `CMakeLists.txt` `TESTDATA` entry.

- **Integration role**
  - Used by the in-process HTTP/2 test server when TLS is enabled (`h2`/ALPN paths).
  - Handshake behavior in tests is permissive (`setPeerVerifyMode(QSslSocket::VerifyNone)`), so trust-chain strictness is intentionally not the focus.

- **Risks**
  - `CA:TRUE` is broader than needed for a leaf server cert; acceptable for isolated test fixture but could mislead if reused.
  - Very long validity window (to 2120) avoids expiry flakes but departs from production PKI norms.
  - No visible SAN extension in this file; hostname validation would be problematic in strict real-world verification flows.

- **Study notes**
  - Good example of deterministic, expiry-resistant TLS fixture data for CI.
  - If modern TLS validation behavior is under test, consider a separate fixture with `CA:FALSE`, SANs, and realistic chain structure.

---

## FILE: `sources/desktop/qtbase/tests/auto/network/access/http2/certs/fluke.key`

- **Purpose**
  - PEM PKCS#8 private key paired with `fluke.cert`, used by Qt HTTP/2 TLS test server to complete server authentication during handshake.

- **Important symbols / configuration**
  - RSA private key, 4096-bit, 2-prime, exponent `65537`.
  - Modulus matches the certificate’s public modulus (correct keypair).
  - Loaded in `http2srv.cpp` via:
    - `QFile(... "certs/fluke.key")`
    - `QSslKey(file.readAll(), QSsl::Rsa, QSsl::Pem, QSsl::PrivateKey)`
    - `sslSocket->setPrivateKey(key)`.

- **Dependencies**
  - Qt SSL stack (`QSslKey`, `QSslSocket`) and backend crypto provider support for RSA/TLS.
  - Bundled through `CMakeLists.txt` `TESTDATA`, so runtime path resolution works in test environment/resource mode.

- **Integration role**
  - Enables test server TLS startup (`startServerEncryption()`), including ALPN HTTP/2 negotiation branch.
  - Required counterpart to `fluke.cert`; without it, encrypted HTTP/2 test scenarios fail before protocol-level assertions.

- **Risks**
  - Private key is intentionally committed; acceptable only because this is non-production test material.
  - Reuse outside test scope would be a security issue; fixture should remain clearly isolated.
  - Large RSA-4096 key increases handshake cost slightly versus smaller test keys (usually acceptable for small test suites).

- **Study notes**
  - Useful reference for Qt test-certificate loading flow.
  - For faster local iteration, a smaller throwaway test key can reduce TLS setup overhead, but would trade off parity with stronger-key paths.

