## Chunk `chunk-be7d2c80cadf-00071-of-00078` — `evppkey_slh_dsa_sigver.txt`

### Purpose
This chunk is a large block of **data-driven SLH-DSA signature verification vectors** for OpenSSL EVP tests, mostly negative cases (`Result = VERIFY_ERROR`) plus at least one explicit positive case comment (“valid signature and message”).

### Important symbols / configuration
- `FIPSversion = >=3.5.0`: gates these cases to newer FIPS-capable builds.
- `Verify-Message-Public = <alg>:<key-id>`: selects verify-with-public-key operation.
- `PublicKeyRaw = <id>:<alg>:<hex>`: defines raw public-key fixtures (IDs `..._462` through `..._469` in this chunk).
- `Input = <hex>` and `Output = <hex>`: message/signature payload fields for the verify operation format.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: harness control knobs used by the EVP test parser.
- Mutation labels in comments:
  - `# modified message`
  - `# modified signature - R`
  - `# modified signature - SIGHT`
  - `# invalid signature - too small`

### Dependencies
- OpenSSL EVP test harness/parser for `30-test_evp_data`.
- SLH-DSA algorithm/provider support for:
  - `SLH-DSA-SHA2-256s`
  - `SLH-DSA-SHAKE-128s`
- FIPS-capable configuration meeting the version gate.

### Integration role
This chunk extends regression coverage for SLH-DSA verification behavior:
- ensures tampered message/signature variants are rejected,
- checks malformed-size signature rejection,
- includes a known-good pair expected to verify successfully.

### Risks
- Extremely large hex fixtures are brittle: truncation, copy errors, or whitespace damage can silently invalidate intent.
- Negative tests assert generic `VERIFY_ERROR` only, so specific failure-path regressions may go undetected.
- `FIPSversion` gating can skip coverage on older/non-FIPS runs.
- Opaque vectors are hard to audit manually; mutation intent relies heavily on comments.

### Study notes
- The case structure is highly regular; easiest way to add new vectors is to clone an existing block and mutate one dimension at a time (message, signature component, size).
- The comments (“modified signature - R/SIGHT”, etc.) are key metadata; preserve them because the raw hex itself is not human-inspectable.
- The final “valid signature and message” case is the anchor positive control against the surrounding failure-heavy set.
