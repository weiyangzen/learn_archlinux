## Chunk Notes: `evppkey_ml_kem_1024_decap.txt` (chunk-05a95b74deae-00007-of-00011)

**Source file:** [sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt)

### Purpose
This chunk is a **data-driven negative test corpus** for ML-KEM-1024 key handling in OpenSSL EVP tests, focused on malformed private keys.

### Important symbols / configuration seen
- `# Private key not reduced`
- `FIPSversion = >=3.5.0`
- `Kem = ML-KEM-1024`
- `EncodedPrivateKey = <very long hex>`
- `Input = <hex>`
- `Result = TEST_PARSE_PRIVATE_KEY_ERROR`
- `Output =` (empty)

The repeated expectation is parse-time failure for invalid private key encoding.

### Dependencies
- OpenSSL `evp_test` recipe parser format (`key = value` records).
- ML-KEM-1024 support in provider-side EVP/KEM implementation.
- FIPS provider/version gating via `FIPSversion = >=3.5.0`.
- Test harness semantics for `TEST_PARSE_PRIVATE_KEY_ERROR`.

### Integration role
This file feeds `30-test_evp_data` and validates that EVP/FIPS logic rejects non-reduced ML-KEM private keys before successful decapsulation flow.

### Risks / fragility
- Large opaque hex vectors are hard to audit manually.
- If parser/provider error classification changes, expected `TEST_PARSE_PRIVATE_KEY_ERROR` may become brittle.
- Version gate (`>=3.5.0`) can silently skip or alter coverage across environments.
- Empty `Output` assertions depend on stable failure-reporting behavior.

### Study notes
- This chunk is almost entirely structured test vectors, not executable logic.
- Repetition indicates broad fuzz-style coverage of the same failure class (“private key not reduced”).
- When modifying, preserve exact field names/order and FIPS gating to avoid unintended test parser behavior.
