### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `chunk-be7d2c80cadf-00009-of-00078`)

**Purpose**
- This chunk is test-vector data for EVP_PKEY signature verification of `SLH-DSA` (`SLH-DSA-SHA2-256f`) in OpenSSL’s recipe-driven test suite.
- It focuses on **negative verification paths** (`Result = VERIFY_ERROR`), not successful verification.

**Important symbols / configuration seen**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/versions.
- `Verify-Message-Public = <alg>:<key-id>`: selects verify operation and key fixture.
- `PublicKeyRaw = <key-id>:SLH-DSA-SHA2-256f:<hex>`: inline raw public key fixture.
- `Input = <hex>` / `Output = <hex>`: very large binary payloads (message/signature material, per file convention).
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>`: per-test control metadata for deterministic processing/context.
- Comments mark intent, e.g. `# invalid signature - too small`, `# modified signature - SIGHT`.
- `Result = VERIFY_ERROR`: expected failure outcome.

**Dependencies**
- Depends on OpenSSL’s EVP test recipe parser (`evp_test` style key-value format).
- Depends on SLH-DSA implementation/provider availability (including FIPS-mode behavior where gated).
- Depends on exact algorithm labels (`SLH-DSA-SHA2-256f`) and key IDs matching other fixtures in the same file.

**Integration role**
- Acts as regression coverage for rejection logic:
  - malformed/undersized signature inputs,
  - modified signature bytes/context mismatch.
- Helps ensure EVP verify behavior is consistent across providers and especially under FIPS gating.

**Risks / maintenance concerns**
- Huge inline hex blobs are hard to review and easy to corrupt with minor edits.
- Case labels and comments can drift from actual mutation intent (e.g., `SIGHT` may be a typo for “slight”).
- Since this chunk starts mid-blob, accidental boundary damage across neighboring cases is a realistic risk.

**Study notes**
- The file is declarative; each test case is assembled from `Ctrl`, key material, operation selector, data blobs, and expected `Result`.
- In this chunk, all visible fully-formed cases are failure-expectation tests for SLH-DSA verify path.
