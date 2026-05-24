## Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk-05a95b74deae-00008-of-00011)

### Purpose
This chunk is a **negative-test vector block** for ML-KEM-1024 decapsulation/key parsing in OpenSSL EVP tests, focused on rejecting malformed private keys and malformed ciphertexts.

### Important Symbols / Configuration
- `FIPSversion = >=3.5.0`  
  - Gates these vectors to newer FIPS/provider behavior.
- `Kem = ML-KEM-1024`  
  - Fixes algorithm under test.
- `EncodedPrivateKey = <hex>`  
  - Serialized private key input (many intentionally invalid forms).
- `Input = <hex>`  
  - Decapsulation input ciphertext (some intentionally short/invalid).
- `Result = TEST_PARSE_PRIVATE_KEY_ERROR | TEST_DECAPSULATE_ERROR`  
  - Expected failure class.
- `Output =` (empty)  
  - Confirms failure path produces no successful derived output.

### Scenario Types Seen in This Chunk
- `# Private key not reduced`
- `# Private key too short`
- `# Private key too long`
- `# Ciphertext too short`

### Dependencies
- OpenSSL `evp_test` recipe parser/executor (`30-test_evp_data` flow).
- EVP KEM implementation for `ML-KEM-1024`.
- FIPS/provider version gating logic (`>=3.5.0`) for expected behavior.

### Integration Role
This data drives regression coverage for strict input validation:
- Ensures malformed ML-KEM private keys fail at parse time.
- Ensures malformed ciphertext lengths fail decapsulation.
- Verifies correct **error category mapping** (`parse` vs `decapsulate`), not just generic failure.

### Risks / Maintenance Concerns
- Very large hex vectors are hard to review manually and easy to corrupt with formatting edits.
- Tight coupling to exact failure class can become brittle if internal validation staging changes.
- FIPS version gates may hide behavior drift across provider versions if not mirrored with non-FIPS/other-version coverage.

### Study Notes
- Error semantics are split deliberately:
  - Key format defects → `TEST_PARSE_PRIVATE_KEY_ERROR`
  - Ciphertext shape defects with parseable key → `TEST_DECAPSULATE_ERROR`
- The repeated structure suggests this file functions as a curated corpus for parser/decap boundary validation rather than cryptographic correctness vectors.
