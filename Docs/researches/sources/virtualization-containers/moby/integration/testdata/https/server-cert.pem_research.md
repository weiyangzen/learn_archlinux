# Research: sources/virtualization-containers/moby/integration/testdata/https/server-cert.pem

Source group: `group-032759-93db2442f6df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/testdata/https/ca.pem`
- **Purpose:** Test root CA certificate fixture for HTTPS/mTLS integration tests in Moby.
- **Important symbols/config:** Self-signed X.509 v3 cert (`Issuer == Subject`), RSA 2048, `sha256WithRSAEncryption`, `Basic Constraints: CA:TRUE` (critical), validity `2021-05-17` to `2031-05-17`.
- **Dependencies:** Consumed by TLS/X.509 validation logic (likely Go `crypto/tls`/`crypto/x509` and/or OpenSSL tooling in test workflows).
- **Integration role:** Trust anchor used to verify `server-cert.pem` and `client-cert.pem` signatures (both signed by this CA key ID).
- **Risks:** Long-lived static test CA; safe only in isolated test scope. If accidentally used outside tests, trust model is weak (publicly known fixture material).
- **Study notes:** Authority/Subject Key Identifier match confirms it is the signing root for this fixture set.

### `sources/virtualization-containers/moby/integration/testdata/https/client-cert.pem`
- **Purpose:** Client certificate fixture for mutual TLS authentication tests.
- **Important symbols/config:** RSA 2048 cert, serial `0x3`, subject CN `client`, `Extended Key Usage: TLS Web Client Authentication`, SAN includes `DNS:*`, `DNS:localhost`, `127.0.0.1`, `::1`, `CA:FALSE`.
- **Dependencies:** Requires corresponding private key in `client-key.pem`; chain validation depends on `ca.pem`.
- **Integration role:** Presented by test client to authenticate to test server during mTLS scenarios.
- **Risks:** Broad SAN (`DNS:*`) is intentionally permissive for tests but not production-safe; long validity window can mask expiry-path bugs unless separate expiry tests exist.
- **Study notes:** Authority Key Identifier matches CA Subject Key Identifier, confirming certificate was issued by `ca.pem`.

### `sources/virtualization-containers/moby/integration/testdata/https/client-key.pem`
- **Purpose:** Private key paired with `client-cert.pem` for client-side TLS identity in tests.
- **Important symbols/config:** PEM-encoded PKCS#1 RSA private key (2048-bit pair inferred from cert modulus), unencrypted.
- **Dependencies:** Used directly by TLS client config loading keypair (`client-cert.pem` + this key).
- **Integration role:** Enables cryptographic proof-of-possession for the client cert in mTLS handshakes.
- **Risks:** Plaintext private key in repository; acceptable only as non-secret fixture. Must never be reused in any non-test environment.
- **Study notes:** Public key in `client-cert.pem` should match this private key modulus/fingerprint (critical consistency check for fixture integrity).

### `sources/virtualization-containers/moby/integration/testdata/https/server-cert.pem`
- **Purpose:** Server certificate fixture for HTTPS endpoint identity in integration tests.
- **Important symbols/config:** RSA 2048 cert, serial `0x2`, subject CN `server`, `Extended Key Usage: TLS Web Server Authentication`, SAN includes `DNS:*`, `DNS:localhost`, `127.0.0.1`, `::1`, `CA:FALSE`.
- **Dependencies:** Requires `server-key.pem` and CA trust via `ca.pem`.
- **Integration role:** Presented by test HTTPS server; clients in tests validate it against the fixture CA.
- **Risks:** Wildcard SAN and long-lived cert reduce realism; can under-test strict hostname validation patterns unless additional negative tests exist.
- **Study notes:** AKI links to CA SKI, confirming issuance chain to `ca.pem`.

### `sources/virtualization-containers/moby/integration/testdata/https/server-key.pem`
- **Purpose:** Private key paired with `server-cert.pem` for server-side TLS in integration fixtures.
- **Important symbols/config:** PEM PKCS#1 RSA private key, unencrypted.
- **Dependencies:** Loaded with `server-cert.pem` by test server TLS config.
- **Integration role:** Enables server certificate usage during handshake and encrypted session setup.
- **Risks:** Repository-stored unencrypted key is acceptable for test data only; accidental operational reuse would be a security failure.
- **Study notes:** Keypair consistency with `server-cert.pem` is foundational; mismatch would fail handshake at startup or during cert/key loading.

