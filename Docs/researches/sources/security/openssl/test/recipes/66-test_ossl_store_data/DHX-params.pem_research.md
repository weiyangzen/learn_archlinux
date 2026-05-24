# Research: sources/security/openssl/test/recipes/66-test_ossl_store_data/DHX-params.pem

Source group: `group-027181-51efa90e43ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `DH-params.pem`
- **Purpose**: Test fixture containing classic finite-field Diffie-Hellman (DH) domain parameters in PEM form (`BEGIN DH PARAMETERS`).
- **Important symbols/configuration**: Encodes DH parameter set (at minimum `p` and `g`) as ASN.1/DER then Base64 PEM. Uses the PKCS#3 DH parameter label, which exercises parser/type recognition for non-X9.42 DH params.
- **Dependencies**: Consumed by OpenSSL test code under `test/recipes/66-test_ossl_store_data`; depends on PEM decoder + DH parameter deserialization support.
- **Integration role**: Valid input sample for `OSSL_STORE`/decoder paths that must load parameter-only objects (not keys/certs).
- **Risks**: Easy to confuse with key material; this file is parameters only. Finite-field DH parameter fixtures may be legacy-strength by modern policy standards, so reuse outside tests is unsafe.
- **Study notes**: Compare behavior against `DHX-params.pem` to understand how OpenSSL distinguishes PKCS#3 DH vs X9.42 DH parameter object types.

### `DHX-params.pem`
- **Purpose**: Test fixture for X9.42-style DH parameters (`BEGIN X9.42 DH PARAMETERS`), often treated as “DHX” in OpenSSL internals.
- **Important symbols/configuration**: PEM label is the key discriminator; ASN.1 structure differs from PKCS#3 DH and can include additional domain fields beyond basic `p/g`.
- **Dependencies**: Requires OpenSSL decoder/provider support for X9.42 DH parameter ASN.1 type and matching store/loader logic.
- **Integration role**: Ensures test coverage for alternate DH parameter encodings and object selection logic during load.
- **Risks**: Interop pitfalls if code assumes all DH params are PKCS#3 format. Misclassification can cause decode failures or wrong EVP_PKEY type handling.
- **Study notes**: Use alongside `DH-params.pem` to trace branch points in loader/decoder code paths for DH parameter families.

### `DSA-params.pem`
- **Purpose**: Test fixture containing DSA domain parameters (`BEGIN DSA PARAMETERS`) for parser and object-loading tests.
- **Important symbols/configuration**: Encodes DSA params (`p`, `q`, `g`) only; no private/public key payload.
- **Dependencies**: OpenSSL PEM + DSA parameter decode stack, plus test harness expectations in the `66-test_ossl_store_data` recipe.
- **Integration role**: Verifies store/decoder handling for non-certificate, non-key parameter objects across algorithm families.
- **Risks**: DSA is legacy/deprecated in many modern profiles; file should remain strictly test data. Parameter-only objects can be misused if callers expect complete keypairs.
- **Study notes**: Good fixture for validating that `OSSL_STORE` consumers correctly inspect object type before attempting sign/verify operations.

