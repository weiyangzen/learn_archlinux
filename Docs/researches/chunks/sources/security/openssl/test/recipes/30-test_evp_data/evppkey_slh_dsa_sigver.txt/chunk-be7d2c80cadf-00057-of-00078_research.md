## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00057-of-00078)

### Purpose
This chunk is test-vector data for **SLH-DSA signature verification negative tests** in OpenSSL’s EVP data-driven test suite.  
The repeated expected outcome is `Result = VERIFY_ERROR`, so these vectors are intended to ensure bad signatures/messages are rejected.

### Important Symbols / Fields
- `FIPSversion = >=3.5.0`: gate these vectors to newer/FIPS-capable builds.
- `Verify-Message-Public = <alg>:<key-id>`: selects verify operation and key reference.
- `PublicKeyRaw = <id>:<alg>:<hex>`: inline public key material used by the case.
- `Input` / `Output`: very large hex payloads (message/signature material; exact role is format-driven by EVP test parser context).
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy/DRBG control for reproducibility.
- `Ctrl = message-encoding:1`: message encoding mode flag.
- `Ctrl = hexcontext-string:<hex>`: extra context string for domain/context-aware signing modes.
- Comment labels indicate mutation class, e.g.:
  - `modified signature - SIGHT`
  - `modified signature - R`
  - `invalid signature - too small`
  - `invalid signature - too large`
  - `modified message`

### Dependencies
- OpenSSL EVP test harness parsing `evp_test`-style vector files.
- SLH-DSA algorithm implementations (`SLH-DSA-SHA2-256s`, `SLH-DSA-SHAKE-128s` variants).
- FIPS/version gating logic in test runner.

### Integration Role
This data chunk feeds recipe `30-test_evp_data` to validate that verification logic correctly fails across many malformed/tampered inputs and boundary sizes. It helps guard against acceptance of invalid signatures in provider/EVP plumbing.

### Risks / Review Concerns
- Extremely large hex blobs are hard to audit manually; delimiter mistakes can silently corrupt cases.
- Field-order/format sensitivity means minor editing errors can invalidate multiple vectors.
- If gating (`FIPSversion`) or control directives are misinterpreted, tests may pass/skip incorrectly.
- Mutation labels are human-readable only; correctness depends entirely on parser interpretation of fields.

### Study Notes
- This chunk is dominated by **negative verification vectors** for SHA2/SHAKE SLH-DSA parameter sets.
- Consistent `VERIFY_ERROR` expectation across varied mutation types indicates broad rejection-surface testing (size bounds, altered message, altered signature components, context use).
- For deeper understanding, pair this data with the EVP test parser/runner implementation and SLH-DSA verify path to map each field to exact API inputs.
