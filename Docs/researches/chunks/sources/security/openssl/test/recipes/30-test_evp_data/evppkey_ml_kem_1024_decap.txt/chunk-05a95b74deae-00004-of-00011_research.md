## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_1024_decap.txt` (chunk `00004/00011`)

- **Purpose**
  - This chunk is test data for **ML-KEM-1024 decapsulation** in OpenSSL EVP data tests.
  - It contains many deterministic vectors (`Official test vector 81` through at least `99`) plus negative cases.

- **Important symbols / configuration**
  - Repeating fields per case:
    - `FIPSversion = >=3.5.0`
    - `Kem = ML-KEM-1024`
    - `EncodedPrivateKey = ...` (long hex)
    - `Input = ...` (long hex; decapsulation input ciphertext, inferred)
    - `Output = ...` (32-byte hex shared secret, inferred)
  - Negative-path cases:
    - Comment: `# Private key not reduced`
    - `Result = TEST_PARSE_PRIVATE_KEY_ERROR`
    - `Output =` empty
  - This chunk begins in the middle of prior data, so one record is partially truncated at the start.

- **Dependencies / integration role**
  - Designed for OpenSSL’s EVP test harness (the `30-test_evp_data` recipe family).
  - Validates both:
    - successful KEM decapsulation against official vectors
    - parser/validation rejection of malformed private keys
  - Gated by FIPS/provider behavior for versions `>=3.5.0`.

- **Risks / fragility**
  - Extremely large hex blobs are copy/edit fragile; a single nibble error changes outcomes.
  - Format appears line-oriented and strict; whitespace/newline mistakes can break parsing.
  - Chunk-local view cannot confirm surrounding metadata, test section headers, or total case count.

- **Study notes**
  - Positive vectors use exact expected shared-secret outputs (fixed-length hex outputs).
  - Negative vectors focus on key-encoding validity, not decapsulation math correctness.
  - Good follow-up is cross-checking parser semantics for `TEST_PARSE_PRIVATE_KEY_ERROR` in the EVP test engine and ML-KEM key decode path.
