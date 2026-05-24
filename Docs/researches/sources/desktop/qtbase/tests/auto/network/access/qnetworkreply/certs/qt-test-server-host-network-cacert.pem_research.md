# Research: sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/certs/qt-test-server-host-network-cacert.pem

Source group: `group-016345-5ab763433264`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/certs/aspiriniks.ca.crt`
- **Purpose**: Legacy self-signed PEM certificate fixture (CN `aspiriniks.troll.no`).
- **Important symbols/config**: X.509 v1, RSA-2048, `sha1WithRSAEncryption`, validity **2008-11-01 to 2009-11-01** (expired), subject==issuer.
- **Dependencies**: Parsed by Qt SSL backends (`QSslCertificate`/OpenSSL-compatible loaders).
- **Integration role**: No direct reference found in `tests/auto/network/access` current sources; likely retained historical fixture.
- **Risks**: Expired + SHA-1; unsuitable outside controlled tests.
- **Study notes**: Because it is v1 (no extensions), trust behavior can vary by backend/policy.

### `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/certs/fluke.cert`
- **Purpose**: Test server certificate file containing both an OpenSSL text dump and PEM body.
- **Important symbols/config**: X.509 v3, serial `00`, RSA-1024, `sha1WithRSAEncryption`, `Basic Constraints: CA:FALSE`, validity **2007-12-04 to 2035-04-21**.
- **Dependencies**: Consumed by Qt SSL loading paths that accept PEM; text preamble is informational.
- **Integration role**: Referenced by HTTP/2 test server (`tests/auto/network/access/http2/http2srv.cpp`), not directly by `tst_qnetworkreply.cpp`.
- **Risks**: 1024-bit RSA + SHA-1 are weak/deprecated; dual-format file may confuse non-robust parsers.
- **Study notes**: Modulus matches `fluke.key` (verified).

### `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/certs/fluke.key`
- **Purpose**: Private key paired with `fluke.cert`.
- **Important symbols/config**: RSA private key, 1024-bit, exponent 65537.
- **Dependencies**: Loaded by `QSslKey`/OpenSSL-compatible key parsers.
- **Integration role**: Used by HTTP/2 test server path (`http2/http2srv.cpp`).
- **Risks**: Private key in repo (acceptable for test fixtures only); cryptographically weak by modern standards.
- **Study notes**: Pairing with `fluke.cert` is correct (matching modulus hash).

### `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/certs/qt-test-net-cacert.pem`
- **Purpose**: CA/trust fixture for wildcard test server naming mode.
- **Important symbols/config**: Self-signed v1 cert, CN `*.test-net.qt.local`, RSA-1024, `md5WithRSAEncryption`, validity **2018-07-01 to 2048-06-23**.
- **Dependencies**: Loaded via `QSslCertificate::fromPath`, applied with `QSslConfiguration::setCaCertificates`.
- **Integration role**: Selected as `certsFilePath` when `QT_TEST_SERVER` and `QT_TEST_SERVER_NAME` are defined in `tst_qnetworkreply.cpp`.
- **Risks**: MD5 signature + 1024-bit key; no v3 CA extensions.
- **Study notes**: Intended for deterministic test trust, not real PKI validation quality.

### `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/certs/qt-test-server-cacert.pem`
- **Purpose**: Default CA/trust fixture for qnetworkreply SSL tests when external test-server-name mode is not used.
- **Important symbols/config**: Self-signed v1 cert, CN `qt-test-server.qt-test-net`, RSA-1024, `sha512WithRSAEncryption`, validity **2022-06-24 to 2032-06-21**.
- **Dependencies**: Same `QSslCertificate::fromPath` + `QSslConfiguration::setCaCertificates` path.
- **Integration role**: `certsFilePath` default branch in `tst_qnetworkreply.cpp` (`#else` of `QT_TEST_SERVER`).
- **Risks**: 1024-bit key and no v3 CA constraints/extensions.
- **Study notes**: Strong hash does not compensate for short RSA key and v1 profile.

### `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/certs/qt-test-server-host-network-cacert.pem`
- **Purpose**: CA/trust fixture for single-hostname test-server mode.
- **Important symbols/config**: Self-signed v1 cert, CN `qt-test-server.local`, RSA-1024, `md5WithRSAEncryption`, validity **2019-01-25 to 2049-01-17**.
- **Dependencies**: Same certificate-loading and CA injection path as above.
- **Integration role**: Selected as `certsFilePath` when `QT_TEST_SERVER` is set without `QT_TEST_SERVER_NAME`.
- **Risks**: MD5 + 1024-bit RSA + no v3 CA extension metadata.
- **Study notes**: Complements the wildcard cert by pinning single-name host validation cases.

### `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/certs/server.key`
- **Purpose**: Private key for local SSL mini-server in qnetworkreply tests.
- **Important symbols/config**: RSA private key, 2048-bit, exponent 65537.
- **Dependencies**: Loaded by `QSslSocket::setPrivateKey`.
- **Integration role**: Used directly in `setupSslServer()` (`tst_qnetworkreply.cpp` lines setting `server.pem`/`server.key`).
- **Risks**: Secret material committed to repo (acceptable only as public test fixture).
- **Study notes**: Correctly pairs with `server.pem` (matching modulus hash).

### `sources/desktop/qtbase/tests/auto/network/access/qnetworkreply/certs/server.pem`
- **Purpose**: Local test server certificate used by qnetworkreply SSL server fixture.
- **Important symbols/config**: Self-signed v1, RSA-2048, `sha256WithRSAEncryption`, CN `fluke.troll.no`, validity **2022-07-08 to 2032-07-05**.
- **Dependencies**: Loaded by `QSslSocket::setLocalCertificate`; validated by clients using one of the CA fixture files injected into `QSslConfiguration`.
- **Integration role**: Core TLS identity for in-process SSL test server in `setupSslServer()`.
- **Risks**: No SAN extension (modern hostname checks are SAN-first), v1 profile without explicit key usage/basic constraints; backend policy differences may affect behavior.
- **Study notes**: OpenSSL `-purpose` reports broad CA-capable interpretations with warnings due to missing extensions, so tests should avoid relying on strict real-world PKI semantics.

