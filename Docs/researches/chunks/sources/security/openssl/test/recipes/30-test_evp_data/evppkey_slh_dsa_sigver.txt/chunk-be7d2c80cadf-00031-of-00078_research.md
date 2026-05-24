## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00031-of-00078`)

- **Purpose**
  - This chunk is part of OpenSSL EVP known-answer verification tests for **SLH-DSA (SHA2-192f)**.
  - It encodes large message/signature/public-key vectors and expected verification outcomes, primarily negative boundary/corruption cases plus at least one positive control case.

- **Important symbols / configuration observed**
  - `FIPSversion = >=3.5.0`: gates these cases to FIPS-capable builds/versions where SLH-DSA verification is expected.
  - `Verify-Message-Public = <alg>:<key-id>`: invokes EVP “verify message with public key” flow for the named algorithm/key.
  - `PublicKeyRaw = <id>:<alg>:<hex>`: registers raw public keys used by subsequent verify operations.
  - `Input = <hex>` and `Output = <hex>`: message bytes and signature bytes (very large, consistent with SLH-DSA signature sizes).
  - `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: test-harness controls; encoding is raw/hex mode.
  - `Result = VERIFY_ERROR`: explicit expected failure for invalid vectors.

- **Cases visible in this chunk**
  - “invalid signature - too large” expects `VERIFY_ERROR`.
  - “valid signature and message - signature should verify successfully” appears as the positive path (no explicit error result shown in this excerpt, so success is implied by default harness behavior).
  - “modified signature - R” expects `VERIFY_ERROR` (bit/field tamper detection).
  - “invalid signature - too small” starts in this chunk and is also a failure case.

- **Dependencies and integration role**
  - Depends on OpenSSL EVP test parser/runner and SLH-DSA provider implementation.
  - Feeds regression coverage for signature length checks, malformed signature rejection, tamper detection, and valid-path acceptance.
  - Contributes to FIPS/provider conformance checks in CI for post-quantum signature verification behavior.

- **Risks / maintenance concerns**
  - Extremely large inline vectors increase review difficulty and accidental-edit risk.
  - Mislabeling (e.g., comment says valid but vector/result mismatched) could silently weaken test trust.
  - If provider behavior or encoding semantics change, these hardcoded vectors can become brittle and produce noisy failures.

- **Study notes**
  - When auditing failures, first map each `PublicKeyRaw` id to its `Verify-Message-Public` references.
  - For this file format, treat explicit `Result = VERIFY_ERROR` as negative expectation; absence of `Result` in a verify block usually indicates expected success.
  - Focus on boundary logic (`too large`/`too small`) and corruption pattern cases (`modified signature - R`) to understand verifier strictness.
