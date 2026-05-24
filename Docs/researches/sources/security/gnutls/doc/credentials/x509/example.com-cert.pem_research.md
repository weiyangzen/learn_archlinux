# Research: sources/security/gnutls/doc/credentials/x509/example.com-cert.pem

Source group: `group-026531-a627eaa35756`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/doc/credentials/x509/Makefile.am`
- **Purpose:** Automake distribution manifest for X.509 test credential artifacts.
- **Important symbols/config:** `EXTRA_DIST` enumerates CA, server, client, and algorithm-variant PEM files (RSA/DSA/ECC/EdDSA/GOST/RSA-PSS, plus `example.com` pair).
- **Dependencies/integration role:** Feeds `make dist` so docs/tests ship with deterministic credential inputs.
- **Risks/study notes:** Missing entries here can silently break downstream test/doc packaging; list contains private keys, so this directory is clearly test-fixture material.

### FILE: `sources/security/gnutls/doc/credentials/x509/ca-key.pem`
- **Purpose:** Test CA private key material used to sign fixture certificates.
- **Important symbols/config:** RSA private key, public exponent `65537`, includes full CRT params and key ID.
- **Dependencies/integration role:** Pairs with `ca.pem`; all issued cert fixtures chain to this CA.
- **Risks/study notes:** Contains full private key in-repo; only acceptable for non-production test CA. Good anchor for chain-validation and trust-store tests.

### FILE: `sources/security/gnutls/doc/credentials/x509/ca.pem`
- **Purpose:** Self-signed test CA certificate.
- **Important symbols/config:** Subject/CN `GnuTLS Test CA`, long validity window, `BasicConstraints CA:TRUE`, key usage suitable for cert signing.
- **Dependencies/integration role:** Trust root for server/client cert fixtures in this folder.
- **Risks/study notes:** Static validity and deterministic keying are ideal for reproducible tests but unsafe outside fixture scope.

### FILE: `sources/security/gnutls/doc/credentials/x509/cert-dsa.pem`
- **Purpose:** DSA server certificate fixture.
- **Important symbols/config:** Subject indicates DSA-1024 server cert; includes SAN `localhost`.
- **Dependencies/integration role:** Chains to `ca.pem`; used to exercise DSA certificate parsing/handshake/verification paths.
- **Risks/study notes:** DSA-1024 is legacy/weak by modern standards; useful for compatibility regression coverage.

### FILE: `sources/security/gnutls/doc/credentials/x509/cert-ecc-sign.pem`
- **Purpose:** ECC certificate focused on signing use cases.
- **Important symbols/config:** EC key, subject `Signing cert`, long validity.
- **Dependencies/integration role:** CA-signed fixture for ECDSA signature verification logic, likely non-hostname-centric flows.
- **Risks/study notes:** Minimal identity fields (no obvious DNS SAN) makes it useful for “signature-only cert” behavior tests.

### FILE: `sources/security/gnutls/doc/credentials/x509/cert-ecc.pem`
- **Purpose:** ECC server certificate fixture.
- **Important symbols/config:** ECDSA P-256 style cert; SAN `localhost`; long validity.
- **Dependencies/integration role:** CA-signed server cert paired with `key-ecc.pem`.
- **Risks/study notes:** Good baseline for modern ECDSA chain/hostname verification tests.

### FILE: `sources/security/gnutls/doc/credentials/x509/cert-ed25519.pem`
- **Purpose:** Ed25519 server certificate fixture.
- **Important symbols/config:** EdDSA (Ed25519) public key; includes SAN `localhost` and loopback IP.
- **Dependencies/integration role:** CA-signed cert for Ed25519 parsing and TLS auth path tests.
- **Risks/study notes:** Subject is empty/minimal; useful to test behavior when identity is carried mainly by SAN.

### FILE: `sources/security/gnutls/doc/credentials/x509/cert-ed448.pem`
- **Purpose:** Ed448 server certificate fixture.
- **Important symbols/config:** EdDSA (Ed448) public key, long validity, SAN `localhost`.
- **Dependencies/integration role:** Exercises Ed448 support in certificate and handshake validation logic.
- **Risks/study notes:** High-security algorithm path is niche; valuable for algorithm-negotiation and parser coverage.

### FILE: `sources/security/gnutls/doc/credentials/x509/cert-gost01.pem`
- **Purpose:** GOST 2001 server certificate fixture.
- **Important symbols/config:** Subject explicitly marks GOST 2001; includes SAN `localhost`.
- **Dependencies/integration role:** CA-signed input for regional algorithm support (GOST R 34.10-2001) and signature verification paths.
- **Risks/study notes:** GOST support is environment-dependent; tests may be backend/build-option sensitive.

### FILE: `sources/security/gnutls/doc/credentials/x509/cert-gost12.pem`
- **Purpose:** GOST 2012 server certificate fixture.
- **Important symbols/config:** Subject marks GOST 2012; uses newer GOST profile and SAN `localhost`.
- **Dependencies/integration role:** Complements GOST 2001 fixtures to verify multi-generation GOST handling.
- **Risks/study notes:** Same portability caveat as other GOST fixtures; useful for algorithm OID handling regressions.

### FILE: `sources/security/gnutls/doc/credentials/x509/cert-rsa-pss.pem`
- **Purpose:** RSA-PSS server certificate fixture.
- **Important symbols/config:** RSA-PSS key type, SAN `localhost`, long validity.
- **Dependencies/integration role:** CA-signed cert for RSASSA-PSS certificate/key algorithm support tests.
- **Risks/study notes:** Distinct from classic RSA PKCS#1 v1.5 paths; important for signature algorithm negotiation coverage.

### FILE: `sources/security/gnutls/doc/credentials/x509/cert-rsa.pem`
- **Purpose:** Classic RSA server certificate fixture.
- **Important symbols/config:** Subject `GnuTLS Test Server (RSA certificate)`, SAN `localhost`.
- **Dependencies/integration role:** CA-signed primary RSA baseline for server-auth tests.
- **Risks/study notes:** Large/static key material indicates deterministic fixtures; check alongside `key-rsa.pem` for pair consistency.

### FILE: `sources/security/gnutls/doc/credentials/x509/clicert-dsa.pem`
- **Purpose:** DSA client certificate fixture.
- **Important symbols/config:** Subject indicates client cert; includes email SAN.
- **Dependencies/integration role:** CA-signed for mutual-TLS client-auth scenarios using DSA credentials.
- **Risks/study notes:** Legacy DSA path coverage only; modern deployments rarely use it.

### FILE: `sources/security/gnutls/doc/credentials/x509/clicert-ecdsa.pem`
- **Purpose:** ECDSA client certificate fixture.
- **Important symbols/config:** EC client cert, CN `Client no3`, email SAN.
- **Dependencies/integration role:** Used in mTLS client-auth tests with `clikey-ecdsa.pem`.
- **Risks/study notes:** Good modern client-auth baseline; identity is largely SAN/CN-based.

### FILE: `sources/security/gnutls/doc/credentials/x509/clicert-ed25519.pem`
- **Purpose:** Ed25519 client certificate fixture.
- **Important symbols/config:** CN `ed25519 client`; Ed25519 public key.
- **Dependencies/integration role:** CA-signed mTLS client fixture paired with `clikey-ed25519.pem`.
- **Risks/study notes:** Useful for EdDSA client-auth path and signature compatibility testing.

### FILE: `sources/security/gnutls/doc/credentials/x509/clicert-ed448.pem`
- **Purpose:** Ed448 client certificate fixture.
- **Important symbols/config:** Uses Ed448 key; subject text still says `ed25519 client`.
- **Dependencies/integration role:** Paired with `clikey-ed448.pem` to test Ed448 client-auth behavior.
- **Risks/study notes:** Subject/key-algorithm naming mismatch is likely intentional for robustness tests (don’t trust CN labels for algorithm identity).

### FILE: `sources/security/gnutls/doc/credentials/x509/clicert-gost01.pem`
- **Purpose:** GOST 2001 client certificate fixture.
- **Important symbols/config:** Client CN (`Client no4`), email SAN.
- **Dependencies/integration role:** mTLS client-auth coverage for GOST 2001 ecosystems.
- **Risks/study notes:** Backend support for GOST may vary; good for optional-feature test matrices.

### FILE: `sources/security/gnutls/doc/credentials/x509/clicert-gost12.pem`
- **Purpose:** GOST 2012 client certificate fixture.
- **Important symbols/config:** Client CN (`Client no5`), modern GOST 2012 key profile.
- **Dependencies/integration role:** Pairs with `clikey-gost12.pem` for mTLS client algorithm coverage.
- **Risks/study notes:** Same support variability as other GOST fixtures; validates newer OID/curve handling.

### FILE: `sources/security/gnutls/doc/credentials/x509/clicert-rsa-pss.pem`
- **Purpose:** RSA-PSS client certificate fixture.
- **Important symbols/config:** Client CN `client`, RSA-PSS key algorithm.
- **Dependencies/integration role:** mTLS test input for RSASSA-PSS client-auth path.
- **Risks/study notes:** Distinguishes PSS from classic RSA client cert handling.

### FILE: `sources/security/gnutls/doc/credentials/x509/clicert.pem`
- **Purpose:** Primary RSA client certificate fixture.
- **Important symbols/config:** Subject `GnuTLS client certificate 1`, includes email SAN.
- **Dependencies/integration role:** Common baseline for mTLS tests with `clikey.pem`.
- **Risks/study notes:** Long-lived fixture dates and embedded deterministic key pair are test-only patterns.

### FILE: `sources/security/gnutls/doc/credentials/x509/clikey-dsa.pem`
- **Purpose:** DSA client private key fixture.
- **Important symbols/config:** Full DSA private key (`p/q/g` parameters plus private/public components).
- **Dependencies/integration role:** Matches `clicert-dsa.pem`.
- **Risks/study notes:** Private key in repo is intentional for tests; DSA legacy constraints should be expected.

### FILE: `sources/security/gnutls/doc/credentials/x509/clikey-ecdsa.pem`
- **Purpose:** ECDSA client private key fixture.
- **Important symbols/config:** Curve `SECP256R1`, includes key ID and EC private scalar.
- **Dependencies/integration role:** Matches `clicert-ecdsa.pem`; used for client cert-signing operations in tests.
- **Risks/study notes:** Good reference for EC key format parsing (`EC PRIVATE KEY`).

### FILE: `sources/security/gnutls/doc/credentials/x509/clikey-ed25519.pem`
- **Purpose:** Ed25519 client private key fixture.
- **Important symbols/config:** Ed25519 seed/private key plus public key hash IDs/PIN.
- **Dependencies/integration role:** Pairs with `clicert-ed25519.pem`.
- **Risks/study notes:** Useful for testing modern PKCS#8 private-key import and key-pin derivation consistency.

### FILE: `sources/security/gnutls/doc/credentials/x509/clikey-ed448.pem`
- **Purpose:** Ed448 client private key fixture.
- **Important symbols/config:** Ed448 private key data, public key fingerprint/PIN.
- **Dependencies/integration role:** Matches `clicert-ed448.pem`.
- **Risks/study notes:** Higher-bit EdDSA path; good for edge-case support and serialization tests.

### FILE: `sources/security/gnutls/doc/credentials/x509/clikey-gost01.pem`
- **Purpose:** GOST 2001 client private key fixture.
- **Important symbols/config:** Curve `CryptoPro-C`, digest `GOSTR341194`, includes public key IDs.
- **Dependencies/integration role:** Pairs with `clicert-gost01.pem`.
- **Risks/study notes:** Format/OID specifics are useful for parser compatibility tests across crypto backends.

### FILE: `sources/security/gnutls/doc/credentials/x509/clikey-gost12.pem`
- **Purpose:** GOST 2012-512 client private key fixture.
- **Important symbols/config:** Curve `TC26-512-A`, digest `STREEBOG-512`, 512-bit profile.
- **Dependencies/integration role:** Pairs with `clicert-gost12.pem`.
- **Risks/study notes:** Valuable for testing larger GOST key handling and fingerprint generation.

### FILE: `sources/security/gnutls/doc/credentials/x509/clikey-rsa-pss.pem`
- **Purpose:** RSA-PSS client private key fixture.
- **Important symbols/config:** Full RSA CRT parameters plus explicit validation params (`Hash: SHA384`, seed).
- **Dependencies/integration role:** Corresponds to `clicert-rsa-pss.pem`.
- **Risks/study notes:** Good stress input for RSA-PSS key parsing, PSS parameter handling, and deterministic fingerprint checks.

### FILE: `sources/security/gnutls/doc/credentials/x509/clikey.pem`
- **Purpose:** Primary RSA client private key fixture.
- **Important symbols/config:** 3072-bit RSA private key with CRT parameters and public key PIN/IDs.
- **Dependencies/integration role:** Matches `clicert.pem` for standard mTLS client-auth tests.
- **Risks/study notes:** Private key exposure is intentional test-fixture design; never reuse externally.

### FILE: `sources/security/gnutls/doc/credentials/x509/example.com-cert.pem`
- **Purpose:** Hostname-focused ECDSA server certificate fixture.
- **Important symbols/config:** SAN contains `example.com` and `server.example.com`; EC key.
- **Dependencies/integration role:** Pairs with `example.com-key.pem`; used for hostname/SAN verification behavior.
- **Risks/study notes:** Strong for DNS name-matching tests beyond localhost fixtures.

### FILE: `sources/security/gnutls/doc/credentials/x509/example.com-key.pem`
- **Purpose:** ECDSA private key for `example.com` server cert fixture.
- **Important symbols/config:** `SECP256R1` EC private key with matching public point and PIN/IDs.
- **Dependencies/integration role:** Key pair for `example.com-cert.pem`.
- **Risks/study notes:** Enables full end-to-end hostname TLS fixture testing.

### FILE: `sources/security/gnutls/doc/credentials/x509/key-dsa.pem`
- **Purpose:** DSA server private key fixture.
- **Important symbols/config:** Labeled `Key Security Level: Weak`; full DSA params present.
- **Dependencies/integration role:** Matches `cert-dsa.pem`.
- **Risks/study notes:** Explicitly weak/legacy; appropriate for negative-policy or legacy-acceptance tests.

### FILE: `sources/security/gnutls/doc/credentials/x509/key-ecc.pem`
- **Purpose:** ECC server private key fixture.
- **Important symbols/config:** `SECP256R1` key; includes public key ID/random art.
- **Dependencies/integration role:** Matches `cert-ecc.pem` and likely shared public key with signing variant tests.
- **Risks/study notes:** Good baseline for EC key import and key/cert correspondence checks.

### FILE: `sources/security/gnutls/doc/credentials/x509/key-ed25519.pem`
- **Purpose:** Ed25519 server private key fixture.
- **Important symbols/config:** Ed25519 private key plus public key pin and SHA IDs.
- **Dependencies/integration role:** Matches `cert-ed25519.pem`.
- **Risks/study notes:** Useful for key pinning/fingerprint reproducibility in EdDSA paths.

### FILE: `sources/security/gnutls/doc/credentials/x509/key-ed448.pem`
- **Purpose:** Ed448 server private key fixture.
- **Important symbols/config:** Ed448 private key and associated public key fingerprints.
- **Dependencies/integration role:** Matches `cert-ed448.pem`.
- **Risks/study notes:** Covers less-common Ed448 key handling and PKCS#8 import behavior.

### FILE: `sources/security/gnutls/doc/credentials/x509/key-gost01.pem`
- **Purpose:** GOST server private key fixture (2001 profile).
- **Important symbols/config:** Curve `CryptoPro-A`, digest `GOSTR341194`.
- **Dependencies/integration role:** Matches `cert-gost01.pem`.
- **Risks/study notes:** Algorithm/curve identifiers are key interoperability test points.

### FILE: `sources/security/gnutls/doc/credentials/x509/key-gost12.pem`
- **Purpose:** GOST server private key fixture (2012-512 profile).
- **Important symbols/config:** Curve `TC26-512-A`, digest `STREEBOG-512`, high-bit key.
- **Dependencies/integration role:** Matches `cert-gost12.pem`.
- **Risks/study notes:** Good fixture for large-key and modern GOST stack coverage.

### FILE: `sources/security/gnutls/doc/credentials/x509/key-rsa-pss.pem`
- **Purpose:** RSA-PSS server private key fixture.
- **Important symbols/config:** Full RSA CRT params, validation parameters (`SHA384` seed), explicit PSS labeling.
- **Dependencies/integration role:** Matches `cert-rsa-pss.pem`.
- **Risks/study notes:** Important for testing PSS-specific key parsing vs classic RSA key handling.

### FILE: `sources/security/gnutls/doc/credentials/x509/key-rsa.pem`
- **Purpose:** Classic RSA server private key fixture.
- **Important symbols/config:** RSA private key with full CRT parameters and public key ID.
- **Dependencies/integration role:** Matches `cert-rsa.pem`; baseline TLS server key in many tests.
- **Risks/study notes:** Contains complete private material; expected in fixture repo but must remain isolated from production paths.

