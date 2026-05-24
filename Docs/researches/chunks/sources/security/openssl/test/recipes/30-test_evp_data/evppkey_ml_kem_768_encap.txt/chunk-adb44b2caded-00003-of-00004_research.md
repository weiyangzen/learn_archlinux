## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_encap.txt` (chunk 3/4)

### Purpose
This chunk is a **negative-test corpus** for ML-KEM-768 encapsulation key parsing in OpenSSL EVP test recipes.  
It feeds malformed `EncodedPublicKey` values and expects hard failure (`Result = TEST_PARSE_PUBLIC_KEY_ERROR`).

### Important symbols / configuration seen
- `FIPSversion = >=3.5.0`
- `Kem = ML-KEM-768`
- `Entropy = <32-byte hex>`
- `EncodedPublicKey = <hex blob>`
- Expected outputs for these cases:
  - `Result = TEST_PARSE_PUBLIC_KEY_ERROR`
  - `Ciphertext =` (empty)
  - `Output =` (empty)

Labeled case groups in this chunk:
- `# Public key not reduced`
- `# Public key is too short`
- `# Public key is too long`
- `# Zero secret and error`

### Dependencies and integration role
- Data is consumed by OpenSSL’s EVP data-driven test harness (recipe under `30-test_evp_data`).
- Validates ML-KEM-768 public-key decoding/validation behavior under FIPS-gated runs.
- Acts as regression coverage for parser strictness and error-path behavior (no ciphertext/secret output on invalid input).

### Risks / maintenance concerns
- Very large inline hex fixtures are hard to review manually; accidental truncation/corruption is easy.
- Chunk starts mid-stream (begins with raw hex before a `Result`), so local context can be fragmented during edits.
- Error expectations are binary; if parser error taxonomy changes, many vectors may need synchronized updates.

### Study notes
- Pattern is consistent: one entropy seed + malformed public key + guaranteed parse failure.
- “Not reduced” likely targets structural validity with algebraic invalidity; “too short/too long” target strict length checks.
- The explicit empty `Ciphertext`/`Output` fields confirm no accidental partial success or secret emission on invalid keys.
