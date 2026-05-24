## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00055-of-00078)

- **Purpose:** This chunk is part of OpenSSL’s data-driven EVP negative verification tests for **SLH-DSA-SHA2-256s**. It encodes malformed-signature cases that must fail with `Result = VERIFY_ERROR`.
- **Chunk position/context:** It starts mid-vector (tail of `_313`), then shows full cases for `_314` to `_317`, and ends entering `_318`.

### Important symbols/configuration observed
- `PublicKeyRaw = <case_id>:SLH-DSA-SHA2-256s:<hex>`: embeds per-case raw public key material.
- `Verify-Message-Public = SLH-DSA-SHA2-256s:<case_id>`: selects algorithm + key alias for verification.
- `Input = <hex>` and `Output = <hex>`: message/signature blobs used by the EVP test harness for verify flow.
- `FIPSversion = >=3.5.0`: gate; vectors only apply when FIPS version condition is met.
- `Result = VERIFY_ERROR`: expected failure outcome.
- `Ctrl = ...` controls present around cases:
  - `message-encoding:1` (hex-encoded message mode),
  - `hexcontext-string:...`,
  - `hextest-entropy:...` (harness metadata).
- Mutation labels in comments:
  - `# invalid signature - too small`
  - `# modified signature - R`
  - `# modified signature - SIGFORS`

### Dependencies and integration role
- Depends on EVP test recipe parsing/execution (`evp_test` infrastructure) plus SLH-DSA verify implementation in providers.
- Integrates as **regression coverage** for strict reject behavior on malformed signatures, including structural edits (`R`, `SIGFORS`) and undersized signatures.
- `FIPSversion` gating ties these vectors to FIPS-capable builds/version behavior.

### Risks / maintenance concerns
- Very large hex payloads are fragile to copy/truncation/line-damage errors.
- Semantic coupling to parser conventions (`Input`/`Output`, `Ctrl` keys) can break silently if harness behavior changes.
- Version gating can hide failures if test environments do not satisfy `>=3.5.0`.

### Study notes
- Case diversity is intentional: same algorithm family, different corruption modes, all expecting verification failure.
- Notable edge case: extremely short `Input` (e.g., `DE`) with large signature payload still expected to fail due signature corruption, not message length.
- This file is primarily **conformance/reject-path corpus**, not algorithm implementation logic.
