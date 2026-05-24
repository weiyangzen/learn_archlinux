# Research: sources/security/openssl/test/recipes/65-test_cmp_client_data/server.key

Source group: `group-027176-a299d94999e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/test/recipes/65-test_cmp_client_data/client.crt`
- **Purpose**: Test fixture X.509 client certificate for OpenSSL CMP recipe data.
- **Important symbols/config**: PEM certificate; X.509 v1; subject/issuer both `C=DE, O=Siemens AG, CN=test client` (self-signed); signature `ecdsa-with-SHA256`; EC public key `secp521r1` (P-521).
- **Dependencies**: Cryptographically paired with `client.key` (public key digest matches).
- **Integration role**: Supplies client identity material for CMP client-side test flows in recipe `65-test_cmp_client_data`.
- **Risks**: Expired validity window (`2019-07-26` to `2019-08-25` GMT); self-signed and minimal v1 structure can break tests that assume CA-issued chains or currently valid certs.
- **Study notes**: Good fixture for exercising ECC/P-521 handling and ECDSA certificate parsing.

## `sources/security/openssl/test/recipes/65-test_cmp_client_data/client.csr`
- **Purpose**: Client certificate signing request fixture used by CMP tests.
- **Important symbols/config**: **DER-encoded** CSR (not PEM); subject `C=DE, O=Siemens AG, CN=test client`; key algorithm EC P-521; CSR signature `ecdsa-with-SHA256`; requested extensions include `BasicConstraints=CA:FALSE` and `KeyUsage=Digital Signature, Key Agreement`.
- **Dependencies**: Matches `client.key`/`client.crt` public key material.
- **Integration role**: Input artifact for enrollment/issuance paths where CMP logic consumes CSR attributes/extensions.
- **Risks**: Binary DER can be misread by tooling that defaults to PEM; extension expectations may differ across validators.
- **Study notes**: Useful for checking extension propagation from CSR into issued certs in test logic.

## `sources/security/openssl/test/recipes/65-test_cmp_client_data/client.key`
- **Purpose**: Private key fixture for client CMP test identity.
- **Important symbols/config**: PEM `EC PRIVATE KEY`; curve `secp521r1` (P-521).
- **Dependencies**: Public key matches `client.crt` and `client.csr`.
- **Integration role**: Enables signing/authentication operations in CMP client test scenarios.
- **Risks**: Private key is stored in plaintext in-repo (acceptable for fixtures, unsafe for non-test use).
- **Study notes**: Confirms test coverage includes high-bit ECC key handling.

## `sources/security/openssl/test/recipes/65-test_cmp_client_data/server.crt`
- **Purpose**: Server-side certificate fixture for CMP test interactions.
- **Important symbols/config**: PEM X.509 v3 cert; subject/issuer `O=openssl_cmp` (self-issued); RSA 2048 public key; signature `sha1WithRSAEncryption`; serial `1`.
- **Dependencies**: Paired with `server.key` (public key digest matches).
- **Integration role**: Represents CMP server credential material in recipe test data.
- **Risks**: Expired (`2017-12-20` to `2018-12-20` GMT) and uses SHA-1 signature, which modern policy often rejects; can cause failures under strict crypto policies/FIPS-like constraints.
- **Study notes**: Intentionally legacy-like fixture, likely useful for compatibility/regression coverage.

## `sources/security/openssl/test/recipes/65-test_cmp_client_data/server.key`
- **Purpose**: Private key fixture for server certificate above.
- **Important symbols/config**: PEM `RSA PRIVATE KEY`; 2048-bit modulus; public exponent 65537.
- **Dependencies**: Matches `server.crt` keypair.
- **Integration role**: Supports server-side signing/decryption operations in CMP test runs.
- **Risks**: Plaintext private key committed to repo (test-only acceptable); RSA-only fixture may not cover ECC-server variants unless other fixtures exist.
- **Study notes**: Complements client ECC fixtures by giving algorithm diversity (ECC client + RSA server) within the same test dataset.

