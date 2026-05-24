### CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk `00010/00011`)

**Purpose**
- This chunk is a large set of ML-KEM-1024 decapsulation test vectors for OpenSSL EVP data tests.
- It focuses on adversarial/edge inputs, not just normal KAT flow.

**Important symbols / configuration in chunk**
- `FIPSversion = >=3.5.0`: gate test execution to newer FIPS-capable versions.
- `Kem = ML-KEM-1024`: algorithm/parameter set under test.
- `EncodedPrivateKey = <hex>`: serialized private key input per case.
- `Input = <hex>`: decapsulation input ciphertext (including malformed/crafted cases).
- `Output = <hex>`: expected derived shared secret (32-byte/64-hex form throughout visible cases).
- Scenario markers via comments:
  - `# Bit flipped ciphertext`
  - `# message all 0xff`
  - `# ciphertext secret and error zero`
  - `# Rho leads to frequent rejection on matrix expansion`
  - `# Rho leads to matrix containing zeroes`

**Dependencies**
- Depends on OpenSSL EVP test-data parser and KEM decapsulation test driver in `30-test_evp_data`.
- Depends on ML-KEM-1024 implementation and key decode/encapsulation internals.
- Depends on FIPS-version conditional handling in the test harness.

**Integration role**
- Provides regression coverage for robustness and CCA-style failure-path behavior in ML-KEM decapsulation.
- Ensures deterministic expected shared-secret output for malformed/crafted ciphertext classes.
- Acts as conformance/stability data for post-quantum KEM handling in EVP-layer tests.

**Risks / maintenance concerns**
- Very large inline hex blobs are fragile (copy/paste/transcription/line-wrap mistakes are hard to detect).
- Version gate (`>=3.5.0`) can silently reduce coverage on older CI/runtime environments.
- This partial chunk does not show outer operation headers, so semantics rely on surrounding file context.

**Study notes**
- The repeated key/value pattern indicates independent vector cases.
- Output size appears consistently fixed while input classes vary, which is consistent with decapsulation KAT behavior under error/corruption tests.
- For full interpretation, check adjacent chunks for the exact EVP operation stanza that consumes these vectors.
