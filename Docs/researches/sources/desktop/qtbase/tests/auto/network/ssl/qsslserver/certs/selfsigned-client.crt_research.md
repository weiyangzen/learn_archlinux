# Research: sources/desktop/qtbase/tests/auto/network/ssl/qsslserver/certs/selfsigned-client.crt

Source group: `group-016407-2de6ab8ff9c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslserver/certs/selfsigned-client.crt`
- **Purpose**: Test client certificate for `qsslserver` SSL/TLS auto-tests, used in scenarios that require presenting a client cert (likely mTLS paths).
- **Important symbols/config**:
  - PEM X.509 certificate (`-----BEGIN CERTIFICATE-----`).
  - Self-signed pattern: subject and issuer both `CN=Qt`.
  - Long fixed validity window visible in encoded timestamps (starts **2024-10-16**, expires **2050-01-01**), reducing test flakiness from expiration.
- **Dependencies**:
  - Consumed by Qt Network SSL test code (`QSsl*` APIs) and backend crypto provider (OpenSSL or platform TLS backend).
  - Pairs with `selfsigned-client.key`.
- **Integration role**:
  - Provides deterministic client identity material for certificate loading/handshake verification paths in tests.
- **Risks**:
  - Self-signed cert is not production-trustable; only valid for test trust stores.
  - If tests accidentally trust arbitrary self-signed certs, security checks may be weakened.
- **Study notes**:
  - Check where this filename is referenced in test sources to confirm exact handshake expectations (client-auth required vs optional).

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslserver/certs/selfsigned-client.key`
- **Purpose**: Private key matching `selfsigned-client.crt`, enabling client-side proof-of-possession during TLS handshake.
- **Important symbols/config**:
  - PEM PKCS#8 private key (`-----BEGIN PRIVATE KEY-----`).
  - Asymmetric key material corresponds to RSA cert public key.
- **Dependencies**:
  - Loaded alongside the client cert by Qt SSL test setup.
- **Integration role**:
  - Required for positive mTLS test cases; without it, client-cert auth should fail (useful for negative tests too).
- **Risks**:
  - Private key is committed in plaintext PEM; acceptable for fixtures but must stay isolated to tests.
  - Reuse outside test scope would be a security issue.
- **Study notes**:
  - Verify tests assert failure modes when key/cert mismatch or key is missing.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslserver/certs/selfsigned-server.crt`
- **Purpose**: Test server certificate for `qsslserver` TLS endpoints in auto-tests.
- **Important symbols/config**:
  - PEM X.509 certificate, self-signed with `CN=Qt`.
  - Fixed long validity (encoded dates indicate **2024-10-16** to **2050-01-01**).
- **Dependencies**:
  - Used by server-side SSL config in Qt test harness.
  - Pairs with `selfsigned-server.key`.
- **Integration role**:
  - Supplies deterministic server identity for handshake, peer verification, and trust-chain behavior tests.
- **Risks**:
  - Self-signed chain only meaningful when explicitly trusted in test context.
  - CN-only identity may not exercise SAN-specific hostname verification behavior unless tests override verification mode.
- **Study notes**:
  - Confirm whether hostname checks are intentionally disabled/bypassed in these tests or covered elsewhere.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslserver/certs/selfsigned-server.key`
- **Purpose**: Private key matching `selfsigned-server.crt`, used by test TLS server for key exchange/signing operations.
- **Important symbols/config**:
  - PEM PKCS#8 private key.
  - Static fixture key for reproducible test behavior.
- **Dependencies**:
  - Loaded into `QSslConfiguration`/server socket setup in test code.
- **Integration role**:
  - Enables server certificate presentation and authenticated TLS handshake during `qsslserver` tests.
- **Risks**:
  - Plaintext test key in repo is expected but must never be promoted to runtime artifacts.
  - If test isolation is weak, these fixtures could be mistakenly used in non-test builds.
- **Study notes**:
  - Track file-path consumers to ensure fixture loading is test-only and not reachable from production packaging.

