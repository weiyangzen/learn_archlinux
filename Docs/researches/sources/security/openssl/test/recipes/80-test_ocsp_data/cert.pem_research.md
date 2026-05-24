# Research: sources/security/openssl/test/recipes/80-test_ocsp_data/cert.pem

Source group: `group-027192-e8c7328fac28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/test/recipes/80-test_ocsp_data/cert.pem`

- **Purpose**: Static X.509 certificate fixture for OCSP API tests.
- **Important symbols/configuration**:
  - Subject/Issuer are identical: `O=OpenSSL, OU=Test Suite, CN=Test OCSP response signer` (self-issued test cert).
  - RSA public key: 2048-bit, exponent 65537.
  - Extensions: `Basic Constraints: CA:FALSE`; `Key Usage: Digital Signature, Non Repudiation, Key Encipherment`.
  - Validity: `2017-10-23` to `2026-01-09` (expired as of 2026-05-24).
- **Dependencies**:
  - Parsed as PEM X509 by OpenSSL test binary (`PEM_read_bio_X509` via `ocspapitest.c`).
- **Integration role**:
  - Wired by `80-test_ocsp.t` as `data_file("cert.pem")`, passed into `ocspapitest` (`test/recipes/80-test_ocsp.t:226-232`).
  - Used in `ocspapitest` for signer lookup/signing flows and issuer-name input to `OCSP_url_svcloc_new`.
- **Risks**:
  - Certificate expiration can cause failures if future test logic starts enforcing time validity.
  - Self-issued/non-CA profile is intentional for unit coverage but unsuitable outside tests.
- **Study notes**:
  - The cert/key pair consistency was verified (public modulus matches `key.pem`).
  - OCSP tests here appear API-behavior focused, not PKI-policy validation focused.

### FILE: `sources/security/openssl/test/recipes/80-test_ocsp_data/key.pem`

- **Purpose**: Unencrypted PKCS#8 RSA private key fixture paired with `cert.pem`.
- **Important symbols/configuration**:
  - RSA private key, 2048-bit, 2-prime format.
  - Public component matches `cert.pem` (`MATCH` by modulus check).
- **Dependencies**:
  - Loaded by OpenSSL as `EVP_PKEY` (`PEM_read_bio_PrivateKey` in `ocspapitest.c`).
- **Integration role**:
  - Passed from `80-test_ocsp.t` to `ocspapitest` alongside the cert (`test/recipes/80-test_ocsp.t:226-232`).
  - Used by `test_resp_signer()` to call `OCSP_basic_sign(...)` in signer-resolution tests.
- **Risks**:
  - Private key is intentionally committed in plaintext; acceptable for test fixtures, unacceptable for production/security-sensitive trees.
  - If signing policy/provider settings tighten (for example around legacy digest use), OCSP signing tests could fail despite key correctness.
- **Study notes**:
  - Keep this key/cert pair synchronized; replacing one without the other will break OCSP signer-path tests quickly.

