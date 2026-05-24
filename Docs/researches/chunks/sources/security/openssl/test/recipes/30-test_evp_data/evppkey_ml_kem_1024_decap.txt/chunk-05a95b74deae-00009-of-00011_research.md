### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk-05a95b74deae-00009-of-00011)

- **Purpose:** Data-driven EVP test vectors for **ML-KEM-1024 decapsulation**, focused in this chunk on malformed/edge-case decap inputs and expected failure or fallback-secret behavior.
- **Key fields and controls observed:**  
  `FIPSversion = >=3.5.0`, `Kem = ML-KEM-1024`, `EncodedPrivateKey`, `Input`, `Output`, `Result`.  
  Error/result tags include `TEST_PARSE_PRIVATE_KEY_ERROR` and `TEST_DECAPSULATE_ERROR`.  
  Case labels include `# Private key too long`, `# Ciphertext too long`, `# Zero secret and error`, `# Zero error`, `# Zero secret`, `# Random ciphertext`.
- **Dependencies/integration role:**  
  This file is consumed by OpenSSL’s EVP recipe test harness (`30-test_evp_data`). It exercises parser + decapsulation behavior for ML-KEM-1024 under FIPS-version-gated expectations.
- **Behavioral coverage in this chunk:**  
  Many vectors verify rejection of oversized private keys/ciphertexts. Later vectors provide concrete 32-byte outputs for invalid/edge ciphertext scenarios, indicating deterministic expected decap outputs (in addition to explicit error-tagged cases).
- **Risks:**  
  Very long single-line hex records are fragile to accidental edits. Formatting is parser-sensitive (`Result`/`Output` presence, blank lines). Since this chunk is a byte-slice view, some records are boundary-truncated in the excerpt and must be validated in full-file context.
- **Study notes:**  
  This segment is heavily negative-testing oriented and appears aimed at robustness/security invariants (input-length validation and invalid-ciphertext handling). The all-zero-key style vectors are notable edge probes.
