# Research: sources/virtualization-containers/moby/integration-cli/fixtures/https/client-rogue-cert.pem

Source group: `group-032704-121134c6a714`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/integration-cli/fixtures/https/ca-rogue.pem](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/integration-cli/fixtures/https/ca-rogue.pem)
- Purpose: Rogue test CA certificate for negative TLS trust tests.
- Important symbols/configuration: Self-signed (`Issuer == Subject`), `O=Evil Inc`, `Basic Constraints: CA:TRUE` (critical), RSA-2048, SHA256, validity `2022-05-12` to `2032-05-11`.
- Dependencies: Signs `*-rogue-cert.pem` leaf certs; only meaningful if this CA is (incorrectly) trusted.
- Integration role: Used to verify Moby HTTPS/mTLS paths reject cert chains from untrusted CAs.
- Risks: If accidentally added to trust roots, tests can mask trust-store misconfiguration.
- Study notes: SKI/AKI are identical, confirming it is a root CA fixture.

### [sources/virtualization-containers/moby/integration-cli/fixtures/https/ca.pem](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/integration-cli/fixtures/https/ca.pem)
- Purpose: Primary trusted CA for positive-path integration tests.
- Important symbols/configuration: Self-signed Moby CI identity (`O=Moby-project`, `CN=moby-ci`), `CA:TRUE`, RSA-2048/SHA256, validity `2021-05-17` to `2031-05-17`.
- Dependencies: Trust anchor for `client-cert.pem` and `server-cert.pem`.
- Integration role: Enables controlled TLS chain validation in fixtures without external PKI.
- Risks: Expiry in 2031 can cause future deterministic test failures.
- Study notes: AKI points to same keyid as SKI, consistent with root CA behavior.

### [sources/virtualization-containers/moby/integration-cli/fixtures/https/client-cert.pem](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/integration-cli/fixtures/https/client-cert.pem)
- Purpose: Valid client certificate for mTLS client-auth tests.
- Important symbols/configuration: Leaf cert (`CA:FALSE`), signed by `ca.pem`, EKU `TLS Web Client Authentication`, SAN includes `localhost`, `127.0.0.1`, `::1`, and wildcard DNS.
- Dependencies: Pairs with `client-key.pem`; validated against `ca.pem`.
- Integration role: Exercises successful client certificate presentation/verification.
- Risks: Broad SAN (`DNS:*`) is intentionally permissive for tests, not production-safe.
- Study notes: Serial is `3`; AKI matches Moby CA keyid.

### [sources/virtualization-containers/moby/integration-cli/fixtures/https/client-key.pem](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/integration-cli/fixtures/https/client-key.pem)
- Purpose: Private key for `client-cert.pem`.
- Important symbols/configuration: RSA private key in PKCS#1 (`BEGIN RSA PRIVATE KEY`), appears to match client cert public modulus.
- Dependencies: Must be loaded with `client-cert.pem` for client-side TLS auth.
- Integration role: Enables complete mTLS client credential fixture.
- Risks: Sensitive material is committed (acceptable for test fixtures, unsafe pattern outside test data).
- Study notes: Key format differs from rogue keys (PKCS#1 vs PKCS#8), useful for parser coverage.

### [sources/virtualization-containers/moby/integration-cli/fixtures/https/client-rogue-cert.pem](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/integration-cli/fixtures/https/client-rogue-cert.pem)
- Purpose: Invalid client cert chain fixture (signed by rogue CA).
- Important symbols/configuration: Leaf cert, EKU `TLS Web Client Authentication`, SAN mirrors valid client cert style, issuer is Evil Inc CA.
- Dependencies: Pairs with `client-rogue-key.pem`; chains to `ca-rogue.pem`.
- Integration role: Negative tests for rejecting untrusted client identities.
- Risks: Subject/SAN look plausible; helps catch trust-anchor-only validation bugs.
- Study notes: Authority Key Identifier points to rogue CA SKI (`51:EF:...`).

### [sources/virtualization-containers/moby/integration-cli/fixtures/https/client-rogue-key.pem](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/integration-cli/fixtures/https/client-rogue-key.pem)
- Purpose: Private key for rogue client cert.
- Important symbols/configuration: RSA private key in PKCS#8 (`BEGIN PRIVATE KEY`).
- Dependencies: Used with `client-rogue-cert.pem`.
- Integration role: Completes negative mTLS client-auth test fixture.
- Risks: Same key-material exposure caveat as other fixture keys.
- Study notes: Format variation (PKCS#8) can validate loader compatibility across key encodings.

### [sources/virtualization-containers/moby/integration-cli/fixtures/https/server-cert.pem](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/integration-cli/fixtures/https/server-cert.pem)
- Purpose: Valid HTTPS server certificate fixture.
- Important symbols/configuration: Leaf cert signed by `ca.pem`, EKU `TLS Web Server Authentication`, SAN includes `localhost`, loopback IPs, and wildcard DNS.
- Dependencies: Pairs with `server-key.pem`; clients must trust `ca.pem`.
- Integration role: Positive-path server identity verification for HTTPS integration tests.
- Risks: Wildcard SAN is test-friendly but not least-privilege.
- Study notes: Serial is `2`; AKI maps to Moby CA.

### [sources/virtualization-containers/moby/integration-cli/fixtures/https/server-key.pem](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/integration-cli/fixtures/https/server-key.pem)
- Purpose: Private key for `server-cert.pem`.
- Important symbols/configuration: RSA PKCS#1 key; public component aligns with server cert modulus.
- Dependencies: Required with `server-cert.pem` for TLS server startup.
- Integration role: Enables local HTTPS endpoint fixture used by integration-cli tests.
- Risks: Committed private key is acceptable only in isolated test fixtures.
- Study notes: Useful to test legacy PKCS#1 key handling paths.

### [sources/virtualization-containers/moby/integration-cli/fixtures/https/server-rogue-cert.pem](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/integration-cli/fixtures/https/server-rogue-cert.pem)
- Purpose: Untrusted server cert for negative TLS server-auth tests.
- Important symbols/configuration: Leaf cert with EKU `TLS Web Server Authentication`, SAN includes localhost/loopback/wildcard, issuer is Evil Inc CA.
- Dependencies: Pairs with `server-rogue-key.pem`; chains to `ca-rogue.pem`.
- Integration role: Validates client-side rejection of server chains not anchored in `ca.pem`.
- Risks: If tests accidentally trust rogue CA, this path may false-pass.
- Study notes: Shape intentionally mirrors valid server cert to isolate trust-anchor behavior.

### [sources/virtualization-containers/moby/integration-cli/fixtures/https/server-rogue-key.pem](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/integration-cli/fixtures/https/server-rogue-key.pem)
- Purpose: Private key for rogue server cert.
- Important symbols/configuration: RSA private key in PKCS#8.
- Dependencies: Used with `server-rogue-cert.pem`.
- Integration role: Completes rogue HTTPS server fixture for trust-failure scenarios.
- Risks: Same test-key exposure caveat; keep isolated from non-test packaging.
- Study notes: Along with `client-rogue-key.pem`, broadens coverage for PKCS#8 key parsing in fixtures.

