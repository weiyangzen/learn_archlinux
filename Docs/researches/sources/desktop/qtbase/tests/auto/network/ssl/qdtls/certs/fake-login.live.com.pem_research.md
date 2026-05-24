# Research: sources/desktop/qtbase/tests/auto/network/ssl/qdtls/certs/fake-login.live.com.pem

Source group: `group-016388-db7be98ef2d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/certs/bogus-ca.crt`
- Purpose: Test CA certificate for the `bogus-*` DTLS mutual-auth fixtures.
- Important symbols/config: Self-signed (`CN=Bogus CA`), `CA:TRUE`, SKI/AKI present, RSA-2048, validity `2015-01-30` to `2115-01-06`.
- Dependencies: Loaded via `QSslCertificate::fromPath`; used with `bogus-server.crt` and `bogus-client.crt` chain checks.
- Integration role: Added to server/client CA stores in verification scenarios (`tst_qdtls.cpp` around lines 778, 911, 938).
- Risks: Very long validity and test-only trust anchor can hide real-world PKI expiry behavior.
- Study notes: Core fixture for positive/negative chain-validation toggles.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/certs/bogus-ca.key`
- Purpose: Private key matching `bogus-ca.crt` (fixture generation/reproducibility).
- Important symbols/config: PKCS#1 RSA private key, 2048-bit; modulus matches `bogus-ca.crt`.
- Dependencies: Not directly loaded in `tst_qdtls.cpp`.
- Integration role: Supports offline cert issuance/regeneration for `bogus-client/server` certs.
- Risks: Private key committed in repo; acceptable for test fixtures but must never be reused outside tests.
- Study notes: Presence indicates fully reproducible local CA chain material.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/certs/bogus-client.crt`
- Purpose: Client-auth certificate fixture.
- Important symbols/config: Issued by `Bogus CA`, `CA:FALSE`, Netscape Cert Type `SSL Client`, RSA-2048, validity to 2115.
- Dependencies: Paired with `bogus-client.key`; optional chain extension with `bogus-ca.crt`.
- Integration role: Used in `verifyClientCertificate_data()` for expected success under `VerifyPeer` when trust is configured (around lines 897, 911).
- Risks: Uses legacy Netscape Cert Type extension; backend interpretation differences are possible.
- Study notes: Represents “correct usage” client cert in matrix tests.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/certs/bogus-client.key`
- Purpose: Private key for `bogus-client.crt`.
- Important symbols/config: PKCS#1 RSA-2048; modulus matches `bogus-client.crt`.
- Dependencies: Parsed as `QSslKey(..., QSsl::Rsa, QSsl::Pem, QSsl::PrivateKey)`.
- Integration role: Loaded for client-side local cert chain in client-certificate verification tests (around lines 900-903).
- Risks: Committed private key is fine for fixtures but security anti-pattern if copied to production.
- Study notes: Required to produce successful client-auth handshake rows.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/certs/bogus-server.crt`
- Purpose: Server-auth certificate fixture.
- Important symbols/config: Issued by `Bogus CA`, `CA:FALSE`, Netscape Cert Type `SSL Server`, RSA-2048.
- Dependencies: Used with `bogus-server.key`; optionally chained with `bogus-ca.crt`.
- Integration role: Drives server-certificate verification matrix, including name-match and CA-present/absent cases (around lines 775-795).
- Risks: Legacy extension + synthetic CA may not mirror modern EKU-based real cert policies.
- Study notes: Also intentionally reused as “wrong usage” client cert in negative client-auth tests.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/certs/bogus-server.key`
- Purpose: Private key for `bogus-server.crt`.
- Important symbols/config: PKCS#1 RSA-2048; modulus matches `bogus-server.crt`.
- Dependencies: Loaded into server DTLS config with cert chain.
- Integration role: Used in server-certificate tests and in “wrong usage” client-cert case (around lines 782-785, 885-888).
- Risks: Same test-key exposure caveat as other fixture keys.
- Study notes: Supports both positive and negative auth-path coverage.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/certs/fake-login.live.com.key`
- Purpose: Private key for intentionally blacklisted-style server fixture.
- Important symbols/config: PKCS#1 RSA-1024; modulus matches `fake-login.live.com.pem`.
- Dependencies: Parsed by `QSslKey` in blacklist test.
- Integration role: Loaded by `blacklistedCerificate()` before expected `PeerVerificationError`/`CertificateBlacklisted` (around lines 990-1011).
- Risks: 1024-bit key is weak and may be rejected by stricter backend policy before blacklist path is reached.
- Study notes: Fixture targets blacklist behavior, not cryptographic strength.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/certs/fake-login.live.com.pem`
- Purpose: Synthetic “login.live.com” cert used for blacklist/blocked-cert verification.
- Important symbols/config: Self-signed, `CA:TRUE`, very short validity in 2011, RSA-1024.
- Dependencies: Paired with `fake-login.live.com.key`; relies on backend blacklist database/policy.
- Integration role: `blacklistedCerificate()` expects handshake failure with `QSslError::CertificateBlacklisted` (around lines 985-1011).
- Risks: Expired cert could fail for other reasons if test/backend behavior changes; blacklist dependency is backend-specific.
- Study notes: Good canary for policy enforcement path in DTLS peer verification.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/certs/fluke.cert`
- Purpose: Self-signed cert fixture used in client-cert verification matrix.
- Important symbols/config: Self-issued `CN=H2 Tester`, `CA:TRUE` (critical), RSA-4096, long validity (2020-2120).
- Dependencies: Paired with `fluke.key`.
- Integration role: Used as client cert where `VerifyPeer` is expected to fail unless explicitly trusted; permissive modes succeed (around lines 867-879).
- Risks: `CA:TRUE` for end-entity use may trigger backend-specific handling quirks.
- Study notes: Exercises self-signed/peer-verification boundary behavior.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/certs/fluke.key`
- Purpose: Private key for `fluke.cert`.
- Important symbols/config: Unencrypted PKCS#8 `PRIVATE KEY`, RSA-4096; modulus matches `fluke.cert`.
- Dependencies: Parsed with `QSslKey` as RSA PEM private key.
- Integration role: Loaded in client-cert test rows using `fluke.cert` (around lines 870-873).
- Risks: Large key may slightly slow handshake in constrained environments.
- Study notes: Also validates parser support for PKCS#8 (not only PKCS#1) private keys.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/certs/ss-srv-cert.pem`
- Purpose: Default self-signed server cert fixture for many DTLS handshake/read-write tests.
- Important symbols/config: Subject `CN=bob.org`, self-signed, `CA:TRUE` (critical), RSA-1024, validity 2018-2028.
- Dependencies: Paired with encrypted key `ss-srv-key.pem`; hostname test uses `bob.org`.
- Integration role: Loaded in `initTestCase()` as `selfSignedCert`; used in baseline encrypted handshake/data-path tests (around lines 168-171, 1025-1033).
- Risks: 1024-bit and self-signed profile may be blocked by stricter TLS policies; test compensates via `qt_ForceTlsSecurityLevel()`.
- Study notes: Central default cert for non-chain DTLS scenarios.

### FILE: `sources/desktop/qtbase/tests/auto/network/ssl/qdtls/certs/ss-srv-key.pem`
- Purpose: Encrypted private key for `ss-srv-cert.pem`.
- Important symbols/config: `ENCRYPTED PRIVATE KEY` (PKCS#8), decrypts with password `"foobar"`, RSA-1024.
- Dependencies: `QSslKey(..., password="foobar")` in `initTestCase()`.
- Integration role: Loaded into `serverKeySS` and reused in default server config path (around lines 163-166).
- Risks: Password string hardcoded in tests; acceptable fixture practice but non-production pattern.
- Study notes: Explicitly exercises encrypted private-key loading path in Qt SSL APIs.

