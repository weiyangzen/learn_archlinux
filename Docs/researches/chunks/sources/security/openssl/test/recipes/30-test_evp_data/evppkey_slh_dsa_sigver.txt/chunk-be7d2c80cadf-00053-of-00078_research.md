## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00053-of-00078)

### Purpose
This chunk is a data-driven EVP signature-verification test corpus for SLH-DSA. It focuses mostly on **negative verification cases** (`Result = VERIFY_ERROR`) plus at least one **valid signature/message** case (the `SLH_DSA_SHA2_192s_293` block).

### Important Symbols / Configuration
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = <alg>:<key-id>`: invokes public-key message verification for a specific algorithm/key record.
- `PublicKeyRaw = <key-id>:<alg>:<hexkey>`: inline raw public key material.
- `Input = <hex...>` and `Output = <hex...>`: large message/signature payloads (format is harness-defined).
- `Ctrl = ...` lines:
  - `hextest-entropy:<hex>`
  - `message-encoding:1`
  - `hexcontext-string:<hex>`
  These are per-test controls for deterministic/parameterized verification behavior.
- Comments classify cases:
  - `# modified message`
  - `# invalid signature - too large`
  - `# invalid signature - too small`
  - `# valid signature and message - signature should verify successfully`

### Dependencies
- OpenSSL EVP test recipe parser/harness (`30-test_evp_data` flow).
- SLH-DSA provider implementation for `SLH-DSA-SHA2-192s` and `SLH-DSA-SHA2-256s`.
- FIPS/provider capability checks (because of explicit `FIPSversion` constraints).

### Integration Role
- Regression coverage for SLH-DSA verification semantics in EVP-level tests.
- Validates failure handling for malformed/boundary signatures and tampered message scenarios.
- Contributes to algorithm onboarding/compliance confidence in OpenSSL’s automated test matrix.

### Risks / Maintenance Concerns
- Extremely large hex blobs are fragile: easy to introduce truncation/whitespace/copy errors.
- Case intent is comment-driven; mismatch between comment and expected result can be hard to spot in review.
- `VERIFY_ERROR` is coarse; it confirms failure but not specific failure class.
- FIPS gating can leave vectors unexecuted in non-FIPS runs, reducing everyday coverage.
- Chunk boundary indicates partial visibility; at least the last 256s case appears incomplete in this excerpt.  

### Study Notes
- This segment transitions from many `192s` vectors (`..._290` onward) into `256s` (`..._309`), indicating broad parameter-set coverage in one file.
- Pattern recognition for parsing:
  1. key registration (`PublicKeyRaw`)
  2. test metadata/comment
  3. verify operation + payload/control lines
  4. expected `Result` (for negative cases).
