# Research: sources/security/openssl/test/recipes/15-test_rsapss_data/negativesaltlen.pem

Source group: `group-027143-80d97c48e02e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/15-test_rsapss_data/negativesaltlen.pem`

**Purpose**
- Test fixture containing a PEM-encoded private key used by OpenSSL RSA-PSS negative-path tests.
- From the filename (`negativesaltlen.pem`) and directory (`15-test_rsapss_data`), this is intended to exercise rejection/handling of invalid RSA-PSS salt length parameter encoding.

**Important symbols / configuration**
- PEM envelope: `-----BEGIN PRIVATE KEY-----` / `-----END PRIVATE KEY-----`.
- Encodes a PKCS#8 `PrivateKeyInfo` blob (not an encrypted PEM block).
- Likely uses RSA-PSS algorithm parameters with a malformed `saltLength` (inference from filename; exact ASN.1 field values are not visible without decoding).

**Dependencies**
- OpenSSL PEM and ASN.1 parsing layers.
- EVP/PKCS#8 key decode path for RSA-PSS keys.
- Test harness in `test/recipes/15-test_rsapss_data/*` that loads this fixture and asserts expected failure/behavior.

**Integration role**
- Data-only input to recipe-driven tests; no executable logic.
- Helps verify that parser/validator logic catches invalid PSS parameterization instead of accepting unsafe or non-conformant keys.

**Risks**
- If parser behavior changes, this fixture may stop triggering the intended failure (false pass/false fail risk).
- Test keys are private material in text form; should remain scoped to test data and never reused outside fixtures.
- Ambiguity risk if test assertions do not explicitly check the exact failure reason (negative salt length vs generic decode error).

**Study notes**
- Useful follow-up: decode with `openssl asn1parse` to confirm the exact malformed field and map it to expected error codes in the related test script.
- Cross-check neighboring fixtures in the same folder to understand coverage boundaries (e.g., other malformed RSASSA-PSS parameter cases).

