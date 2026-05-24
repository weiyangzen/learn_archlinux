# Research: sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/qt-test-server-cacert.pem

Source group: `group-016409-3731b8072499`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/127-0-0-1-as-CN.crt`
- **Purpose:** Test cert where loopback IP is encoded as subject CN (`127.0.0.1`), useful for hostname/IP matching behavior.
- **Important symbols/config:** PEM X.509, short validity window (looks intentionally test-scoped), self-issued style.
- **Dependencies/integration:** Consumed by `qsslsocket` auto tests that exercise CN/SAN verification edge cases.
- **Risks/study notes:** CN-only identity handling differs across TLS stacks; this fixture helps catch regressions when SAN-only rules are enforced.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/aspiriniks.ca.crt`
- **Purpose:** Legacy Trolltech-era certificate fixture (`aspiriniks.troll.no`) for parsing/compatibility tests.
- **Important symbols/config:** PEM X.509; old metadata style and dates are useful for backward-compat validation.
- **Dependencies/integration:** Standalone cert fixture likely loaded directly in certificate parsing/validation test cases.
- **Risks/study notes:** Very old cryptographic profile by modern standards; should remain test-only.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/bogus-ca.crt`
- **Purpose:** Fake CA root for the “bogus” test trust hierarchy.
- **Important symbols/config:** CA-marked cert (`Bogus CA`), long validity, RSA-based.
- **Dependencies/integration:** Signs `bogus-client.crt` and `bogus-server.crt`; paired with `bogus-ca.key`.
- **Risks/study notes:** Embedded private CA material is acceptable only in test fixtures; never trust outside tests.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/bogus-ca.key`
- **Purpose:** Private key for `bogus-ca.crt`.
- **Important symbols/config:** PEM RSA private key.
- **Dependencies/integration:** Used to generate/sign bogus leaf certs for mutual-auth and trust-chain tests.
- **Risks/study notes:** Sensitive by nature; repository exposure is acceptable only because it is synthetic test PKI.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/bogus-client.crt`
- **Purpose:** Fake client certificate for TLS client-auth scenarios.
- **Important symbols/config:** Subject includes `Bogus Client`; issued by `Bogus CA`.
- **Dependencies/integration:** Paired with `bogus-client.key`, validated against `bogus-ca.crt`.
- **Risks/study notes:** Useful for positive and negative mutual-TLS tests (valid chain vs untrusted CA contexts).

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/bogus-client.key`
- **Purpose:** Private key for `bogus-client.crt`.
- **Important symbols/config:** PEM RSA private key.
- **Dependencies/integration:** Loaded with `bogus-client.crt` in client-auth handshake tests.
- **Risks/study notes:** Must stay confined to test harnesses; accidental runtime use would be insecure.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/bogus-server.crt`
- **Purpose:** Fake server certificate for server-side TLS tests under the bogus CA.
- **Important symbols/config:** Subject `Bogus Server`; signed by `Bogus CA`.
- **Dependencies/integration:** Paired with `bogus-server.key`; trust anchor is `bogus-ca.crt`.
- **Risks/study notes:** Good fixture for validating expected accept/reject behavior with controlled trust stores.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/bogus-server.key`
- **Purpose:** Private key for `bogus-server.crt`.
- **Important symbols/config:** PEM RSA private key.
- **Dependencies/integration:** Server-side key material for local test TLS endpoints.
- **Risks/study notes:** Test-only secret; never reuse in examples/docs for real deployments.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/ca-generate.sh`
- **Purpose:** Script to generate a three-level test PKI (`ca` -> `inter` -> `leaf`).
- **Important symbols/config:** `openssl genrsa` (8192-bit), SHA-512, root validity `10000` days, intermediate/leaf `45` days, cleanup of CSR/SRL files.
- **Dependencies/integration:** Requires `openssl` and the config files `ca.conf`, `inter.conf`, `leaf.conf`; outputs `*.crt`/`*.key`.
- **Risks/study notes:** Expiring short-lived inter/leaf certs can intentionally test date validation but can also cause brittle time-dependent tests if not regenerated.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/ca.conf`
- **Purpose:** OpenSSL config for generating the root CA certificate.
- **Important symbols/config:** `basicConstraints = CA:TRUE`, `keyUsage = cRLSign, keyCertSign`, DN set to fake Qt CA identity.
- **Dependencies/integration:** Read by `ca-generate.sh` during `openssl req -x509`.
- **Risks/study notes:** Minimal extension set; good for controlled tests but not production-grade CA policy config.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/ca.crt`
- **Purpose:** Generated root CA certificate for the fake Qt PKI chain.
- **Important symbols/config:** Very large key/cert profile (matches script’s 8192-bit generation intent), self-signed.
- **Dependencies/integration:** Trust anchor for `inter.crt` and downstream `leaf.crt` tests.
- **Risks/study notes:** Large key size can slow some test operations but is acceptable for deterministic fixture coverage.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/ca.key`
- **Purpose:** Private key for `ca.crt`.
- **Important symbols/config:** PEM RSA private key, very large modulus.
- **Dependencies/integration:** Used by `ca-generate.sh` to sign `inter.crt`.
- **Risks/study notes:** High-sensitivity material, intentionally committed only for repeatable test fixtures.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/fake-login.live.com.key`
- **Purpose:** Private key for a fake `login.live.com` certificate fixture.
- **Important symbols/config:** PEM RSA private key, small/legacy profile.
- **Dependencies/integration:** Pairs with `fake-login.live.com.pem` for hostname/certificate validation tests.
- **Risks/study notes:** Simulates deceptive naming; useful for negative trust and identity checks.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/fake-login.live.com.pem`
- **Purpose:** Fake certificate with `login.live.com` identity for host verification scenarios.
- **Important symbols/config:** Self-issued-looking cert data, legacy-era algorithm/size profile.
- **Dependencies/integration:** Used with `fake-login.live.com.key` and test trust settings.
- **Risks/study notes:** Designed to test rejection paths (untrusted/self-signed/spoof-like identity).

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/fluke.cert`
- **Purpose:** Additional self-signed certificate fixture (`H2 Tester`) likely for protocol/ALPN-related paths.
- **Important symbols/config:** Long-lived self-signed cert with explicit subject fields.
- **Dependencies/integration:** Paired with `fluke.key`; loaded by specific qsslsocket test vectors.
- **Risks/study notes:** Self-signed behavior varies by policy; useful for explicit override/ignore-error tests.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/fluke.key`
- **Purpose:** Private key for `fluke.cert`.
- **Important symbols/config:** PEM private key (PKCS#8 wrapper).
- **Dependencies/integration:** Needed when spinning test endpoints with `fluke.cert`.
- **Risks/study notes:** Treat as test secret; avoid accidental inclusion in non-test artifacts.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/inter.conf`
- **Purpose:** OpenSSL config for generating intermediate CA certificate.
- **Important symbols/config:** `CA:TRUE`, `keyCertSign` usage, distinguished name for “Fake Qt Project Intermediate Certificate”.
- **Dependencies/integration:** Consumed by `ca-generate.sh` during intermediate CSR generation.
- **Risks/study notes:** File has duplicated `[req]` section header style; OpenSSL tolerates this here, but it is easy to mis-edit.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/inter.crt`
- **Purpose:** Intermediate CA cert in fake Qt chain.
- **Important symbols/config:** Signed by `ca.crt`; CA-capable intermediate identity.
- **Dependencies/integration:** Signs `leaf.crt`; chain tests validate path-building/root trust logic.
- **Risks/study notes:** Short validity (script default) helps expiration-path testing but can age out.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/inter.key`
- **Purpose:** Private key for `inter.crt`.
- **Important symbols/config:** PEM RSA private key, large modulus.
- **Dependencies/integration:** Used to sign `leaf.crt` in generated chain.
- **Risks/study notes:** Test-only sensitive material; keep isolated from runtime PKI.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/leaf.conf`
- **Purpose:** OpenSSL config for end-entity leaf cert.
- **Important symbols/config:** `basicConstraints = CA:FALSE`, key usage for TLS leaf (`digitalSignature`, `keyEncipherment`, etc.), CN `networking-tests.qt-project.org`.
- **Dependencies/integration:** Used by `ca-generate.sh` to produce `leaf.crt`.
- **Risks/study notes:** No SAN entries defined here; useful for CN-vs-SAN behavior testing depending on backend policy.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/leaf.crt`
- **Purpose:** Leaf certificate signed by `inter.crt` for full-chain validation tests.
- **Important symbols/config:** End-entity identity `networking-tests.qt-project.org`.
- **Dependencies/integration:** Paired with `leaf.key`; chain expected: `leaf -> inter -> ca`.
- **Risks/study notes:** Expiration-sensitive fixture; failing date windows can produce false negatives if test assumptions drift.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/leaf.key`
- **Purpose:** Private key for `leaf.crt`.
- **Important symbols/config:** PEM RSA private key, large modulus.
- **Dependencies/integration:** Used by TLS server/client fixture setup that presents `leaf.crt`.
- **Risks/study notes:** Pure fixture secret; unsuitable for any real endpoint.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/no_common_name.crt`
- **Purpose:** Certificate intentionally lacking `CN` in subject.
- **Important symbols/config:** Subject has org/OU fields only; includes client-auth EKU-looking extension data.
- **Dependencies/integration:** Used to test identity handling when CN is absent (SAN/other rules).
- **Risks/study notes:** Critical for modern verification semantics where CN fallback is discouraged/disabled.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/no_common_name.key`
- **Purpose:** Private key for `no_common_name.crt`.
- **Important symbols/config:** PEM private key (PKCS#8).
- **Dependencies/integration:** Loaded with no-CN cert for handshake/parsing tests.
- **Risks/study notes:** Helps isolate “missing CN” behavior without changing key algorithm factors.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/qt-test-server-cacert.pem`
- **Purpose:** CA/root cert for Qt test server fixtures.
- **Important symbols/config:** Subject/CN references `qt-test-server.qt-test-net`.
- **Dependencies/integration:** Trust anchor for `qt-test-server-cert.pem` in integration-like network TLS tests.
- **Risks/study notes:** Long-lived test CA reduces churn but can mask expiry-path coverage unless separate expiry fixtures exist.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/qt-test-server-cert.pem`
- **Purpose:** Server certificate for Qt test-net endpoint fixture.
- **Important symbols/config:** Subject CN `*.test-net.qt.local`; appears intended for broad test host matching.
- **Dependencies/integration:** Expected to validate under `qt-test-server-cacert.pem`.
- **Risks/study notes:** Wildcard/CN-focused fixture should be paired with SAN-focused tests to avoid policy blind spots.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/qtiochain.crt`
- **Purpose:** Real-world certificate chain bundle for `www.qt.io` (leaf + intermediate).
- **Important symbols/config:** Multi-cert PEM chain; Cloudflare leaf and intermediate CA material included.
- **Dependencies/integration:** Used for chain parsing/order handling and realistic trust-chain behavior tests.
- **Risks/study notes:** Real certs expire over time; test logic should avoid hardcoding current validity success unless date-frozen.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/selfsigned-client.crt`
- **Purpose:** Self-signed client certificate fixture for mutual-TLS edge cases.
- **Important symbols/config:** Long-notAfter style, subject includes `AusweisApp2`.
- **Dependencies/integration:** Paired with `selfsigned-client.key`; used where client cert is presented but not CA-issued.
- **Risks/study notes:** Useful for expected-failure paths or explicit trust pinning scenarios.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/selfsigned-client.key`
- **Purpose:** Private key for `selfsigned-client.crt`.
- **Important symbols/config:** PEM RSA private key.
- **Dependencies/integration:** Required for client-auth handshake fixture runs.
- **Risks/study notes:** Keep strictly in tests; self-signed client creds are intentionally non-production.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/selfsigned-server.crt`
- **Purpose:** Self-signed server certificate fixture.
- **Important symbols/config:** Similar identity pattern to selfsigned client fixture (`AusweisApp2`).
- **Dependencies/integration:** Paired with `selfsigned-server.key` for server endpoint tests without CA chain.
- **Risks/study notes:** Exercises user-override/ignore-ssl-errors paths and strict rejection behavior.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/selfsigned-server.key`
- **Purpose:** Private key for `selfsigned-server.crt`.
- **Important symbols/config:** PEM RSA private key.
- **Dependencies/integration:** Loaded by test TLS servers using self-signed cert flow.
- **Risks/study notes:** Fixture secret; do not reuse beyond deterministic tests.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/subjectAltNameIP.crt`
- **Purpose:** Certificate explicitly containing IP entries in SAN.
- **Important symbols/config:** SAN extension includes IP addresses; CN is `example.org`.
- **Dependencies/integration:** Used for IP-literal hostname verification tests where SAN IP should be authoritative.
- **Risks/study notes:** Important for backend differences in CN-vs-SAN precedence, especially with literal IP connections.

### `sources/desktop/qtbase/tests/auto/network/ssl/qsslsocket/certs/xn--schufele-2za.crt`
- **Purpose:** IDN/punycode certificate fixture (`xn--...`) for internationalized hostname validation.
- **Important symbols/config:** Encodes an umlaut domain variant in certificate identity fields.
- **Dependencies/integration:** Used in Unicode/IDNA hostname matching tests inside `qsslsocket` suite.
- **Risks/study notes:** IDNA normalization rules can differ by library/version; this fixture helps catch regressions in name canonicalization.

