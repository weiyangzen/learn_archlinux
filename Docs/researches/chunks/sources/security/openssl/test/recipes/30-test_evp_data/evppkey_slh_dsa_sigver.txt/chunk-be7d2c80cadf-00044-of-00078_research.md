### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (`chunk-be7d2c80cadf-00044-of-00078`)

**Purpose**
- This chunk is a data-only slice of EVP signature-verification vectors for **SLH-DSA** in OpenSSL’s recipe-driven test suite.
- It primarily exercises **negative verification** (expected `VERIFY_ERROR`) for tampered signatures, plus the start of a **positive** “should verify successfully” case.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: gates vectors to FIPS-capable builds/providers at or above 3.5.0.
- `Verify-Message-Public = <alg>:<key-id>`: selects algorithm/key pair for verify operation.
- `PublicKeyRaw = <id>:<alg>:<hex>`: in-file raw public key material, keyed by ID.
- `Input = <hex>` and `Output = <hex>`: message/signature payloads (exact interpretation depends on EVP test parser conventions for this recipe).
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-test control directives; `message-encoding:0` indicates raw hex-form message handling.
- `Result = VERIFY_ERROR`: explicit expected failure for malformed-signature vectors.
- Inline annotations like `# modified signature - SIGFORS` and `# modified signature - R` document the corruption class being tested.

**Dependencies**
- OpenSSL EVP data-test framework (the recipe parser/runner for `30-test_evp_data` files).
- SLH-DSA implementation and named parameter sets (`SLH-DSA-SHAKE-192f`, `SLH-DSA-SHAKE-256f`).
- FIPS provider/version behavior due to the `FIPSversion` guard.

**Integration role**
- Acts as regression/KAT-style coverage for SLH-DSA verify paths:
  - Rejects signatures with targeted field tampering.
  - Confirms normal accept path for valid vectors (the positive case begins in this chunk).

**Risks**
- Extremely large hex blobs are error-prone to edit/review and can hide accidental truncation/copy mistakes.
- Case readability is low; semantic intent relies on comments and field ordering.
- If parser assumptions (`Input`/`Output` meaning, control semantics) change, vectors may mis-test silently.

**Study notes**
- Track each block by this sequence: `PublicKeyRaw` → `Verify-Message-Public` → `Input`/`Output` → `Ctrl` → `Result`.
- For debugging failures, start with `message-encoding`, then key ID/algorithm match, then expected `Result`.
- The two explicit tamper classes shown here are useful anchors when mapping to SLH-DSA internal verification stages.
