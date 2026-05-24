# Research: sources/security/openssl/test/recipes/65-test_cmp_msg_data/server.crt

Source group: `group-027177-a8f1bd7a5cda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/65-test_cmp_msg_data/new.key`

- **Purpose:** Test fixture private key (PKCS#8 PEM) for CMP message-data tests under recipe `65-test_cmp_msg_data`.
- **Important symbols/config:** RSA key, 2048-bit, public exponent `65537`; full CRT parameters present (`prime1/prime2/exponent1/exponent2/coefficient`), so it is a complete software key, not a stub.
- **Dependencies:** Parsed by OpenSSL key/ASN.1 routines (`PEM` + `PKCS#8` handling).
- **Integration role:** Likely used by CMP test vectors to sign/generate request/protection data. From modulus comparison, it does **not** match `server.crt` or `pkcs10.der` public keys (distinct test identities).
- **Risks:** Private key material is committed in plaintext; acceptable for fixtures but dangerous if reused outside tests. Can trigger secret scanners.
- **Study notes:** Good sample for tracing RSA PKCS#8 decode path and verifying key-to-cert/key-to-CSR matching logic in tests.

### `sources/security/openssl/test/recipes/65-test_cmp_msg_data/pkcs10.der`

- **Purpose:** Binary CSR fixture (PKCS#10 in DER) for CMP-related enrollment/request test paths.
- **Important symbols/config:** Subject `O = client organization`; RSA 2048-bit key, exponent `65537`; no attributes/extensions requested; signature algorithm `sha1WithRSAEncryption`.
- **Dependencies:** OpenSSL `req`/ASN.1 DER decoding, PKCS#10 validation, RSA+SHA1 signature verification.
- **Integration role:** Represents a client enrollment request payload that CMP logic can ingest/forward/validate.
- **Risks:** Uses SHA-1 signature (legacy/insecure for production). DER binary in text views is hard to diff/review; corruption risk if edited as text.
- **Study notes:** Useful fixture for tests that intentionally exercise “minimal CSR” behavior (empty attributes/extensions).

### `sources/security/openssl/test/recipes/65-test_cmp_msg_data/server.crt`

- **Purpose:** PEM X.509 certificate fixture for CMP server-side identity/cert-handling tests.
- **Important symbols/config:** X.509 v3; serial `1`; subject/issuer both `O = openssl_cmp` (self-issued/self-signed style); validity `2017-12-20` to `2018-12-20` (expired); RSA 2048-bit key; signature algorithm `sha1WithRSAEncryption`.
- **Dependencies:** OpenSSL `x509` parsing/validation code, RSA signature verification, time-validity checks where applicable.
- **Integration role:** Provides deterministic server cert input for CMP message/cert-processing scenarios; likely paired with separate CA/trust fixtures in the same recipe set.
- **Risks:** Expired + SHA-1 make it unsuitable outside controlled tests; could fail tests if strict policy/time checks are unintentionally enabled.
- **Study notes:** Good fixture for negative/legacy compatibility cases (expired certs, SHA-1 handling, self-issued cert parsing).

