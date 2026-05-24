# Research: sources/desktop/qtbase/tests/testserver/common/testdata/ssl/qt-test-server-host-network-cacert.pem

Source group: `group-017447-aa2ab931513d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/testserver/common/testdata/ssl/qt-test-server-cert.pem`

- **Purpose**
  - Test TLS certificate used by Qt test server setup as the default cert (`ssl.sh` copies this when `test_cert` is unset).
  - Also used directly by SSL tests in `tst_qsslsocket.cpp` under `QT_TEST_SERVER` (`httpServerCertChainPath()` returns this file).

- **Important symbols / configuration**
  - PEM X.509 cert, **self-signed** (`subject == issuer`).
  - Subject/CN: `*.test-net.qt.local`
  - Serial: `B6C4C84D870BC04C`
  - Validity: `2018-07-01` to `2048-06-23` (GMT)
  - Key/signature profile: RSA 1024-bit, `md5WithRSAEncryption`, X.509 v1 (no extensions like SAN/basicConstraints shown).
  - SHA-256 fingerprint: `12:28:AE:BD:34:EC:EF:57:15:28:3A:B9:B1:50:55:D3:38:41:E3:37:80:CF:B2:2E:89:E4:25:D2:0B:9F:F4:16`

- **Dependencies**
  - Runtime key dependency: `common/ssl.sh` always pairs cert with `ssl/private/qt-test-server-key.pem`.
  - Consumed by server configs (e.g., Apache/Cyrus) through copied path `/home/qt-test-server/ssl-certs/qt-test-server-cert.pem`.

- **Integration role**
  - Acts as the wildcard host certificate path for dockerized QT test server scenarios where multi-hostname test naming is used (`*.test-net.qt.local`).

- **Risks**
  - Cryptographically weak/legacy for production (`MD5` signature, 1024-bit RSA, self-signed), but expected for deterministic test fixtures.
  - X.509 v1/no SAN can fail with stricter modern TLS name-validation policies outside controlled test logic.

- **Study notes**
  - Cross-check `qt-test-server-key.pem` modulus against this cert to confirm exact keypair match.
  - Review tests gating hostname checks to ensure wildcard CN behavior is intentionally covered.

---

## FILE: `sources/desktop/qtbase/tests/testserver/common/testdata/ssl/qt-test-server-host-network-cacert.pem`

- **Purpose**
  - Alternate test certificate used specifically for host-network docker test topology.
  - Selected by `docker-compose-host-network.yml` via env: `test_cert="qt-test-server-host-network-cacert.pem"`.

- **Important symbols / configuration**
  - PEM X.509 cert, **self-signed** (`subject == issuer`).
  - Subject/CN: `qt-test-server.local` (single-name host cert).
  - Serial: `DEBAE51CD8791F28`
  - Validity: `2019-01-25` to `2049-01-17` (GMT)
  - Key/signature profile: RSA 1024-bit, `md5WithRSAEncryption`, X.509 v1.
  - SHA-256 fingerprint: `43:1B:C0:7F:8F:F9:6B:D4:E7:AE:E1:1D:D1:0A:1A:36:BC:CE:EB:1B:B3:B3:57:51:F2:5C:AC:1D:AF:25:10:7F`
  - Public key modulus matches the wildcard cert above (same RSA keypair material, different cert identity metadata/signature).

- **Dependencies**
  - Used through `common/ssl.sh` cert-copy indirection into `/home/qt-test-server/ssl-certs/qt-test-server-cert.pem`.
  - Referenced by `tst_qnetworkreply.cpp` as `certsFilePath` when `QT_TEST_SERVER` is enabled without `QT_TEST_SERVER_NAME`.

- **Integration role**
  - Provides fixed-hostname certificate identity for setups not using per-service wildcard hostnames, aligning with `qt-test-server.local` expectations in network reply tests.

- **Risks**
  - Filename includes `cacert`, but cert is self-signed v1 with no explicit CA extensions; naming can confuse trust-role assumptions.
  - Same legacy crypto constraints as above (MD5/1024-bit RSA/self-signed), suitable only for isolated test infrastructure.

- **Study notes**
  - Map where this file is loaded into client trust stores (not just server cert path) to confirm intended “CA vs leaf” semantics.
  - Compare behavior under stricter TLS backends where CN-only validation may be rejected.

