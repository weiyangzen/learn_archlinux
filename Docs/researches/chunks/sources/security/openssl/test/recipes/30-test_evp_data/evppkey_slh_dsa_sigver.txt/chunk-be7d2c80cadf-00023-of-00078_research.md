### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00023-of-00078)

**Purpose**
- This chunk is test-vector data for SLH-DSA signature verification in OpenSSL’s EVP data-driven tests.
- It includes very large hex-encoded message/signature/public-key material plus controls and expected verification outcomes.

**Important Symbols / Configuration Seen**
- `PublicKeyRaw = SLH_DSA_SHAKE_256f_149:SLH-DSA-SHAKE-256f:...`
- `PublicKeyRaw = SLH_DSA_SHAKE_256f_150:SLH-DSA-SHAKE-256f:...`
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>`
- `Ctrl = hextest-entropy:<hex>` (deterministic test entropy control)
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex>`
- `FIPSversion = >=3.5.0` (gates these vectors to newer FIPS-capable builds)
- Mutation markers:
  - `# modified message`
  - `# modified signature - SIGFORS`
- Expected failure marker: `Result = VERIFY_ERROR`

**Dependencies / Consumers (inferred from location/format)**
- OpenSSL EVP test harness parsing `evp_test` recipe files.
- SLH-DSA provider implementation (`SLH-DSA-SHAKE-256f`) and signature verify path.
- FIPS-capability/version checks for conditional execution.

**Integration Role**
- Provides regression coverage for SLH-DSA verification behavior, especially negative cases.
- Ensures altered message/signature inputs are rejected (`VERIFY_ERROR`) under controlled deterministic test conditions.
- Serves as corpus-level algorithm conformance data within `30-test_evp_data`.

**Risks / Fragility**
- Extremely large hex blobs are high-risk for accidental corruption (single-char edits can invalidate vectors).
- Field-order/format sensitivity: parser-driven tests can fail from structural mistakes, not crypto logic.
- `FIPSversion >=3.5.0` can silently skip coverage on older environments.
- Chunk boundary likely cuts across full test-case context, so local interpretation is partial.

**Study Notes**
- Treat this as structured records: controls + key + verify op + input/output + expected result.
- Track case IDs (`..._149`, `..._150`) and mutation comments to map baseline vs tampered vectors.
- Validate whether each negative test changes only one variable (message or signature) when reviewing full file.
- When editing, use tooling/checksums and avoid manual hex edits unless strictly necessary.
