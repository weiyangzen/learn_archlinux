## Chunk Notes: `evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00026-of-00078)

**Purpose**
- This chunk is a negative-test region for SLH-DSA signature verification vectors in OpenSSL EVP data tests.
- It encodes cases where verification must fail (`Result = VERIFY_ERROR`) after tampering with message/signature data or using malformed signatures.

**Important Symbols / Configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHA2-128f:<key-id>`: operation under test is public-key message verification for `SLH-DSA-SHA2-128f`.
- `PublicKeyRaw = <id>:SLH-DSA-SHA2-128f:<hex>`: inline raw public keys, with IDs `..._171` through `..._176` visible here.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-case controls for deterministic/vector parsing behavior.
- Commented mutation labels appear explicitly: `# modified message`, `# modified signature - R`, `# modified signature - SIGHT`, `# invalid signature - too small`.
- Very large `Input`/`Output` hex payloads carry the message/signature material for each case.

**Dependencies**
- OpenSSL EVP test data parser/runtime (recipe-driven test harness).
- SLH-DSA algorithm/provider support in OpenSSL (including FIPS-enabled path for gated cases).
- Hex decoding and control-directive handling in EVP test infrastructure.

**Integration Role**
- Feeds recipe `30-test_evp_data` to assert strict rejection behavior for altered or malformed SLH-DSA signatures.
- Complements positive vectors by proving tamper detection and size/format validation.

**Risks / Fragility**
- Extremely long hex blobs are brittle: easy to corrupt accidentally and hard to review manually.
- This chunk is partial; first/last records may be truncated at boundaries, so per-case completeness must be checked in full file context.
- Version gating (`>=3.5.0`) can hide failures on older CI targets by skipping these vectors.
- Comment text (`SIGHT`) may be a typo-like label; harmless functionally, but can confuse maintainers.

**Study Notes**
- Treat each comment marker as a mutation class and verify expected failure mapping.
- Cross-check these failing vectors against nearby known-good vectors to confirm only intended fields changed.
- Record byte lengths of `Input`/`Output` in each mutation class to validate “too small” and other structural-failure intents.
- Keep an index of `PublicKeyRaw` IDs to mutation type for traceability during debugging/regression triage.
