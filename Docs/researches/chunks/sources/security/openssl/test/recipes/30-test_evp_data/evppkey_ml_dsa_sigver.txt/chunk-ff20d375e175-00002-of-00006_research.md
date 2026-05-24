## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt` (chunk 2/6)

### Purpose
This chunk is a large ML-DSA-65 signature-verification vector set for OpenSSL EVP data tests, focused on both rejection and acceptance behavior for `Verify-Message-Public`.

### Important Symbols / Configuration
- `FIPSversion = >=3.5.0`: gates these cases to FIPS versions that include this support.
- `PublicKeyRaw = <id>:ML-DSA-65:<hex>`: defines raw public keys (`ML_DSA_65_31` … `ML_DSA_65_43` in this chunk).
- `Verify-Message-Public = ML-DSA-65:<id>`: selects algorithm + key fixture.
- `Input = <hex>` and `Output = <hex>`: message/signature pair used by verifier (per EVP test-file conventions).
- `Ctrl = message-encoding:1`: message treated as encoded binary.
- `Ctrl = hexcontext-string:<hex>`: explicit context string input.
- `Ctrl = mu:0`: extra verify control present in some cases.
- `Result = VERIFY_ERROR`: explicit expected failure on negative vectors.
- Comment tags indicate mutation class: `modified signature - z`, `- hint`, `- commitment`, and `modified message`; plus `valid signature and message` blocks.

### Dependencies
- OpenSSL EVP test parser/runner (`evp_test` data-file format).
- ML-DSA implementation availability in the provider stack used by the test run.
- FIPS behavior/version compatibility due to the `FIPSversion` gate.

### Integration Role
This chunk is part of recipe-driven regression coverage for PQC signatures in OpenSSL’s test suite, validating that:
- malformed signatures/messages are rejected (`VERIFY_ERROR`), and
- valid vectors are accepted (some appear to rely on default-success semantics when `Result` is omitted, inferred from file style).

### Risks / Fragility
- Extremely long hex payloads are copy/edit fragile; one character error can invalidate a case.
- Case boundaries are easy to misread in chunked views (especially where positive cases omit `Result`).
- Heavy static vectors increase maintenance cost and review difficulty.
- Version-gated tests may silently skip on older FIPS builds, reducing effective coverage.

### Study Notes
- This chunk appears to cover a contiguous block of ML-DSA-65 key IDs (`31` through `43`).
- Negative testing is systematic across signature internals (`z`, `hint`, `commitment`) and message tampering.
- For full interpretation of pass/fail expectations, read adjacent chunks to confirm each vector block’s complete terminator/context.
