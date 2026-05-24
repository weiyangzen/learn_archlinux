### Chunk: `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt` (chunk-b97ca96acb92-00004-of-00004)

**Purpose**
- Data-only test vector corpus for AES-CCM EVP cipher validation.
- This chunk is the tail of the file and contains many NIST CAVS-style known-answer tests, especially **“NIST CCM 128/192/256 Variable Tag Tests”**.

**Important symbols / configuration**
- Repeating per-case fields:
  - `Cipher` (`aes-128-ccm`, `aes-192-ccm`, `aes-256-ccm`)
  - `Key`, `IV`, `AAD`, `Tag`, `Plaintext`, `Ciphertext`
- `Title = ...` markers partition scenario groups.
- Variable authentication tag sizes are encoded by `Tag` hex length (not separate metadata in this chunk).
- Record structure is key-value blocks separated by blank lines.
- Chunk begins mid-stream (`ffb` then a case), confirming it is a partial view.

**Dependencies**
- Depends on OpenSSL’s EVP data-driven test parser/runner for `30-test_evp_data` recipes.
- Format correctness (hex strings, field names, blank-line delimiters) is required by that harness.

**Integration role**
- Provides regression coverage for AES-CCM correctness across:
  - all 3 AES key sizes (128/192/256),
  - many AAD/plaintext combinations,
  - multiple tag lengths (variable-tag testing emphasis).
- Ensures encrypt/decrypt outputs and authentication tags match fixed reference vectors.

**Risks**
- Easy to break with tiny formatting/hex-length mistakes; failures may look cryptographic but be data-entry errors.
- Reused key+IV across multiple vectors is acceptable in test fixtures but dangerous in real CCM usage.
- Very large static corpus increases review difficulty; accidental truncation or line corruption is hard to spot manually.

**Study notes**
- Treat each blank-line-separated block as one test case.
- `Title` lines indicate transitions between vector suites; in this chunk: CCM-128 variable-tag, then CCM-192, then CCM-256.
- Good verification strategy: parser-level checks first (field presence/hex validity), then cryptographic KAT matching.
