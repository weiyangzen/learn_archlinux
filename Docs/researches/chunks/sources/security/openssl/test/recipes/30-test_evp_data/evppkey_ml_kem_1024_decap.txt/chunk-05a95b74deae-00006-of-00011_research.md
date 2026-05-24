### CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk-05a95b74deae-00006-of-00011)

- **Purpose**
  - This chunk is a dense set of **negative test vectors** for ML-KEM-1024 private-key parsing in EVP KEM decapsulation tests.
  - Every visible case is tagged `# Private key not reduced`, indicating malformed/non-canonical private key material should be rejected.

- **Important symbols / configuration**
  - `FIPSversion = >=3.5.0`: test cases are conditional on FIPS provider/runtime version.
  - `Kem = ML-KEM-1024`: algorithm under test.
  - `EncodedPrivateKey = <hex...>`: large malformed key payload.
  - `Input = <hex...>`: ciphertext/input blob paired with key.
  - `Result = TEST_PARSE_PRIVATE_KEY_ERROR`: expected parser failure.
  - `Output =` (empty): no decapsulation output expected on parse failure.

- **Dependencies**
  - Relies on OpenSSL EVP test-vector harness format (`key = value` records + expected `Result` token matching).
  - Depends on ML-KEM-1024 implementation and FIPS-gated behavior being available in the test environment.

- **Integration role**
  - Guards parser validation paths before decapsulation logic; ensures invalid key encodings are rejected deterministically.
  - Contributes to FIPS-facing compliance/regression coverage for ML-KEM private-key canonicality checks.

- **Risks / maintenance concerns**
  - Very large inline hex vectors are hard to review and easy to corrupt via truncation/formatting errors.
  - Version gate (`>=3.5.0`) can silently skip these checks on older environments, reducing effective coverage.
  - Homogeneous expected result (`TEST_PARSE_PRIVATE_KEY_ERROR`) may mask overly broad error handling if not paired with finer-grained diagnostics elsewhere.

- **Study notes**
  - The visible pattern suggests bulk corpus/fuzz-derived invalid-key cases rather than hand-authored vectors.
  - Useful follow-up is checking adjacent chunks/files for complementary **positive** decapsulation vectors and other error classes to verify balanced coverage.
